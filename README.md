# 🎬 CineDB
### Movie Management and Discovery System

American University of Armenia,
Lusine Torikyan,
2026

## 1. Project Overview

CineDB is a scalable in-memory movie management and discovery system designed to efficiently handle one million movie records. 

The system combines AVL trees, dictionaries, and graph data structures to support efficient data retrieval, record management, range queries, movie discovery and statistical analysis. 

With an interactive Streamlit interface, users can explore and manage the movie database without directly interacting with the underlying data structures. 

The main objective of this project is to apply data structures and algorithms to a large-scale, real world datasets. 

## 2. Features

### Search Movies

- Search movies by unique movie ID.
- Search movies by full or partial title.
- Case-insensitive title search.
- Retrieve movies within a specified rating range.
- Display detailed movie information.

### Movie Management

- Insert new movie records.
- Delete existing movies.
- Modify movie ratings.
- Prevent duplicate movie IDs.
- Maintain consistency between storage, indexes, and graph connections.

### Movie Discovery

- Discover related movies through genre-based graph connections.
- Explore direct and indirect movie relationships using BFS.
- Customize the maximum discovery depth.
- Customize the number of returned movies.
- Display the graph distance between movies.

### Analytics

- Minimum movie rating.
- Maximum movie rating.
- Average movie rating.
- Median movie rating.
- Top-K highest-rated movies.
- Interactive rating distribution chart.

### User Interface

- Interactive Streamlit application.
- Cinematic dark theme with golden accents.
- Sidebar navigation.
- Structured movie information cards.
- Interactive tables, sliders, and forms.

## 3. Dataset

The project uses a real-world movie dataset obtained from Kaggle.

**Dataset:** Full TMDB Movies Dataset

