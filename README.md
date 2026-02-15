# 🎵 AI Music Explorer: Context-Aware Recommendation Engine

An end-to-end Machine Learning application that utilizes unsupervised learning to categorize 114,000+ tracks and provide mathematically-backed music recommendations.

## Overview
This project moves beyond simple keyword matching. It uses **K-Means Clustering** and **Euclidean Distance** metrics to analyze the songs. By calculating the "mathematical center" of a user's favorite tracks, the engine can suggest new music that fits a specific "taste" across 9 different audio dimensions.

---

### Project Link
```https://music-explorer.streamlit.app/```

## Data Engineering & Feature Selection

### Why these 9 attributes?
I isolated specific audio features while discarding metadata (like popularity or release date) to ensure recommendations are based purely on **sound profile**.

| Feature              | Description                               | Importance to Recommendation                        |
|:---------------------|:------------------------------------------|:----------------------------------------------------|
| **Danceability**     | Tempo, rhythm stability, beat strength.   | Distinguishes between ambient tracks and club hits. |
| **Energy**           | Perceptual measure of intensity/activity. | Separates high-intensity rock/EDM from soft jazz.   |
| **Loudness**         | Overall volume in decibels (dB).          | Helps normalize the "presence" of the track.        |
| **Speechiness**      | Presence of spoken words.                 | Distinguishes between Rap and Melodic songs.        |
| **Acousticness**     | Confidence measure of acoustic nature.    | Identifies "unplugged" vs. synthesized tracks.      |
| **Instrumentalness** | Likelihood of no vocal content.           | Critical for finding post-rock or classical music.  |
| **Liveness**         | Presence of an audience/live recording.   | Separates studio albums from concert recordings.    |
| **Valence**          | Musical positiveness/cheerfulness.        | Matches the "mood" (Happy/Bright vs. Sad/Dark).     |
| **Tempo**            | Beats per minute (BPM).                   | Ensures the rhythmic pace remains consistent.       |

### Data Preparation Pipeline
1. **Deduplication:** Removed entries with identical track names and artists to prevent recommendation loops.
2. **Handling Missing Values:** Dropped null entries to maintain vector integrity.
3. **Feature Scaling:** Used `StandardScaler` to normalize the data. 
    > **Note:** Scaling is critical. Without it, a feature like **Tempo** (avg. 120) would mathematically overpower a feature like **Valence** (range 0-1).

---

## Machine Learning Methodology

### 1. Hyperparameter Tuning: The Elbow Method
To find the optimal number of clusters ($K$), I calculated the **Inertia** (sum of squared distances to the nearest cluster center) for $K=1$ through $K=20$. 
* I identified the "Elbow" at **$K=13$**, which provides the best balance between granularity and cluster cohesion.



### 2. K-Means Clustering
The model groups the 114k songs into 13 distinct clusters. By pre-clustering the data, the recommendation engine can significantly narrow its search space, ensuring high performance even with large datasets.

---

## Recommendation Logic

### The "Centroid" Strategy
Unlike basic recommenders that look at a single song, this system handles **playlists**. 
1. **Fuzzy Matching:** Uses `thefuzz` library to correct user typos and find the exact song in the database.
2. **Vector Averaging:** When multiple songs are entered, the engine calculates the **Average Vector** (the Centroid) of those songs in 9D space.
3. **Euclidean Distance:** The engine finds the songs within the same cluster that have the smallest geometric distance to that Average Vector.



---

## Application Architecture

The project is split into three modular components for better maintainability and deployment:

1. **`recommender_engine.py`**: Handles data loading, fuzzy matching, and distance calculations.
2. **`graph_engine.py`**: Uses `Plotly` to generate **Radar Charts** (Spider Charts) that visually compare the DNA of the recommendation against the user's taste.
3. **`app.py`**: A `Streamlit` web interface that allows users to interact with the model in real-time.



---

## How to Run the Project

### Option 1: Running Locally (Standard)
1. Ensure Python 3.11+ is installed.
2. Install Dependencies:
pip install -r requirements.txt
3. Launch the Web Interface:
streamlit run src/app.py
Note: On Windows systems, if python is not recognized, use the Python launcher: py -m streamlit run src/app.py.

### Option 2: Running with Docker (Recommended for Portability)
This project is containerized to ensure it runs identically on any machine, bypassing local environment conflicts.

1. Build the Image:
docker build -t music-explorer .
2. Run the Container:
docker run -p 8501:8501 music-explorer
3. Access the App:
Open your browser and navigate to http://localhost:8501

---

### Input Format
The engine utilizes fuzzy matching to find tracks. For the highest accuracy, enter one song per line in the following format:
Artist - Song Name

Example Input:
Ramparts - John Frusciante 

---

## Tech Stack
* Language: Python 3.11
* Framework: Streamlit (Web UI)
* ML Libraries: Scikit-learn (K-Means), Pandas (Data Processing), Joblib (Model Persistence)
* Visualization: Plotly (Interactive Radar Charts)
* Containerization: Docker