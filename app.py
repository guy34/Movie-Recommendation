import streamlit as st
import pickle as pkl
import pandas as pd
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
st.set_page_config(
    page_title="CineMatch",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #111116;
    color: white;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1 {
    text-align: center;
    font-weight: 800;
}

.movie-card {
    background: #202027;
    padding: 12px;
    border-radius: 12px;
    border: 1px solid #33333d;
    min-height: 90px;
}

.movie-name {
    font-size: 15px;
    font-weight: 650;
    line-height: 1.4;
    height: 4.2em;
    overflow: hidden;
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
}

div.stButton > button {
    background-color: #e50914;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #b20710;
    color: white;
    border: none;
}
</style>
""", unsafe_allow_html=True)

session = requests.Session()

retry = Retry(total=3,backoff_factor=1,status_forcelist=[429, 500, 502, 503, 504],allowed_methods=["GET"]
)

session.mount("https://", HTTPAdapter(max_retries=retry))
API_KEY = st.secrets["TMDB_API_KEY"]
api = "https://api.themoviedb.org/3/movie/{}"
neighbors = pkl.load(open('neighbors.pkl', 'rb'))

movies = pkl.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies)
@st.cache_data(ttl=86400)
def fetch_movie_details(movie_id):
    try:
        response = session.get(
            api.format(movie_id),
            params={"api_key": API_KEY, "language": "en-US"},
            timeout=10
        )
        response.raise_for_status()

        data = response.json()

        poster_path = data.get('poster_path')

        poster = (
            "https://image.tmdb.org/t/p/w500/" + poster_path
            if poster_path else None
        )

        return {
            "poster": poster,
            "rating": data.get('vote_average'),
            "release_date": data.get('release_date')
        }

    except requests.exceptions.RequestException as e:
        print(f"Movie fetching error for {movie_id}: {type(e).__name__}")
        return None

def recommend(movie_index):
    recommend_movies = []
    recommend_movies_details = []

    for i in neighbors[movie_index][:5]:
        movie_id = movies.iloc[i].id
        recommend_movies.append(movies.iloc[i].label)
        recommend_movies_details.append(fetch_movie_details(movie_id))

    return recommend_movies, recommend_movies_details

st.title("🎬 CineMatch")
st.caption("Discover your next favourite movie.")

st.divider()

st.subheader("Choose a movie")

option = st.selectbox(
    'Search your favourite movie',
    movies.index,
    format_func=lambda i: movies.at[i, 'label']
)

if st.button("✨ Recommend Movies", use_container_width=True):

    names, details = recommend(option)

    st.divider()

    st.subheader("Recommended For You")
    st.caption(f"Movies similar to {movies.at[option, 'label']}")

    cols = st.columns(5, gap="medium")

    for index, col in enumerate(cols):

        with col:

            with st.container(border=True):

                movie = details[index]

                if movie and movie["poster"]:
                    st.image(
                        movie["poster"],
                        use_container_width=True
                    )
                else:
                    st.info("Poster unavailable")

                st.markdown(f"**{names[index]}**")

                if movie:
                    rating = movie["rating"]

                    rating_text = (
                        f"⭐ {rating:.1f}/10"
                        if rating is not None else "Rating unavailable"
                    )

                    st.caption(rating_text)