import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt

def plot_forward_scatter(df, x_stat, y_stat):
    if x_stat not in df.columns or y_stat not in df.columns:
        print("One or both stats not found.")
        return

    fig = px.scatter(
        df,
        x=x_stat,
        y=y_stat,
        hover_name="Player",
        hover_data=["rating", "90s", "scoring_threat", "progression", "penalties", "discipline"],
        title=f"Forwards: {y_stat} vs {x_stat}"
    )

    fig.show()

forwards = pd.read_csv("data/forward_rankings_v1.csv")

print("Available stats:")
print(forwards.columns.tolist())

x_stat = input("Enter x-axis stat: ")
y_stat = input("Enter y-axis stat: ")

plot_forward_scatter(forwards, x_stat, y_stat)