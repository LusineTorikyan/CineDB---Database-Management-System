import pandas as pd
from avl import AVLTree
from graph import MovieGraph

#df = pd.read_pickle("data/movies_cleaned.pkl")

class Movie:
    def __init__(self, movie_id, title, rating, vote_count,
                 duration, genres, release_year):
        self.movie_id = movie_id
        self.title = title
        self.rating = rating
        self.vote_count = vote_count
        self.duration = duration
        self.genres = genres
        self.release_year = release_year

class MovieDatabase:
    def __init__(self):
        self.movies = {}
        self.id_index = AVLTree()
        self.rating_index = AVLTree()
        self.graph = MovieGraph()

    def _add_to_rating_index(self, movie):
        if movie.vote_count == 0:
            return
        movie_ids = self.rating_index.search(movie.rating)
        if movie_ids is None:
            self.rating_index.insert(movie.rating, {movie.movie_id})
        else:
            movie_ids.add(movie.movie_id)

    def _remove_from_rating_index(self, movie):
        if movie.vote_count == 0:
            return

        movie_ids = self.rating_index.search(movie.rating)
        if movie_ids is not None:
            movie_ids.discard(movie.movie_id)
            if len(movie_ids) == 0:
                self.rating_index.delete(movie.rating)

    def insert(self, movie):
        if movie.movie_id in self.movies:
            return False
        self.movies[movie.movie_id] = movie
        self.id_index.insert(movie.movie_id, movie)
        self._add_to_rating_index(movie)
        self.graph.add_movie(movie)
        return True

    def search(self, movie_id):
        return self.id_index.search(movie_id)

    def delete(self, movie_id):
        if movie_id not in self.movies:
            return False
        movie = self.movies[movie_id]
        self._remove_from_rating_index(movie)
        self.id_index.delete(movie_id)
        
        self.graph.remove_vertex(movie_id)
        del self.movies[movie_id]
        return True
    

    def update_rating(self, movie_id, new_rating):
        if movie_id not in self.movies or not (0 <= new_rating <= 10):
            return False
        movie = self.movies[movie_id]
        if movie.vote_count == 0:
            return False
        self._remove_from_rating_index(movie)
        movie.rating = new_rating
        self._add_to_rating_index(movie)
        
        return True

    def load_data(self, df):
        for row in df.itertuples(index=False):
            movie = Movie(
                row.movie_id,
                row.title,
                row.rating,
                row.vote_count,
                row.duration,
                row.genres,
                row.release_year
            )
            self.insert(movie)

    def search_by_rating(self, low, high, limit = None):
        results = []
        if limit is not None and limit <= 0:
            return results
        for rating, movie_ids in self.rating_index.range_query(low, high):
            for movie_id in movie_ids:
                results.append(self.movies[movie_id])
                if limit is not None and len(results) >= limit:
                    return results
        return results

    def search_by_title(self, title, limit = 100):
        results = []
        title = title.strip().lower()
        if not title or limit <= 0:
            return results

        for movie in self.movies.values():
            if title in movie.title.lower():
                results.append(movie)
                if len(results)>= limit:
                    return results
        return results

    def discover_movies(self, movie_id, max_depth=2, limit = 10):
        results = []
        for related_id, distance in self.graph.bfs(movie_id, max_depth, limit):
            results.append((self.movies[related_id], distance))
        return results

    def min_rating(self): #O(logm), where m is the number of distinct ratings
        if self.rating_index.root is None:
            return None
        return self.rating_index.min_node(self.rating_index.root).key

    def max_rating(self): #O(logm)
        if self.rating_index.root is None:
            return None
        return self.rating_index.max_node(self.rating_index.root).key

    def average_rating(self): #T=Auxiliary space = O(m), where m is the number of distinct ratings
        total = 0
        count = 0
        for rating, movie_ids in self.rating_index.range_query(0, 10):
            total += rating * len(movie_ids)
            count += len(movie_ids)

        if count == 0:
            return None
        return total/count

    def median_rating(self): #T=A.S=O(m)
        entries = self.rating_index.range_query(0, 10)
        count = 0
        for rating, movie_ids in entries:
            count += len(movie_ids)
        if count == 0:
            return None
        left = (count - 1) // 2
        right = count // 2
        cumulative = 0
        left_rating = None
        right_rating = None
        for rating, movie_ids in entries:
            cumulative += len(movie_ids)

            if left_rating is None and cumulative > left:
                left_rating = rating
        
            if right_rating is None and cumulative > right:
                right_rating = rating
                break
        return (left_rating + right_rating) / 2

    def top_k_movies(self, k):
        if k <= 0:
            return []

        results = []
        entries = self.rating_index.range_query(0, 10)
        for rating, movie_ids in reversed(entries):
            for movie_id in movie_ids:
                results.append(self.movies[movie_id])
                if len(results) == k:
                    return results
        return results
                
    def rating_distribution(self):
        distribution = [0] * 10
        for rating, movie_ids in self.rating_index.range_query(0, 10):
            index = min(int(rating), 9)
            distribution[index] += len(movie_ids)
        return distribution

