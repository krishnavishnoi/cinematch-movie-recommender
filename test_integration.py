
from movie_service import get_recommendations_with_details


movie_name = input(
    "Enter your favourite movie: "
)

recommendations = get_recommendations_with_details(
    movie_name
)

print("\nMOVIE RECOMMENDATIONS\n")

if recommendations:

    for i, movie in enumerate(
        recommendations, start=1
    ):

        print(f"\n{i}. {movie['title']}")

        print(
            "Rating:",
            movie["rating"]
        )

        print(
            "Release Date:",
            movie["release_date"]
        )

        print(
            "Overview:",
            movie["overview"]
        )

        print(
            "Poster URL:",
            movie["poster"]
        )

        print(
            "Similarity:",
            movie["similarity"]
        )

else:

    print("No recommendations available.")
