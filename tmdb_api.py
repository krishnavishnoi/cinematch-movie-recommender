
import requests
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TMDB_TOKEN")

BASE_URL = "https://api.themoviedb.org/3"


# Function 1: Fetch Popular Movies
def fetch_popular_movies():

    url = f"{BASE_URL}/movie/popular"

    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {TOKEN}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()["results"]

    print("Error:", response.status_code)
    return []


# Function 2: Search Movie
def search_movie(query):

    url = f"{BASE_URL}/search/movie"

    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {TOKEN}"
    }

    params = {"query": query}

    response = requests.get(
        url,
        headers=headers,
        params=params
    )

    if response.status_code == 200:
        return response.json()["results"]

    print("Error:", response.status_code)
    return []


# Function 3: Get Movie Details
def get_movie_details(movie_id):

    url = f"{BASE_URL}/movie/{movie_id}"

    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {TOKEN}"
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:

        print("TMDB API Error:", e)

        return None

def get_movie_poster(movie_id):

    details = get_movie_details(movie_id)

    if details:

        poster_path = details.get("poster_path")

        if poster_path:
            return (
                "https://image.tmdb.org/t/p/w500"
                + poster_path
            )

    return None
if __name__ == "__main__":

    movie = get_movie_details(157336)

    if movie:

        print("Movie:", movie["title"])

        print("Rating:", movie["vote_average"])

        print("Release Date:", movie["release_date"])

        print("Overview:", movie["overview"])

        print("Poster:", movie["poster_path"])

    else:

        print("Unable to fetch movie details.")