**Source:**
[Full TMDB Movies Dataset](https://www.kaggle.com/datasets/asaniczka/tmdb-movies-dataset-2023-930k-movies)

| Property | Value |
|---|---:|
| Original number of records | 1,538,765 |
| Records after duplicate and missing title removal | 1,537,338 |
| Final number of records | 1,000,000 |
| Number of stored attributes | 7 |

### Dataset Schema

| Attribute | Data Type | Description |
|---|---|---|
| movie_id | Integer | Unique movie identifier |
| title | String | Movie title |
| rating | Float | Average movie rating |
| vote_count | Integer | Number of recorded votes |
| duration | Integer | Movie duration in minutes |
| genres | List of strings | Movie genres |
| release_year | Nullable integer | Year of release |

Movie relationships are additionally represented through a graph stored separately from the individual movie records.

### Data Preprocessing

The original dataset was processed using Pandas.

The preprocessing steps included:

1. Selecting relevant movie attributes.
2. Removing duplicate movie IDs.
3. Removing records with missing titles.
4. Extracting release years from release dates.
5. Converting genre strings into lists.
6. Renaming attributes for consistency.
7. Prioritizing movies with available genre information and higher vote counts.
8. Selecting one million movie records.
9. Saving the cleaned dataset as a pickle file.

Missing genres are represented by empty lists, while missing release years are preserved as missing values.

Movies without recorded votes are considered unrated and are excluded from rating-based analytics and the rating index.

## 4. Data Structures and Algorithms

### Dictionary

A Python dictionary is used as the primary storage structure.

Each movie ID maps to its corresponding Movie object.

This provides efficient access to stored movie records and supports the integration of indexes and graph relationships.

### AVL Trees

Two AVL trees are implemented from scratch.

#### Movie ID Index

- Key: Movie ID
- Value: Movie object

This index supports efficient movie lookup using unique identifiers.

#### Rating Index

- Key: Movie rating
- Value: Set of movie IDs with that rating

The rating index supports efficient range queries and statistical operations.

AVL trees maintain their balance through rotations after insertion and deletion, ensuring logarithmic tree height.

The implementation uses the inorder predecessor when deleting a node with two children.

### Graph

An undirected, unweighted graph represents relationships between movies based on shared genres.

The graph is implemented using an adjacency map, where each movie ID maps to a set of neighboring movie IDs.

Instead of connecting every pair of movies that shares a genre, each movie is connected to the previously processed movie within each of its genres.

This approach creates a sparse graph and avoids the excessive memory and computational costs of constructing all possible genre-based
connections.

### Breadth-First Search (BFS)

Breadth-First Search is used to discover related movies.

The algorithm explores movies in increasing order of graph distance from the selected movie.

Users can specify the maximum traversal depth and the maximum number of returned movies.

## 5. Project Structure

```text
CineDB/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   └── movies_cleaned.pkl
│
├── movie.py
├── avl.py
├── graph.py
├── dataset.py
├── app.py
├── README.md
└── report.pdf
```

### File Descriptions

| File | Purpose |
|---|---|
| movie.py | Dataset preprocessing and cleaning |
| avl.py | AVL tree implementation |
| graph.py | Graph representation and BFS traversal |
| dataset.py | Movie class, database management, indexing, queries, and analytics |
| app.py | Application entry point and Streamlit user interface |
| config.toml | Streamlit theme configuration |
| movies_cleaned.pkl | Cleaned dataset containing one million movies |
| README.md | Project documentation and usage instructions |
| report.pdf | Technical report and complexity analysis |

## 6. Technologies Used

- Python
- Pandas
- Streamlit
- HTML and CSS
- Python Collections
- Python Time module

The AVL trees and graph algorithms are implemented manually rather than using external data structure libraries.

## 7. Installation

Make sure Python is installed on your computer.

Open a terminal in the main project directory and install the required dependencies:

Ensure that the cleaned dataset is located at:

```text
data/movies_cleaned.pkl
```

Only load pickle files from trusted sources.

## 8. Running the Application

From the main project directory, run:

```bash
python -m streamlit run app.py
```

Streamlit will open the application in your web browser.

The application constructs the movie database, AVL indexes, and graph during initialization.

The initial construction may take several seconds depending on the available hardware and system conditions.

Streamlit resource caching is used to prevent unnecessary database reconstruction during subsequent interactions.

## 9. Application Usage

### Search Movies

Select one of the available search methods:

- Movie ID
- Movie Title
- Rating Range

Enter the required search information and execute the query.

For example, searching for movie ID `27205` retrieves Inception.

### Manage Movies

Select one of the available management operations:

- Insert Movie
- Delete Movie
- Update Rating

Provide the required information and confirm the operation.

Movie IDs must be unique.

### Discover Movies

1. Enter a movie title.
2. Select a movie from the matching results.
3. Choose the discovery depth.
4. Choose the maximum number of related movies.
5. Click Discover Movies.

Lower discovery depths explore direct connections, while higher depths allow broader and more indirect discoveries.

Graph distance represents the number of connections between movies, rather than a numerical similarity score.

### Analytics

The Analytics page provides:

- Minimum rating.
- Maximum rating.
- Average rating.
- Median rating.
- Rating distribution chart.
- Top-K highest-rated movies.

Only movies with recorded votes are included in rating-based statistics.

## 10. Performance

The database was tested using different dataset sizes.

The following measurements were obtained during development:

| Number of Movies | Database Construction Time |
|---:|---:|
| 10,000 | 0.243 seconds |
| 100,000 | 2.824 seconds |
| 1,000,000 (Run 1) | 24.154 seconds |
| 1,000,000 (Run 2) | 12.253 seconds |

Construction time includes the creation of movie objects, dictionary storage, AVL indexes, and graph connections.

The measurements exclude the time required to read the cleaned dataset from disk.

Actual execution times may vary depending on hardware, memory availability, and system conditions.

The theoretical time and space complexity of the implemented operations is discussed in the accompanying technical report.

## 11. Limitations

- The database is stored in memory. Changes are not permanently saved when the application is restarted.
- Loading one million movie records requires sufficient RAM.
- Title searches use linear traversal rather than a separate title index.
- Movies with missing genre information cannot participate in genre-based discovery unless connections are added.
- The graph represents selected genre-based relationships rather than every possible connection between movies.
- Graph connections depend on the order in which movies are processed.
- Graph-based discovery is not a personalized recommendation system.
- Deleting a movie removes its graph connections but does not reconstruct the original genre chains.
- The selected dataset prioritizes genre availability and vote counts and is therefore not a random sample of the original dataset.
- Highest-rated movies are ranked by rating without a minimum
  vote-count threshold.

## 12. Conclusion

CineDB demonstrates how fundamental data structures and algorithms can be combined to build a scalable and interactive data management system.

The project integrates AVL trees for efficient indexing, dictionaries for record storage, adjacency maps for graph representation, and
Breadth-First Search for movie discovery.

The system successfully manages one million movie records while providing search, modification, range queries, graph traversal, and analytical functionality through an interactive user interface.

---

Developed by Lusine Torikyan

American University of Armenia

DS115 – Data Structures and Algorithms in Data Science, 2026