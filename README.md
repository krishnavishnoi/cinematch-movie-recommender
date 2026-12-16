# 🎬 CineMatch — Content-Based Movie Recommendation System

**CineMatch** is an interactive movie recommendation web application built with **Python**, **Scikit-Learn**, **Streamlit**, and the **TMDB API**. Enter a movie you love, and CineMatch uses natural language processing and cosine similarity to find the top 5 most similar films complete with posters, ratings, release dates, and overviews.

---

## ✨ Features

- **Content-Based Filtering:** Analyzes movie genres, keywords, plot overviews, top 3 cast members, and directors to compute similarity.
- **Live Movie Metadata:** Fetches real-time posters, TMDB ratings, release dates, and synopses via the TMDB v3 API.
- **Fast Caching:** Uses `@st.cache_resource` to vectorize and compute the similarity matrix once for instant subsequent searches.
- **Clean Dark UI:** Responsive 3-column card layout built with custom-styled Streamlit components.

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **Machine Learning & Data:** Pandas, Scikit-Learn (`CountVectorizer`, `cosine_similarity`)
- **External API:** The Movie Database (TMDB) API
- **Environment Management:** `python-dotenv`

---

## 📂 Project Structure

```text
cinematch-movie-recommender/
├── dataset/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
├── app.py                 # Streamlit web application & UI
├── movie_service.py       # Combines ML predictions with TMDB metadata
├── recommender.py         # Data preprocessing, vectorization & cosine similarity
├── tmdb_api.py            # TMDB API wrapper functions
├── test_tmdb.py           # Unit tests for TMDB API endpoints
├── test_integration.py    # CLI test for end-to-end recommendations
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variable template
├── .gitignore             # Ignored files & secrets
└── README.md              # Project documentation
