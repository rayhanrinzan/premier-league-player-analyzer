import streamlit as st
import pandas as pd
import plotly.express as px

st.title("'23 -'24 Premier League Forward Performance Analyzer")

try:
    forwards = pd.read_csv("data/forward_rankings_v1.csv")
except Exception as e:
    st.error(f"Error loading CSV: {e}")
    st.stop()

allowed_stats = [
    "rating",
    "90s",
    "scoring_threat",
    "progression",
    "penalties",
    "discipline"
]

x_stat = st.selectbox("Choose x-axis stat", allowed_stats, index=allowed_stats.index("progression"))
y_stat = st.selectbox("Choose y-axis stat", allowed_stats, index=allowed_stats.index("scoring_threat"))

fig = px.scatter(
    forwards,
    x=x_stat,
    y=y_stat,
    hover_name="Player",
    hover_data=["rating", "90s", "scoring_threat", "progression", "penalties", "discipline"],
    title=f"Forwards: {y_stat} vs {x_stat}"
)

st.plotly_chart(fig, use_container_width=True)
num_players = st.slider("Number of players to show", 5, 132, 15)

top_players = forwards.sort_values(by="rating",ascending=False).head(num_players)

st.subheader("Overall Forward Rankings")
st.dataframe(top_players[["Player", "Pos", "90s", "scoring_threat", "progression", "penalties", "discipline", "rating"]])
