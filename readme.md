# CineMatch 🎬
Content-based movie recommender using TMDB 5000 data, built with Streamlit.

![Results](screenshots/results.png)

## How it works
Overview, genres, keywords, cast and director are combined, stemmed,
vectorized with CountVectorizer and compared by cosine similarity.

## Setup
1. `pip install -r requirements.txt`
2. Create `.streamlit/secrets.toml` containing `TMDB_API_KEY = "your_tmdb_key"`
3. `streamlit run app.py`

## Rebuilding the model (optional)
Download the TMDB 5000 Movie Dataset from Kaggle, put both CSV files
in `Datasets/`, and run `Movie-recommender-system.ipynb`.
