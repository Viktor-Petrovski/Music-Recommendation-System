import streamlit as st
from recommender_engine import get_playlist_recommendations, find_from_df_scaled
from graph_engine import create_radar_chart
import pandas as pd

@st.cache_data
def load_search_data():
    df_full = pd.read_csv('../data/clustered_music.csv')
    return df_full[['track_name', 'artists', 'track_genre', 'popularity']]

st.set_page_config(page_title="Music Explorer", layout="wide")
st.title("🎵 Personal Music Explorer")
df_search = load_search_data()

st.markdown("Enter a few songs you love, and the AI will find the 'mathematical center' of your musical taste.")

with st.expander("Search Database (Verify track and artist names)"):
    st.markdown("""
    **How to use:** 1. Click the **magnifying glass** (top right of the table) to search.  
    2. Find the exact **Artist** and **Track Name**.  
    3. Type them into the box below as `Artist - Song Name` for best results.
    """)
    st.dataframe(df_search, use_container_width=True, height=300)

st.divider()

st.sidebar.header("Settings")
num_rec = st.sidebar.slider("Number of recommendations", 5, 20, 10)

user_input = st.text_area(
    "Enter song names (one per line):",
    placeholder="Ramparts - John Frusciante",
    height=150
)

if st.button("Generate Playlist"):
    song_list = [line.strip() for line in user_input.split('\n') if line.strip()]
    recommendations, avg_vibe = get_playlist_recommendations(song_list, n_recommendations=num_rec)

    if recommendations is not None:
        st.subheader("Your Personalized Recommendations")
        st.dataframe(recommendations[['track_name', 'artists', 'distance']])

        st.divider()
        st.subheader("Recommendation Analysis")

        top_song_name = recommendations.iloc[0]['track_name']

        top_song_idx = recommendations.index[0]
        top_rec_features = find_from_df_scaled(top_song_idx)

        fig = create_radar_chart(top_rec_features, top_song_name)
        st.plotly_chart(fig, use_container_width=True)

        st.success("The 'Distance' shows how far these songs are from your average taste. Lower is closer!")
    else:
        st.error("We couldn't find those songs. Check your spelling!")