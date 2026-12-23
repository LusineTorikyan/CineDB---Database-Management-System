from collections import deque

class MovieGraph:
    def __init__(self):
        self.adjacency = {}
        self.last_by_genre = {}

    def add_vertex(self, movie_id):
        if movie_id in self.adjacency:
            return False
        self.adjacency[movie_id] = set()
        return True

    def add_edge(self, id1, id2): #O(1) average
        if id1 not in self.adjacency or id2 not in self.adjacency:
            return False
        if id1 == id2:
            return False
        if id2 in self.adjacency[id1]:
            return False

        self.adjacency[id1].add(id2)
        self.adjacency[id2].add(id1)
        return True

    def remove_edge(self, id1, id2):
        if id1 not in self.adjacency or id2 not in self.adjacency:
            return False
        if id2 not in self.adjacency[id1]:
            return False
        self.adjacency[id1].remove(id2)
        self.adjacency[id2].remove(id1)
        return True

    def remove_vertex(self, movie_id): #O(1+deg(v)+g) average
        if movie_id not in self.adjacency:
            return False

        for neighbor in self.adjacency[movie_id]:
            self.adjacency[neighbor].remove(movie_id)
        del self.adjacency[movie_id]
        for genre in list(self.last_by_genre):
            if self.last_by_genre[genre] == movie_id:
                del self.last_by_genre[genre]
        return True

    def get_neighbors(self, movie_id):
        return self.adjacency.get(movie_id, set())

    def add_movie(self, movie):
        if not self.add_vertex(movie.movie_id):
            return False

        for genre in movie.genres:
            if genre in self.last_by_genre:
                previous_id = self.last_by_genre[genre]
                if previous_id in self.adjacency:
                    self.add_edge(movie.movie_id, previous_id)
            self.last_by_genre[genre] = movie.movie_id

        return True

    def build_graph(self, movies): #O(ng)
        for movie in movies.values():
            self.add_movie(movie)

    def bfs(self, movie_id, max_depth=2, limit=10):
        if movie_id not in self.adjacency:
            return []
        visited = {movie_id}
        queue = deque([(movie_id, 0)])
        results = []
        while queue and len(results) < limit:
            current_id, depth = queue.popleft()
            if depth >= max_depth:
                continue
            for neighbor in self.adjacency[current_id]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, depth+1))
                    results.append((neighbor, depth+1))
                    if len(results) >= limit:
                        break
        return results
            
