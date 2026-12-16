
from recommender import recommend_movies
from tmdb_api import get_movie_details


# =====================================
# GET RECOMMENDED MOVIES WITH DETAILS
# =====================================

def get_recommendations_with_details(movie_name):

    # Step 1: Get recommendations from ML model
    recommendations = recommend_movies(movie_name)

    if not recommendations:
        return []

    movie_details_list = []

    # Step 2: Fetch details of each recommended movie
    for movie in recommendations:

        movie_id = movie["movie_id"]

        details = get_movie_details(movie_id)

        if details:

            poster_path = details.get("poster_path")

            poster_url = None

            if poster_path:
                poster_url = (
                    "https://image.tmdb.org/t/p/w500"
                    + poster_path
                )

            # Step 3: Prepare movie information
            movie_info = {

                "id": movie_id,

                "title": details.get(
                    "title", movie["title"]
                ),

                "overview": details.get(
                    "overview", ""
                ),

                "rating": details.get(
                    "vote_average", 0
                ),

                "release_date": details.get(
                    "release_date", ""
                ),

                "poster": poster_url,

                "similarity": movie["similarity"]

            }

            movie_details_list.append(movie_info)

    return movie_details_list
