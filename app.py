
import streamlit as st
from movie_service import get_recommendations_with_details

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="CineMatch | Movie Recommendations",
    page_icon="🎬",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background-color: #10131c;
    color: white;
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #ffcc70;
}

.subtitle {
    text-align: center;
    color: #bbbbbb;
    font-size: 17px;
    margin-bottom: 30px;
}

.movie-title {
    font-size: 20px;
    font-weight: bold;
    color: #ffcc70;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">🎬 CineMatch</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Discover movies similar to your favourites</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🎥 About CineMatch")

    st.write(
        "CineMatch recommends movies using "
        "content-based machine learning."
    )

    st.write("### How to use")
    st.write("1. Enter a movie name.")
    st.write("2. Click Recommend.")
    st.write("3. Explore similar movies.")

# ---------------- SEARCH SECTION ----------------

st.subheader("🔍 Find Your Next Movie")

with st.form("movie_search"):
    movie_name = st.text_input(
        "Enter a movie title",
        placeholder="Example: Interstellar"
    )

    recommend_button = st.form_submit_button(
        "✨ Recommend Movies"
    )

# ---------------- SESSION STATE ----------------

if "recommendations" not in st.session_state:
    st.session_state.recommendations = []

if "searched_movie" not in st.session_state:
    st.session_state.searched_movie = ""

# ---------------- RECOMMENDATION LOGIC ----------------

if recommend_button:

    if movie_name.strip() == "":
        st.warning("Please enter a movie name.")

    else:
        with st.spinner("Finding similar movies..."):

            try:
                results = get_recommendations_with_details(
                    movie_name
                )

                st.session_state.recommendations = results
                st.session_state.searched_movie = movie_name

            except Exception as e:
                st.error(f"Something went wrong: {e}")

# ---------------- DISPLAY RESULTS ----------------

recommendations = st.session_state.recommendations

if recommendations:

    st.divider()

    st.subheader(
        f"🍿 Movies similar to {st.session_state.searched_movie}"
    )

    for start in range(0, len(recommendations), 3):

        cols = st.columns(3)

        for col, movie in zip(
            cols,
            recommendations[start:start + 3]
        ):

            with col:

                with st.container(border=True):

                    if movie.get("poster"):
                        st.image(
                            movie["poster"],
                            use_container_width=True
                        )
                    else:
                        st.info("Poster not available")

                    st.markdown(
                        f'<div class="movie-title">{movie["title"]}</div>',
                        unsafe_allow_html=True
                    )

                    st.write(
                        f"⭐ Rating: {movie.get('rating', 'N/A')}"
                    )

                    st.write(
                        f"📅 Release: "
                        f"{movie.get('release_date') or 'Unknown'}"
                    )

                    with st.expander("Movie Overview"):
                        st.write(
                            movie.get("overview")
                            or "No overview available."
                        )

elif recommend_button and movie_name.strip():
    st.info(
        "No recommendations found. "
        "Check the movie title or try another movie."
    )

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "CineMatch | Built with Python, Machine Learning, "
    "Streamlit and TMDB."
)
