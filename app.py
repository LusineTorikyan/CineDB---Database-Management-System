import streamlit as st
import pandas as pd
from dataset import Movie, MovieDatabase
#import time

st.set_page_config(
    page_title = "CineDB",
    page_icon = "🎞",
    layout = "wide"
)
st.markdown("""
<style> 
    section[data-testid="stSidebar"] hr{
        margin-top: 12px;
        margin-bottom: 12px:
    }
    section[data-testid="stSidebar"]
    [data-testid="stVerticalBlock"]{
    gap:0.7rem;
    }
</style>
<h1 style="color: #E5B94F; font-size: 48px;"> 🎞 CineDB </h1> 
<p style="color: #A0A7B4; font-size: 18px;"> Movie management and discovery system </p>

""", unsafe_allow_html=True)
st.divider()

@st.cache_resource
def load_database():
    df = pd.read_pickle("data/movies_cleaned.pkl")
    #start = time.perf_counter()
    db = MovieDatabase()
    db.load_data(df)
    #end=time.perf_counter()
    #print(f"Database construction time: {end-start:.3f} seconds")
    return db
db = load_database()
st.sidebar.title("🎞 CineDB")
st.sidebar.caption("Explore more movies")
st.sidebar.divider()
st.sidebar.metric("Total Movies", f"{len(db.movies):,}")
st.sidebar.divider()
page = st.sidebar.radio(
    "Navigation",
    ["Search Movies", "Manage Movies", "Discover Movies", "Analytics"],
    format_func=lambda p: {
        "Search Movies": "🔍 Search Movies",
        "Manage Movies": "🎞 Manage Movies",
        "Discover Movies": "🧭 Discover Movies",
        "Analytics": "📊 Analytics"
    }[p]
)
st.sidebar.divider()
st.sidebar.caption("DS115 | Data Structures & Algorithms")

st.header(page)
if page == "Search Movies":
    search_type = st.radio(
        "Search by",
        ["Movie ID", "Movie Title", "Rating Range"]
    )
    if search_type == "Movie ID":
        movie_id = st.number_input(
            "Enter Movie ID",
            min_value = 1,
            step = 1
        )
        if st.button("Search"):
            movie = db.search(movie_id)
            if movie is None:
                st.warning("Movie Not Found")
            else:
                st.success("Movie Found!")
                with st.container(border=True):
                    col1, col2 = st.columns([3,1])
                    with col1:
                        st.subheader(movie.title)
                        st.caption(f"Movie ID: {movie.movie_id}")
                    with col2:
                        st.metric(
                            "⭐ Rating",
                            f"{movie.rating:.3f}" if movie.vote_count > 0 else "Unrated"
                        )
                    st.divider()
                    col1, col2, col3 = st.columns(3)
                    col1.metric(
                        "Release Year", str(movie.release_year) if pd.notna(movie.release_year) else "Unknown"
                    )
                    col2.metric(
                        "Duration", f"{movie.duration} min"if movie.duration>0 else "Unknown"
                    )
                    col3.metric("Vote Count", f"{movie.vote_count:,}")
                    st.divider()
                    st.markdown("**Genres**")
                    st.write(" | ".join(movie.genres) or "Unknown")
                
    elif search_type == "Rating Range":
        low, high = st.slider(
            "Select Rating Range",
            min_value = 0.0,
            max_value = 10.0,
            value=(7.0, 9.0),
            step = 0.1
        )
        if st.button("Search by Rating"):
            movies = db.search_by_rating(low, high, limit = 100)
            if not movies:
                st.warning("No Movies Found")
            else:
                st.success(f"Displaying {len(movies)} matching movies.")
                rows = []
                for movie in movies:
                    rows.append({
                        "ID": movie.movie_id,
                        "Title": movie.title,
                        "Rating": movie.rating,
                        "Year": movie.release_year,
                        "Genres": ", ".join(movie.genres)
                    })
                st.dataframe(rows)
    elif search_type == "Movie Title":
        title = st.text_input("Enter Movie Title")
        if st.button("Search by Title"):
            movies = db.search_by_title(title)
            if not movies:
                st.warning("No Movies Found")
            else:
                st.success(f"Displaying {len(movies)} matching movies.")
                rows = []
                for movie in movies:
                    rows.append({
                        "ID": movie.movie_id,
                        "Title": movie.title,
                        "Rating": movie.rating,
                        "Year": movie.release_year,
                        "Genres": ", ".join(movie.genres)
                    })
                st.dataframe(rows)
