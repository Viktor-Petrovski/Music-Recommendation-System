import pandas as pd
import joblib
from sklearn.metrics.pairwise import euclidean_distances
from thefuzz import process

from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "clustered_music.csv"
SCALER_PATH = BASE_DIR / "models" / "scaler.pkl"
MODEL_PATH = BASE_DIR / "models" / "kmeans_model.pkl"

df = pd.read_csv(DATA_PATH)
scaler = joblib.load(SCALER_PATH)

features = ['danceability', 'energy', 'loudness', 'speechiness',
            'acousticness', 'instrumentalness', 'liveness', 'valence', 'tempo']
df_scaled = scaler.transform(df[features])

def find_from_df_scaled(idx):
    return df_scaled[idx]


def find_song_names_and_indices(user_input_list):
    """
    Matches user input against a combined 'Artist - Track' string.
    Returns the exact dataframe indices for the best matches.
    """
    matched_indices = []
    search_pool = (df['artists'] + " - " + df['track_name']).tolist()

    for user_query in user_input_list:
        match, score = process.extractOne(user_query, search_pool)
        if score > 75:
            idx = search_pool.index(match)
            matched_indices.append(idx)

    return matched_indices


def get_playlist_recommendations(liked_songs, n_recommendations=10):
    seed_indices = find_song_names_and_indices(liked_songs)

    if not seed_indices:
        return None, None

    seeds_df = df.iloc[seed_indices]
    avg_vector = df_scaled[seed_indices].mean(axis=0).reshape(1, -1)

    target_cluster = seeds_df['cluster'].mode()[0]
    cluster_members = df[df['cluster'] == target_cluster]
    cluster_indices = cluster_members.index

    distances = euclidean_distances(avg_vector, df_scaled[cluster_indices])

    results = pd.DataFrame({
        'track_name': cluster_members['track_name'],
        'artists': cluster_members['artists'],
        'distance': distances[0]
    }).sort_values(by='distance')

    results = results[~results['track_name'].isin(seeds_df['track_name'])]
    return results.head(n_recommendations), avg_vector