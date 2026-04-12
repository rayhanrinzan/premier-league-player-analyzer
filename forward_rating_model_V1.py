import pandas as pd
df = pd.read_csv('data/premier-player-23-24.csv')
#print(df.head())
#print(df.columns)
#print(df.shape)
#print(df.info())

forwards = df[df["Pos"].str.contains("FW", na=False)] #filtering only forwards for this analysis
#filter to avoid small sample sizes and outliers as well as division by zero errors in later calculations
eligible_forwards = forwards[forwards['90s'] >= 5].copy()

#derived attacking stats for intermediate calculations
eligible_forwards['PrgR_90'] = eligible_forwards['PrgR'] / eligible_forwards['90s']
eligible_forwards['PrgC_90'] = eligible_forwards['PrgC'] / eligible_forwards['90s']
eligible_forwards['PrgP_90'] = eligible_forwards['PrgP'] / eligible_forwards['90s']

#derived discipline stats for intermediate calculations
eligible_forwards['CrdR_90'] = eligible_forwards['CrdR'] / eligible_forwards['90s']

#derived penalty stats for intermediate calculations
eligible_forwards['PK_90'] = eligible_forwards['PK'] / eligible_forwards['90s']
eligible_forwards["PK_missed"] = eligible_forwards["PKatt"] - eligible_forwards["PK"]
eligible_forwards["PK_missed_90"] = eligible_forwards["PK_missed"] / eligible_forwards["90s"]

#intermediate calculations for final metrics
eligible_forwards['scoring_threat'] = 0.02 * (eligible_forwards["G-PK"]) + 0.01 * (eligible_forwards["Ast"]) + 0.03 * (eligible_forwards["Gls_90"]) + 0.02 * (eligible_forwards["Ast_90"]) + 0.8 * eligible_forwards['npxG+xAG_90'] + 0.5 * (eligible_forwards['G+A-PK_90'] - eligible_forwards['npxG+xAG_90'])
eligible_forwards['progression'] = (0.1) * eligible_forwards['PrgR_90'] + (0.12) * eligible_forwards['PrgC_90'] + (0.15) * eligible_forwards['PrgP_90']
eligible_forwards["penalties"] = 0.4 * eligible_forwards["PK_90"] - 0.5 * eligible_forwards["PK_missed_90"]
eligible_forwards['discipline'] = 0.8 * eligible_forwards['CrdR_90']

#final metric calculation, scaled to be similar to FIFA ratings for interpretability
eligible_forwards['rating'] =  70 * (eligible_forwards['scoring_threat'] + (0.07) * eligible_forwards['progression'] + eligible_forwards['penalties'] - eligible_forwards['discipline'])

#sort by rating and print top 10 forwards
#sorted_forwards = eligible_forwards.sort_values(by='G+A', ascending=False)
#sorted_forwards = eligible_forwards.sort_values(by='PrgR_90', ascending=False)
#sorted_forwards = eligible_forwards.sort_values(by='PrgC_90', ascending=False)
#sorted_forwards = eligible_forwards.sort_values(by='PrgP_90', ascending=False)
#sorted_forwards = eligible_forwards.sort_values(by='progression', ascending=False)
#sorted_forwards = eligible_forwards.sort_values(by='scoring_threat', ascending=False)
sorted_forwards = eligible_forwards.sort_values(by='rating', ascending=False)
print(sorted_forwards[[
    "Player",
    "90s",
    "scoring_threat",
    "progression",
    "penalties",
    "discipline",
    "rating"
]].head(60))

#export to csv
sorted_forwards.to_csv("data/forward_rankings_v1.csv", index=False)
