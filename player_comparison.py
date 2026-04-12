import pandas as pd

#comparison methods for each position
def compare_forwards(player1, player2):
    p1 = forwards[forwards["Player"] == player1]
    p2 = forwards[forwards["Player"] == player2]
    if p1.empty or p2.empty:
        print("One or both players not found.")
        return
    p1 = p1.iloc[0]
    p2 = p2.iloc[0]
    stats = ["rating", "90s", "scoring_threat", "progression", "penalties", "discipline"]

    comparison = pd.DataFrame({
        "Stat": stats,
        player1: [round(p1[stat], 2) for stat in stats],
        player2: [round(p2[stat], 2) for stat in stats]
    })
    comparison["Difference"] = comparison[player2] - comparison[player1]
    print(comparison)
    if p1["rating"].round(2) > p2["rating"].round(2):
        print(f"\n{player1} is rated higher.")
    elif p2["rating"].round(2) > p1["rating"].round(2):
        print(f"\n{player2} is rated higher.")
    else:
        print("\nBoth players have the same rating.")

def compare_midfielders(player1, player2):
    pass
def compare_defenders(player1, player2):
    pass
def compare_goalkeepers(player1, player2):
    print('Not enough data to compare goalkeepers.')
def compare_players(player1, player2):
    p1 = df[df["Player"] == player1]
    p2 = df[df["Player"] == player2]
    if p1.empty or p2.empty:
        print("One or both players not found.")
        return
    comparison = pd.DataFrame({
        "Stat": p1.columns,
        player1: p1.iloc[0].values,
        player2: p2.iloc[0].values
    })
    print(comparison)

#create DataFrame from CSV file
df = pd.read_csv("data/premier-player-23-24.csv")
forward_rankings = pd.read_csv("data/forward_rankings_v1.csv")
#add midfielders and defenders ranking csv
#midfielder_rankings = pd.read_csv("data/midfielder_rankings_v1.csv")
#defender_rankings = pd.read_csv("data/defender_rankings_v1.csv")

#filter for positions
forwards = forward_rankings
midfielders = df[df["Pos"].str.contains("MF", na=False)]
defenders = df[df["Pos"].str.contains("DF", na=False)]
goalkeepers = df[df["Pos"].str.contains("GK", na=False)]

#take input
player1 = input("Enter the name of the first player: ")
player2 = input("Enter the name of the second player: ")

#compare two players
if player1 in forwards["Player"].values and player2 in forwards["Player"].values:
    compare_forwards(player1, player2)
elif player1 in midfielders["Player"].values and player2 in midfielders["Player"].values:
    compare_midfielders(player1, player2)
elif player1 in defenders["Player"].values and player2 in defenders["Player"].values:
    compare_defenders(player1, player2)
elif player1 in goalkeepers["Player"].values and player2 in goalkeepers["Player"].values:
    compare_goalkeepers(player1, player2)
else:
    compare_players(player1, player2)

