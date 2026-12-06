# Title: "What Makes an NBA Shot Go In?"
# Name: "Thomas Porell"

# Introduction

#Every NBA possession ends with a decision: who shoots, from where, and with how much space. In this project I use 128,069 tracked shots from the 2014-2015 NBA season to answer a few questions:

# 1. How much does shot distance change the chance of a shot going in?
# 2. Does having a defender close by actually matter?
# 3. Do teams shoot better at home than on the road?
# 4. Who were the most efficient high-volume shooters?

# The data comes from the "NBA Shots Log" dataset on Kaggle. Each row is one shot attempt.

import pandas as pd
shots = pd.read_csv('/Users/thomaswilliamporell/Desktop/Data_Wrangling/final_project/shot_logs.csv')

print(shots.shape)

shots.head()

shots.columns 

shots.shape

shots = shots[['GAME_ID', 'MATCHUP', 'LOCATION', 'W', 'FINAL_MARGIN', 'PERIOD', 'SHOT_CLOCK', 'DRIBBLES', 'TOUCH_TIME', 'SHOT_DIST', 'PTS_TYPE', 'SHOT_RESULT', 'CLOSEST_DEFENDER', 'CLOSE_DEF_DIST', 'FGM', 'PTS', 'player_name']]

shots.describe()

shots = shots[shots['TOUCH_TIME'] >= 0]

shots = shots.dropna(subset=['SHOT_CLOCK'])

shots.shape

shots['MATCHUP'].head()

shots['game_date'] = shots['MATCHUP'].str[0:12]

shots['game_date'] = pd.to_datetime(shots['game_date'], format='%b %d, %Y')

shots['month'] = shots['game_date'].dt.month
shots['day'] = shots['game_date'].dt.day_name()

shots['away_game'] = shots['MATCHUP'].str.contains('@')

shots.groupby('LOCATION')['away_game'].value_counts()

shots['player_name'] = shots['player_name'].str.title()

# How many shots were made vs. missed?

shots['SHOT_RESULT'].value_counts()

# 2 point field goals vs. 3 pointers:

shots.groupby('PTS_TYPE').agg({'FGM': 'mean', 'SHOT_DIST': 'mean', 'PTS': 'sum'}).reset_index()

# Question 1: Shot Distance Rounded to Nearest Foot

import matplotlib.pyplot as plt

shots['dist_ft'] = shots['SHOT_DIST'].round()

by_distance = shots.groupby('dist_ft').agg({'FGM': 'mean', 'GAME_ID': 'count'}).reset_index()

by_distance.columns = ['dist_ft', 'fg_pct', 'attempts']

by_distance = by_distance[by_distance['dist_ft'] <= 30]

by_distance

by_distance.plot(x='dist_ft', y='fg_pct', kind='line', title='Make Percentage by Shot Distance')

# Question 2: How Far Was The Closest Defender?

shots['def_ft'] = shots['CLOSE_DEF_DIST'].round()

by_defender = shots.groupby('def_ft').agg({'FGM': 'mean', 'GAME_ID': 'count'}).reset_index()

by_defender.columns = ['def_ft', 'fg_pct', 'attempts']

by_defender = by_defender[by_defender['def_ft'] <= 10]

by_defender

by_defender.plot(x='def_ft', y='fg_pct', kind='bar', title='Make Percentage by Defender Distance')

# Close defenders usually show up on short shots near the rim, which are easier shots anyway. Now gonna look at 3 pointers.

threes = shots[shots['PTS_TYPE'] == 3]

threes.groupby('def_ft').agg({'FGM': 'mean', 'GAME_ID': 'count'}).reset_index()

# I am also gonna look at and compare wide open 3s where defenders are 6+ feet out opposed to tight 3s where defenders are within 4 feet.

open_threes = threes.query('CLOSE_DEF_DIST >= 6')

tight_threes = threes.query('CLOSE_DEF_DIST < 4')

open_threes['FGM'].mean()

tight_threes['FGM'].mean()

# Question 3: Home vs. Away
# I am going to create a pivot table to see make percentage by location and shot type at the same time.

home_away = shots.pivot_table(
    index='LOCATION',
    columns='PTS_TYPE',
    values='FGM',
    aggfunc='mean'
)

home_away

# 3 point and 2 point shot percentages are higher for home teams than away teams.

