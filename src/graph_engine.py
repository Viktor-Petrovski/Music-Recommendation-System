import plotly.graph_objects as go

def create_radar_chart(rec_features, song_name):
    categories = ['Danceability', 'Energy', 'Speechiness', 'Acousticness', 'Instrumentalness', 'Liveness', 'Valence']

    green = '#1DB954'
    white = '#FFFFFF'
    black = '#191414'

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=rec_features,
        theta=categories,
        fill='toself',
        name=f'Recommendation: {song_name}',
        line=dict(color=green, width=2),
        fillcolor='rgba(29, 185, 84, 0.5)'
    ))

    fig.update_layout(
        polar=dict(
            bgcolor=black,
            radialaxis=dict(visible=True, range=[0, 1], showticklabels=False, gridcolor='gray'),
            angularaxis=dict(gridcolor='gray')
        ),
        paper_bgcolor=black,
        plot_bgcolor=black,
        font=dict(color=white),
        showlegend=True,
        margin=dict(l=80, r=80, t=20, b=20)
    )

    return fig