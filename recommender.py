
import streamlit as st
import pandas as pd
import ast

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# 1. LOAD DATASETS
# ==========================================

def load_data():

    movies = pd.read_csv(
        "dataset/tmdb_5000_movies.csv"
    )

    credits = pd.read_csv(
        "dataset/tmdb_5000_credits.csv"
    )

    # Merge both datasets
    movies = movies.merge(
        credits,
        left_on="id",
        right_on="movie_id"
    )

    return movies


# ==========================================
# 2. DATA PREPROCESSING
# ==========================================

def safe_convert(text):

    if pd.isna(text):
        return []

    try:
        data = ast.literal_eval(text)

        return [
            item["name"]
            for item in data
            if isinstance(item, dict) and "name" in item
        ]

    except (ValueError, SyntaxError, TypeError):
        return []


def get_cast(text):

    return safe_convert(text)[:3]


def get_director(text):

    if pd.isna(text):
        return []

    try:
        data = ast.literal_eval(text)

        for item in data:

            if (
                isinstance(item, dict)
                and item.get("job") == "Director"
            ):
                return [item["name"]]

    except (ValueError, SyntaxError, TypeError):
        return []

    return []


# ==========================================
# 3. PREPARE MOVIE DATA
# ==========================================

def prepare_data(movies):

    # Select required columns
    movies = movies[
        [
            "movie_id",
            "title_x",
            "genres",
            "keywords",
            "overview",
            "cast",
            "crew"
        ]
    ].copy()

    # Rename title column
    movies.rename(
        columns={"title_x": "title"},
        inplace=True
    )

    # Remove missing titles
    movies.dropna(
        subset=["title"],
        inplace=True
    )

    # Remove duplicate movies
    movies.drop_duplicates(
        subset=["movie_id"],
        inplace=True
    )

    # Fill missing overview
    movies["overview"] = (
        movies["overview"].fillna("")
    )

    # Convert genres and keywords
    movies["genres"] = (
        movies["genres"].apply(safe_convert)
    )

    movies["keywords"] = (
        movies["keywords"].apply(safe_convert)
    )

    # Extract top three actors
    movies["cast"] = (
        movies["cast"].apply(get_cast)
    )

    # Extract director
    movies["crew"] = (
        movies["crew"].apply(get_director)
    )

    # Convert overview into list
    movies["overview"] = (
        movies["overview"].apply(lambda x: x.split())
    )

    # Combine all features into tags
    movies["tags"] = (
        movies["overview"]
        + movies["genres"]
        + movies["keywords"]
        + movies["cast"]
        + movies["crew"]
    )

    # Convert tags into lowercase strings
    movies["tags"] = movies["tags"].apply(
        lambda x: " ".join(
            str(word).lower() for word in x
        )
    )

    # Keep only required columns
    movies = movies[
        ["movie_id", "title", "tags"]
    ].reset_index(drop=True)

    return movies


# ==========================================
# 4. CREATE MOVIE VECTORS
# ==========================================

def create_vectors(movies):

    cv = CountVectorizer(
        max_features=5000,
        stop_words="english"
    )

    vectors = cv.fit_transform(
        movies["tags"]
    )

    return vectors


# ==========================================
# 5. CALCULATE COSINE SIMILARITY
# ==========================================

def calculate_similarity(vectors):

    similarity = cosine_similarity(vectors)

    return similarity


# ==========================================
# 6. RECOMMEND MOVIES
# ==========================================

def recommend_movies(movie_name):

    movie_name = movie_name.strip().lower()

    # Find matching movie
    matches = movies[
        movies["title"].str.lower() == movie_name
    ]

    if matches.empty:

        print("Movie not found in dataset!")

        return []

    # Get movie index
    movie_index = matches.index[0]

    # Get similarity scores
    distances = similarity[movie_index]

    # Sort movies by similarity
    movie_list = sorted(
        enumerate(distances),
        reverse=True,
        key=lambda x: x[1]
    )

    # Select top five excluding selected movie
    movie_list = [
        item for item in movie_list
        if item[0] != movie_index
    ][:5]

    recommendations = []

    for item in movie_list:

        recommended_movie = movies.iloc[item[0]]

        recommendations.append({
            "movie_id": int(recommended_movie["movie_id"]),
            "title": recommended_movie["title"],
            "similarity": round(float(item[1]), 4)
        })

    return recommendations


# ==========================================
# 7. INITIALIZE RECOMMENDATION SYSTEM
# ==========================================

@st.cache_resource
def initialize_recommender():

    raw_movies = load_data()

    processed_movies = prepare_data(raw_movies)

    vectors = create_vectors(processed_movies)

    similarity_matrix = calculate_similarity(vectors)

    return processed_movies, similarity_matrix


movies, similarity = initialize_recommender()


# ==========================================
# 8. TEST THE RECOMMENDATION SYSTEM
# ==========================================

if __name__ == "__main__":

    print("\nMOVIE RECOMMENDATION SYSTEM")

    movie_name = input(
        "\nEnter a movie name: "
    )

    recommendations = recommend_movies(
        movie_name
    )

    print("\nTOP 5 RECOMMENDED MOVIES\n")

    if recommendations:

        for i, movie in enumerate(
            recommendations, start=1
        ):

            print(
                f"{i}. {movie['title']} "
                f"(Similarity: {movie['similarity']})"
            )

    else:

        print("No recommendations found.")
