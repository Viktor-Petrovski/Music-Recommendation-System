import streamlit as st
from recommender_engine import get_playlist_recommendations, find_from_df_scaled
from graph_engine import create_radar_chart

st.set_page_config(page_title="Music Explorer", layout="wide")
st.title("🎵 Personal Music Explorer")
st.markdown("Enter a few songs you love, and the AI will find the 'mathematical center' of your musical taste.")
st.sidebar.header("Settings")
num_rec = st.sidebar.slider("Number of recommendations", 5, 20, 10)

user_input = st.text_area("Enter song names (one per line):")

if st.button("Generate Playlist"):
    song_list = [s.strip() for s in user_input.split('\n') if s.strip()]

    recommendations, _ = get_playlist_recommendations(song_list, n_recommendations=num_rec)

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