elif page == "Manage Movies":
    operation = st.radio(
        "Select Operation",
        ["Insert Movie", "Delete Movie", "Update Rating"]
    )
    if operation == "Delete Movie":
        movie_id = st.number_input(
            "Enter Movie ID to Delete",
            min_value = 1,
            step = 1
        )
        if st.button("Delete Movie"):
            if db.delete(movie_id):
                st.success("Movie Deleted Successfully!")
            else:
                st.warning("Movie Not Found")
    elif operation == "Update Rating":
        movie_id = st.number_input(
            "Enter Movie ID",
            min_value = 1,
            step = 1
        )
        new_rating = st.number_input(
            "Enter New Rating",
            min_value = 0.0,
            max_value = 10.0,
            step = 0.1
        )
        if st.button("Update Rating"):
            if db.update_rating(movie_id, new_rating):
                st.success("Rating Updated Successfully!")
            else:
                st.warning("Movie not found or rating cannot be updated.")
    elif operation == "Insert Movie":
        with st.form("insert_movie_form"):
            movie_id = st.number_input(
                "Movie ID", min_value = 1, step = 1
            )
            title = st.text_input("Movie Title")
            rating = st.number_input(
                "Rating", min_value=0.0, max_value=10.0
            )
            vote_count = st.number_input(
                "Vote Count", min_value=0, step=1
            )
            duration = st.number_input(
                "Duration (minutes)", min_value=0, step = 1
            )
            genres = st.text_input("Genres (comma-seperated)")
            release_year = st.number_input(
                "Release Year", min_value= 1888, max_value = 2100, value = 2026, step = 1
            )
            submitted = st.form_submit_button("Insert Movie")
            if submitted:
                if not title.strip():
                    st.warning("Movie title cannot be empty.")
                else:
                    genre_list = [
                        genre.strip()
                        for genre in genres.split(",")
                        if genre.strip()
                    ]
                    movie = Movie(
                        movie_id,
                        title.strip(),
                        rating,
                        vote_count,
                        duration,
                        genre_list,
                        release_year
                    )
                    if db.insert(movie):
                        st.success("Movie Inserted Successfully!")
                    else:
                        st.warning("A movie with this ID already exists.")
elif page == "Discover Movies":
    st.write("Discover related movies through genre-based connections")

    title = st.text_input("Enter Movie Title")
    if title.strip():
        matches = db.search_by_title(title)
        if not matches:
            st.warning("No Movies Found")
        else:
            movie = st.selectbox(
                "Select Movie",
                matches, format_func=lambda m: f"{m.title} ({m.release_year}) | ID: {m.movie_id}"
            )
            st.caption(
                f"⭐ Rating: {movie.rating:.3f}/10"
                if movie.vote_count > 0 else "Unrated"
            )
            col1, col2 = st.columns(2)
            with col1:

                max_depth = st.slider(
                    "Maximum Connection Depth",
                    min_value = 1,
                    max_value=5,
                    value= 2,
                    help="Lower values explore direct connections, higher values allow broader, more indirect discovers."
                )
            with col2:
                limit = st.slider(
                        "Number of Related Movies",
                        min_value = 1,
                        max_value = 50,
                        value = 10
                    )
            if st.button("Discover Movies", type="primary"):
                st.subheader(f"Movies related to {movie.title}")
                results = db.discover_movies(
                    movie.movie_id, max_depth, limit
                )
                if not results:
                    st.info("No related movies found")
                else:
                    rows = []
                    for related_movie, distance in results:
                        rows.append({
                            "ID": related_movie.movie_id,
                            "Title": related_movie.title,
                            "Rating": related_movie.rating,
                            "Genres": ", ".join(related_movie.genres),
                            "Distance": distance
                        })
                    st.dataframe(rows)
elif page == "Analytics":
    st.subheader("Rating Statistics")
    minimum = db.min_rating()
    maximum = db.max_rating()
    average = db.average_rating()
    median = db.median_rating()

    if minimum is None:
        st.info("No rated movies available.")
    else:
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Minimum Rating", f"{minimum: .3f}")
        col2.metric("Maximum Rating", f"{maximum: .3f}")
        col3.metric("Average Rating", f"{average: .3f}")
        col4.metric("Median Rating", f"{median: .3f}")
    
    st.divider()

    st.subheader("Rating Distribution")
    distribution = db.rating_distribution()
    chart_data = pd.DataFrame({
        "Rating": [f"{i}-{i+1}" for i in range(10)],
        "Movies": distribution
    })
    st.bar_chart(
        chart_data,
        x="Rating",
        y = "Movies",
        color = "#E5B94F"
    )
    st.caption("Only movies with recorded votes are included")
    st.divider()

    st.subheader("Highest-rated Movies")
    k = st.slider(
        "Number of Movies",
        min_value = 1,
        max_value = 100,
        value = 10
    )
    movies = db.top_k_movies(k)
    rows = []
    for movie in movies:
        rows.append({
            "ID": movie.movie_id,
            "Title": movie.title,
            "Rating": movie.rating,
            "Vote Count": movie.vote_count,
            "Year": movie.release_year
        })
    st.dataframe(rows)

