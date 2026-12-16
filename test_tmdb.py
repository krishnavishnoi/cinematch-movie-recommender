
from tmdb_api import (
    fetch_popular_movies,
    search_movie,
    get_movie_details
)

# Test 1: Popular Movies
movies = fetch_popular_movies()

print("\nPOPULAR MOVIES")

for movie in movies[:5]:
    print(movie["title"])


# Test 2: Search Movie
results = search_movie("Interstellar")

print("\nSEARCH RESULTS")

for movie in results[:5]:
    print(movie["title"])


# Test 3: Movie Details
if results:
    movie_id = results[0]["id"]

    details = get_movie_details(movie_id)

    print("\nMOVIE DETAILS")
    print("Title:", details["title"])
    print("Rating:", details["vote_average"])
    print("Overview:", details["overview"])
