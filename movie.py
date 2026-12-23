import pandas as pd

columns = [
    "id",
    "title",
    "genres",
    "release_date",
    "vote_average",
    "vote_count",
    "runtime"
]

df = pd.read_csv(
    "data/TMDB_movie_dataset.csv",
    usecols=columns
)

df = df.drop_duplicates(subset=["id"])
df = df.dropna(subset=["title"])

df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
df["release_year"] = df["release_date"].dt.year.astype("Int64")
df = df.drop(columns=["release_date"])

def parse_genres(genres):
    if pd.isna(genres):
        return []
    return genres.split(", ")
df["genres"] = df["genres"].apply(parse_genres)

df = df.rename(columns={
    "id": "movie_id",
    "vote_average": "rating",
    "runtime": "duration"
})

df["has_genres"] = df["genres"].apply(len) > 0
df = df.sort_values(
    by=["has_genres", "vote_count"],
    ascending=[False, False]
)
df = df.head(1000000)
df = df.drop(columns=["has_genres"])
df = df.reset_index(drop=True)

df.to_pickle("data/movies_cleaned.pkl")