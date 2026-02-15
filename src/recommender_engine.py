import pandas as pd
import joblib
from sklearn.metrics.pairwise import euclidean_distances
from thefuzz import process


df = pd.read_csv('../data/clustered_music.csv')
scaler = joblib.load('../models/scaler.pkl')

features = ['danceability', 'energy', 'loudness', 'speechiness',
            'acousticness', 'instrumentalness', 'liveness', 'valence', 'tempo']
df_scaled = scaler.transform(df[features])

def find_from_df_scaled(idx):
    return df_scaled[idx]

def find_song_names(user_input_list):
    valid_names = []
    all_names = df['track_name'].tolist()

    for name in user_input_list:
        match, score = process.extractOne(name, all_names)
        if score > 80:
            valid_names.append(match)
    return valid_names


def get_playlist_recommendations(liked_songs, n_recommendations=10):

    verified_songs = find_song_names(liked_songs)
    seeds_df = df[df['track_name'].isin(verified_songs)]

    if seeds_df.empty:
        return None

    seed_indices = seeds_df.index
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

    results = results[~results['track_name'].isin(verified_songs)]

    return results.head(n_recommendations), avg_vector