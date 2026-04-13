# epl-forward-analyzer
An interactive web app built with Streamlit to analyze and compare soccer player performance.

## Features
- Compare players across customizable metrics
- Interactive visualizations
- Data analysis using pandas

## Live App
[(https://epl-forward-analyzer.streamlit.app/)]

## Tech Stack
Python, Pandas, Matplotlib, Streamlit

## What stats are important?:
- G+A-PK_90 (non-penalty contributions per 90)
- npxG+xAG_90 (expected non-penalty contributions per 90)
- PrgR (progressive receptions, should be weighted highest of progression stats)
    Shows that player is making runs and positioning well
- PrgC (progressive carries, second highest weighted of progression stats)
    Shows that once the ball is received the player can progress with it, weighted lower to account for the fact that pure strikers have less of a need to progress the ball if they are fed properly
- PrgP (progressive passes, lowest weighted of progression stats, but not too low)
    Mostly useful for wingers or false 9s, but weighted less to account for pure strikers staying up top in a position where they wouldn’t look to make a progressive pass after receiving the ball. Also less weight due to relative frequency of progressive passes compared to progressive carries in today’s style of play
- Penalty Kicks
    Weighted less than regular contributions, around half
- Penalty Kicks Attempted - Penalty Kicks / 90
    Weighted negatively, even more than pens to penalize forwards who waste opportunities from the spot
- Red Cards per 90
    Weighted negatively

## How do we analyze these stats? 
- Only forwards who have played at least 5 games worth of minutes (90s >= 5)
- (npxG+xAG_90) + 0.8*(G+A-PK_90 - npxG+xAG_90)
    Highly rewards only forwards who are clinical in front of goal and over perform their xG
- (PrgR_90)*(.15) + (PrgC_90)*(.1) + (PrgP_90)*(.075)
    Rewards forwards who make runs and position well, while also acknowledging wingers and false-9 type players who create chances through dribbles and passes
- (PK_90)*(0.4) - (PKatt-PK_90)(*.5) 
    Penalizes harshly for missed penalty kicks, but slightly boosts players who are clinical from the spot
- (CrdR_90)
    Justly penalizes forwards who put their team a player down, weighted negatively
