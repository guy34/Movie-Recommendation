# CineMatch 🎬
Content-based movie recommender using TMDB 5000 data, built with Streamlit.

![Results](screenshots/results.png)

## How it works
Overview, genres, keywords, cast and director are combined, stemmed,
vectorized with CountVectorizer and compared by cosine similarity.

## Setup
1. pip install -r requirements.txt
2. Create .streamlit/secrets.toml containing: API_KEY = "your_tmdb_key"
3. streamlit run app.py