# Does shooting well help you win?

game_shooting = shots.groupby(['GAME_ID', 'LOCATION']).agg({'FGM': 'mean'}).reset_index()

game_results = shots.groupby(['GAME_ID', 'LOCATION']).agg({'W': 'first', 'FINAL_MARGIN': 'first'}).reset_index()

games = pd.merge(
  left = game_shooting,
  right = game_results,
  on = ['GAME_ID', 'LOCATION'],
  how = 'left'
)

games.head()

games.groupby('W').agg({'FGM': 'mean', 'FINAL_MARGIN': 'mean'}).reset_index()

# For the most part, shooting well at home leads to a win.

# Question 4: The Best Shooters

# I look at player's attempts, make %, and total points, and keep players with at least 500 attempts.

players = shots.groupby('player_name').agg({'FGM': ['count', 'mean'], 'PTS': 'sum', 'SHOT_DIST': 'mean'}).reset_index()

players.columns = ['player_name', 'attempts', 'fg_pct', 'points', 'avg_distance']

players['points_per_shot'] = players['points'] / players['attempts']

players = players[players['attempts'] >= 500]

players.sort_values('points_per_shot', ascending=False).head(10)

# Points per shot is a better measure than make % because it gives credit for making 3s.

# I split each player's shooting into 2s and 3s with a pivot, then melt it to long format.

player_types = shots.pivot_table(
    index='player_name',
    columns='PTS_TYPE',
    values='FGM',
    aggfunc='mean'
).reset_index()

player_types.columns = ['player_name', 'two_pct', 'three_pct']

player_types = player_types[player_types['player_name'].isin(players['player_name'])]

# Some big men barely shoot 3s, so a few 3 point %s are blank (NaN) or based on 1-2 shots.

player_types.head()

player_types_long = player_types.melt(
    id_vars=['player_name'],
    var_name='shot_type',
    value_name='fg_pct')

player_types_long.head()

# I use a for loop to find the make % in each quarter. 

quarters = [1, 2, 3, 4]

quarter_results = pd.DataFrame({
  'quarter': quarters,
  'fg_pct': [None] * len(quarters),
  'attempts': [None] * len(quarters)
})

for quarter in quarters:
  quarter_shots = shots[shots['PERIOD'] == quarter]
  quarter_results.loc[quarter_results['quarter'] == quarter, 'fg_pct'] = quarter_shots['FGM'].mean()
  quarter_results.loc[quarter_results['quarter'] == quarter, 'attempts'] = quarter_shots.shape[0]

quarter_results

# I can also look at shooting by month and day of week.

shots.groupby('month').agg({'FGM': 'mean', 'GAME_ID': 'count'}).reset_index()

shots.groupby('day').agg({'FGM': 'mean', 'GAME_ID': 'count'}).reset_index()

# Conclusion

# Distance matters the most. Shots within 3 feet go in about 64-65% of the time. Shots within 7 feet drops the percentage to about 42%, and from 10-19 feet the percentage stays flat around 40-43%. Make percentage drops below 40% for 3 point shots coming in at around 37% from 24 feet, and 31% from 28 feet. Overall, 2 point shots went in 49% of the time when 3 point shots went in 36.1% of the time.

# Defenders matter. The raw data hides this, but across all shots, make percentage barely moves with defender distance. That's because tight defense mostly happens around the rim, where shots are easiest. Open 3s (defender is 6+ feet away) went in 39.2% of the time, compared to 31.4% for tight threes (defender within 4 feet of shot).

# Home court is a small advantage. Home teams shot 49.4% on 2s and 36.7% on 3s, compared with 48.6% and 35.4% on the road.

# Shooting wins games. Winning teams shot 48.1% in their games, while losing teams shot 43.3%.

# Points per shot tells the real story. Among players with at least 500 shot attempts, Steph Curry led at 1.18 points per shot, followed by Wesley Matthews (1.14) and JJ Redick (1.13). These are all 3 point shooters. Big men like Al Horford and Anthony Davis made a higher share of their shots (~55%) but still ranked lower, because their makes count for 2 points instead of 3. 

# Shooting dips late in games. Make percentage fell from 46.5% in the 1st quarter to 44.3% in the 4th quarter, probably because players get tired and defenses tighten up. 