# CineMatch 🎬
 
A content-based movie recommender built with Python, scikit-learn and Streamlit on the TMDB 5000 dataset. Pick a movie and get five similar ones, with posters and ratings from the TMDB API.

<img width="959" height="470" alt="image" src="https://github.com/user-attachments/assets/de380dc8-d59b-4588-aee8-ec5e74949978" />

## How it works
 
1. Each movie is described by its overview, genres, keywords, top 5 cast members and director.
2. Each feature is turned into a separate TF-IDF matrix.
3. The matrices are weighted and combined: cast 5, director 5, genres 2, overview 1, keywords 1.
4. Movies are compared using cosine similarity.
5. Only the top 10 neighbours of each movie are saved, so the model files stay under 1 MB.
 
## Results
 
A recommendation counts as **relevant** if it shares a director or a top-5 actor with the chosen movie, and at least one genre.
 
| Model | Precision@5 | Recall@5 | F1@5 |
|---|---|---|---|
| Word counts, 5,000-word limit (old) | 8.1% | 2.4% | 3.3% |
| Weighted TF-IDF (current) | 63.8% | 22.3% | 27.1% |
 
Precision@5 is averaged over 4,799 movies. Recall@5 and F1@5 are averaged over the 4,458 movies that have at least one relevant title.
 
The old model's word limit dropped most actor and director names.
 
### Limitations
 
- The relevance rule uses cast and director, which the model weights heavily. The scores show agreement with the rule, not user satisfaction.
- The weights were chosen using the same rule.
- The model does not learn from user ratings or viewing history.
 
## Setup
 
1. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Create `.streamlit/secrets.toml`:
   ```toml
   TMDB_API_KEY = "your_tmdb_key"
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```
 
## Rebuilding the model (optional)
 
Download the TMDB 5000 Movie Dataset from Kaggle, put both CSV files in `Datasets/`, and run all cells in `Movie-recommender-system.ipynb`.
 
## Next steps
 
- Evaluate against real user ratings from MovieLens.
- Try sentence embeddings for plot overviews.
 
