```python
import matplotlib.pyplot as plt
```


```python
shots['dist_ft'] = shots['SHOT_DIST'].round()
```


    ---------------------------------------------------------------------------

    NameError                                 Traceback (most recent call last)

    Cell In[2], line 1
    ----> 1 shots['dist_ft'] = shots['SHOT_DIST'].round()


    NameError: name 'shots' is not defined



```python
import pandas as pd
shots = pd.read_csv('/Users/thomaswilliamporell/Desktop/Data_Wrangling/final_project/shot_logs.csv')
```


```python
print(shots.shape)
```

    (128069, 21)



```python
shots.head()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>GAME_ID</th>
      <th>MATCHUP</th>
      <th>LOCATION</th>
      <th>W</th>
      <th>FINAL_MARGIN</th>
      <th>SHOT_NUMBER</th>
      <th>PERIOD</th>
      <th>GAME_CLOCK</th>
      <th>SHOT_CLOCK</th>
      <th>DRIBBLES</th>
      <th>...</th>
      <th>SHOT_DIST</th>
      <th>PTS_TYPE</th>
      <th>SHOT_RESULT</th>
      <th>CLOSEST_DEFENDER</th>
      <th>CLOSEST_DEFENDER_PLAYER_ID</th>
      <th>CLOSE_DEF_DIST</th>
      <th>FGM</th>
      <th>PTS</th>
      <th>player_name</th>
      <th>player_id</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>21400899</td>
      <td>MAR 04, 2015 - CHA @ BKN</td>
      <td>A</td>
      <td>W</td>
      <td>24</td>
      <td>1</td>
      <td>1</td>
      <td>1:09</td>
      <td>10.8</td>
      <td>2</td>
      <td>...</td>
      <td>7.7</td>
      <td>2</td>
      <td>made</td>
      <td>Anderson, Alan</td>
      <td>101187</td>
      <td>1.3</td>
      <td>1</td>
      <td>2</td>
      <td>brian roberts</td>
      <td>203148</td>
    </tr>
    <tr>
      <th>1</th>
      <td>21400899</td>
      <td>MAR 04, 2015 - CHA @ BKN</td>
      <td>A</td>
      <td>W</td>
      <td>24</td>
      <td>2</td>
      <td>1</td>
      <td>0:14</td>
      <td>3.4</td>
      <td>0</td>
      <td>...</td>
      <td>28.2</td>
      <td>3</td>
      <td>missed</td>
      <td>Bogdanovic, Bojan</td>
      <td>202711</td>
      <td>6.1</td>
      <td>0</td>
      <td>0</td>
      <td>brian roberts</td>
      <td>203148</td>
    </tr>
    <tr>
      <th>2</th>
      <td>21400899</td>
      <td>MAR 04, 2015 - CHA @ BKN</td>
      <td>A</td>
      <td>W</td>
      <td>24</td>
      <td>3</td>
      <td>1</td>
      <td>0:00</td>
      <td>NaN</td>
      <td>3</td>
      <td>...</td>
      <td>10.1</td>
      <td>2</td>
      <td>missed</td>
      <td>Bogdanovic, Bojan</td>
      <td>202711</td>
      <td>0.9</td>
      <td>0</td>
      <td>0</td>
      <td>brian roberts</td>
      <td>203148</td>
    </tr>
    <tr>
      <th>3</th>
      <td>21400899</td>
      <td>MAR 04, 2015 - CHA @ BKN</td>
      <td>A</td>
      <td>W</td>
      <td>24</td>
      <td>4</td>
      <td>2</td>
      <td>11:47</td>
      <td>10.3</td>
      <td>2</td>
      <td>...</td>
      <td>17.2</td>
      <td>2</td>
      <td>missed</td>
      <td>Brown, Markel</td>
      <td>203900</td>
      <td>3.4</td>
      <td>0</td>
      <td>0</td>
      <td>brian roberts</td>
      <td>203148</td>
    </tr>
    <tr>
      <th>4</th>
      <td>21400899</td>
      <td>MAR 04, 2015 - CHA @ BKN</td>
      <td>A</td>
      <td>W</td>
      <td>24</td>
      <td>5</td>
      <td>2</td>
      <td>10:34</td>
      <td>10.9</td>
      <td>2</td>
      <td>...</td>
      <td>3.7</td>
      <td>2</td>
      <td>missed</td>
      <td>Young, Thaddeus</td>
      <td>201152</td>
      <td>1.1</td>
      <td>0</td>
      <td>0</td>
      <td>brian roberts</td>
      <td>203148</td>
    </tr>
  </tbody>
</table>
<p>5 rows × 21 columns</p>
</div>




```python
shots.columns
```




    Index(['GAME_ID', 'MATCHUP', 'LOCATION', 'W', 'FINAL_MARGIN', 'SHOT_NUMBER',
           'PERIOD', 'GAME_CLOCK', 'SHOT_CLOCK', 'DRIBBLES', 'TOUCH_TIME',
           'SHOT_DIST', 'PTS_TYPE', 'SHOT_RESULT', 'CLOSEST_DEFENDER',
           'CLOSEST_DEFENDER_PLAYER_ID', 'CLOSE_DEF_DIST', 'FGM', 'PTS',
           'player_name', 'player_id'],
          dtype='str')




```python
shots.shape
```




    (128069, 21)




```python
shots = shots[['GAME_ID', 'MATCHUP', 'LOCATION', 'W', 'FINAL_MARGIN', 'PERIOD', 'SHOT_CLOCK', 'DRIBBLES', 'TOUCH_TIME', 'SHOT_DIST', 'PTS_TYPE', 'SHOT_RESULT', 'CLOSEST_DEFENDER', 'CLOSE_DEF_DIST', 'FGM', 'PTS', 'player_name']]
```


```python
shots.describe()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>GAME_ID</th>
      <th>FINAL_MARGIN</th>
      <th>PERIOD</th>
      <th>SHOT_CLOCK</th>
      <th>DRIBBLES</th>
      <th>TOUCH_TIME</th>
      <th>SHOT_DIST</th>
      <th>PTS_TYPE</th>
      <th>CLOSE_DEF_DIST</th>
      <th>FGM</th>
      <th>PTS</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>count</th>
      <td>1.280690e+05</td>
      <td>128069.000000</td>
      <td>128069.000000</td>
      <td>122502.000000</td>
      <td>128069.000000</td>
      <td>128069.000000</td>
      <td>128069.000000</td>
      <td>128069.000000</td>
      <td>128069.000000</td>
      <td>128069.000000</td>
      <td>128069.000000</td>
    </tr>
    <tr>
      <th>mean</th>
      <td>2.140045e+07</td>
      <td>0.208723</td>
      <td>2.469427</td>
      <td>12.453344</td>
      <td>2.023355</td>
      <td>2.765901</td>
      <td>13.571504</td>
      <td>2.264670</td>
      <td>4.123015</td>
      <td>0.452139</td>
      <td>0.997314</td>
    </tr>
    <tr>
      <th>std</th>
      <td>2.578773e+02</td>
      <td>13.233267</td>
      <td>1.139919</td>
      <td>5.763265</td>
      <td>3.477760</td>
      <td>3.043682</td>
      <td>8.888964</td>
      <td>0.441159</td>
      <td>2.756446</td>
      <td>0.497706</td>
      <td>1.130978</td>
    </tr>
    <tr>
      <th>min</th>
      <td>2.140000e+07</td>
      <td>-53.000000</td>
      <td>1.000000</td>
      <td>0.000000</td>
      <td>0.000000</td>
      <td>-163.600000</td>
      <td>0.000000</td>
      <td>2.000000</td>
      <td>0.000000</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <th>25%</th>
      <td>2.140023e+07</td>
      <td>-8.000000</td>
      <td>1.000000</td>
      <td>8.200000</td>
      <td>0.000000</td>
      <td>0.900000</td>
      <td>4.700000</td>
      <td>2.000000</td>
      <td>2.300000</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <th>50%</th>
      <td>2.140045e+07</td>
      <td>1.000000</td>
      <td>2.000000</td>
      <td>12.300000</td>
      <td>1.000000</td>
      <td>1.600000</td>
      <td>13.700000</td>
      <td>2.000000</td>
      <td>3.700000</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <th>75%</th>
      <td>2.140067e+07</td>
      <td>9.000000</td>
      <td>3.000000</td>
      <td>16.675000</td>
      <td>2.000000</td>
      <td>3.700000</td>
      <td>22.500000</td>
      <td>3.000000</td>
      <td>5.300000</td>
      <td>1.000000</td>
      <td>2.000000</td>
    </tr>
    <tr>
      <th>max</th>
      <td>2.140091e+07</td>
      <td>53.000000</td>
      <td>7.000000</td>
      <td>24.000000</td>
      <td>32.000000</td>
      <td>24.900000</td>
      <td>47.200000</td>
      <td>3.000000</td>
      <td>53.200000</td>
      <td>1.000000</td>
      <td>3.000000</td>
    </tr>
  </tbody>
</table>
</div>




```python
shots = shots[shots['TOUCH_TIME'] >= 0]
```


```python
shots = shots.dropna(subset=['SHOT_CLOCK'])
```


```python
shots.shape
```




    (122203, 17)




```python
shots['MATCHUP'].head()
```




    0    MAR 04, 2015 - CHA @ BKN
    1    MAR 04, 2015 - CHA @ BKN
    3    MAR 04, 2015 - CHA @ BKN
    4    MAR 04, 2015 - CHA @ BKN
    5    MAR 04, 2015 - CHA @ BKN
    Name: MATCHUP, dtype: str




```python
shots['game_date'] = shots['MATCHUP'].str[0:12]
```


```python
shots['game_date'] = pd.to_datetime(shots['game_date'], format='%b %d, %Y')
```


```python
shots['month'] = shots['game_date'].dt.month
```


```python
shots['day'] = shots['game_date'].dt.day_name()
```


```python
shots['away_game'] = shots['MATCHUP'].str.contains('@')
```


```python
shots.groupby('LOCATION')['away_game'].value_counts()
```




    LOCATION  away_game
    A         True         61159
    H         False        61044
    Name: count, dtype: int64




```python
shots['player_name'] = shots['player_name'].str.title()
```


```python
shots['SHOT_RESULT'].value_counts()
```




    SHOT_RESULT
    missed    66418
    made      55785
    Name: count, dtype: int64




```python
shots.groupby('PTS_TYPE').agg({'FGM': 'mean', 'SHOT_DIST': 'mean', 'PTS': 'sum'}).reset_index()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>PTS_TYPE</th>
      <th>FGM</th>
      <th>SHOT_DIST</th>
      <th>PTS</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>2</td>
      <td>0.489950</td>
      <td>9.629501</td>
      <td>88774</td>
    </tr>
    <tr>
      <th>1</th>
      <td>3</td>
      <td>0.360605</td>
      <td>24.397004</td>
      <td>34194</td>
    </tr>
  </tbody>
</table>
</div>




```python
import matplotlib.pyplot as plt
```


```python
shots['dist_ft'] = shots['SHOT_DIST'].round()
```


```python
by_distance = shots.groupby('dist_ft').agg({'FGM': 'mean', 'GAME_ID': 'count'}).reset_index()
```


```python
by_distance.columns = ['dist_ft', 'fg_pct', 'attempts']
```


```python
by_distance = by_distance[by_distance['dist_ft'] <= 30]
```


```python
by_distance
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>dist_ft</th>
      <th>fg_pct</th>
      <th>attempts</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>0.0</td>
      <td>0.649810</td>
      <td>791</td>
    </tr>
    <tr>
      <th>1</th>
      <td>1.0</td>
      <td>0.647332</td>
      <td>4086</td>
    </tr>
    <tr>
      <th>2</th>
      <td>2.0</td>
      <td>0.643105</td>
      <td>8078</td>
    </tr>
    <tr>
      <th>3</th>
      <td>3.0</td>
      <td>0.641423</td>
      <td>7672</td>
    </tr>
    <tr>
      <th>4</th>
      <td>4.0</td>
      <td>0.593651</td>
      <td>8852</td>
    </tr>
    <tr>
      <th>5</th>
      <td>5.0</td>
      <td>0.509842</td>
      <td>6147</td>
    </tr>
    <tr>
      <th>6</th>
      <td>6.0</td>
      <td>0.474983</td>
      <td>5996</td>
    </tr>
    <tr>
      <th>7</th>
      <td>7.0</td>
      <td>0.424145</td>
      <td>4034</td>
    </tr>
    <tr>
      <th>8</th>
      <td>8.0</td>
      <td>0.399516</td>
      <td>4130</td>
    </tr>
    <tr>
      <th>9</th>
      <td>9.0</td>
      <td>0.398672</td>
      <td>2862</td>
    </tr>
    <tr>
      <th>10</th>
      <td>10.0</td>
      <td>0.393321</td>
      <td>2695</td>
    </tr>
    <tr>
      <th>11</th>
      <td>11.0</td>
      <td>0.403117</td>
      <td>1925</td>
    </tr>
    <tr>
      <th>12</th>
      <td>12.0</td>
      <td>0.415246</td>
      <td>2112</td>
    </tr>
    <tr>
      <th>13</th>
      <td>13.0</td>
      <td>0.423188</td>
      <td>1725</td>
    </tr>
    <tr>
      <th>14</th>
      <td>14.0</td>
      <td>0.419167</td>
      <td>2233</td>
    </tr>
    <tr>
      <th>15</th>
      <td>15.0</td>
      <td>0.424930</td>
      <td>2158</td>
    </tr>
    <tr>
      <th>16</th>
      <td>16.0</td>
      <td>0.407697</td>
      <td>3066</td>
    </tr>
    <tr>
      <th>17</th>
      <td>17.0</td>
      <td>0.424671</td>
      <td>3040</td>
    </tr>
    <tr>
      <th>18</th>
      <td>18.0</td>
      <td>0.428538</td>
      <td>4303</td>
    </tr>
    <tr>
      <th>19</th>
      <td>19.0</td>
      <td>0.405687</td>
      <td>3833</td>
    </tr>
    <tr>
      <th>20</th>
      <td>20.0</td>
      <td>0.385360</td>
      <td>4754</td>
    </tr>
    <tr>
      <th>21</th>
      <td>21.0</td>
      <td>0.397899</td>
      <td>3046</td>
    </tr>
    <tr>
      <th>22</th>
      <td>22.0</td>
      <td>0.389754</td>
      <td>4880</td>
    </tr>
    <tr>
      <th>23</th>
      <td>23.0</td>
      <td>0.383546</td>
      <td>5251</td>
    </tr>
    <tr>
      <th>24</th>
      <td>24.0</td>
      <td>0.370576</td>
      <td>10087</td>
    </tr>
    <tr>
      <th>25</th>
      <td>25.0</td>
      <td>0.342701</td>
      <td>8789</td>
    </tr>
    <tr>
      <th>26</th>
      <td>26.0</td>
      <td>0.336459</td>
      <td>3733</td>
    </tr>
    <tr>
      <th>27</th>
      <td>27.0</td>
      <td>0.327220</td>
      <td>1036</td>
    </tr>
    <tr>
      <th>28</th>
      <td>28.0</td>
      <td>0.305284</td>
      <td>511</td>
    </tr>
    <tr>
      <th>29</th>
      <td>29.0</td>
      <td>0.259259</td>
      <td>162</td>
    </tr>
    <tr>
      <th>30</th>
      <td>30.0</td>
      <td>0.136364</td>
      <td>88</td>
    </tr>
  </tbody>
</table>
</div>




```python
by_distance.plot(x='dist_ft', y='fg_pct', kind='line', title='Make Percentage by Shot Distance')
```




    <Axes: title={'center': 'Make Percentage by Shot Distance'}, xlabel='dist_ft'>




    
![png](README_files/README_28_1.png)
    



```python
shots['def_ft'] = shots['CLOSE_DEF_DIST'].round()
```


```python
by_defender = shots.groupby('def_ft').agg({'FGM': 'mean', 'GAME_ID': 'count'}).reset_index()
```


```python
by_defender.columns = ['def_ft', 'fg_pct', 'attempts']
```


```python
by_defender = by_defender[by_defender['def_ft'] <= 10]
```


```python
by_defender
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>def_ft</th>
      <th>fg_pct</th>
      <th>attempts</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>0.0</td>
      <td>0.455689</td>
      <td>3735</td>
    </tr>
    <tr>
      <th>1</th>
      <td>1.0</td>
      <td>0.458733</td>
      <td>8748</td>
    </tr>
    <tr>
      <th>2</th>
      <td>2.0</td>
      <td>0.462118</td>
      <td>24273</td>
    </tr>
    <tr>
      <th>3</th>
      <td>3.0</td>
      <td>0.478221</td>
      <td>19675</td>
    </tr>
    <tr>
      <th>4</th>
      <td>4.0</td>
      <td>0.457916</td>
      <td>22443</td>
    </tr>
    <tr>
      <th>5</th>
      <td>5.0</td>
      <td>0.433403</td>
      <td>15316</td>
    </tr>
    <tr>
      <th>6</th>
      <td>6.0</td>
      <td>0.431411</td>
      <td>11824</td>
    </tr>
    <tr>
      <th>7</th>
      <td>7.0</td>
      <td>0.450482</td>
      <td>5503</td>
    </tr>
    <tr>
      <th>8</th>
      <td>8.0</td>
      <td>0.439563</td>
      <td>3847</td>
    </tr>
    <tr>
      <th>9</th>
      <td>9.0</td>
      <td>0.455228</td>
      <td>1865</td>
    </tr>
    <tr>
      <th>10</th>
      <td>10.0</td>
      <td>0.469153</td>
      <td>1475</td>
    </tr>
  </tbody>
</table>
</div>




```python
by_defender.plot(x='def_ft', y='fg_pct', kind='bar', title='Make Percentage by Defender Distance')
```




    <Axes: title={'center': 'Make Percentage by Defender Distance'}, xlabel='def_ft'>




    
![png](README_files/README_34_1.png)
    



```python
threes = shots[shots['PTS_TYPE'] == 3]
```


```python
threes.groupby('def_ft').agg({'FGM': 'mean', 'GAME_ID': 'count'}).reset_index()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>def_ft</th>
      <th>FGM</th>
      <th>GAME_ID</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>0.0</td>
      <td>0.189655</td>
      <td>58</td>
    </tr>
    <tr>
      <th>1</th>
      <td>1.0</td>
      <td>0.260870</td>
      <td>161</td>
    </tr>
    <tr>
      <th>2</th>
      <td>2.0</td>
      <td>0.284615</td>
      <td>910</td>
    </tr>
    <tr>
      <th>3</th>
      <td>3.0</td>
      <td>0.307336</td>
      <td>2372</td>
    </tr>
    <tr>
      <th>4</th>
      <td>4.0</td>
      <td>0.336754</td>
      <td>6236</td>
    </tr>
    <tr>
      <th>5</th>
      <td>5.0</td>
      <td>0.354787</td>
      <td>6215</td>
    </tr>
    <tr>
      <th>6</th>
      <td>6.0</td>
      <td>0.365037</td>
      <td>6035</td>
    </tr>
    <tr>
      <th>7</th>
      <td>7.0</td>
      <td>0.391431</td>
      <td>3081</td>
    </tr>
    <tr>
      <th>8</th>
      <td>8.0</td>
      <td>0.392148</td>
      <td>2216</td>
    </tr>
    <tr>
      <th>9</th>
      <td>9.0</td>
      <td>0.388738</td>
      <td>1101</td>
    </tr>
    <tr>
      <th>10</th>
      <td>10.0</td>
      <td>0.411628</td>
      <td>860</td>
    </tr>
    <tr>
      <th>11</th>
      <td>11.0</td>
      <td>0.384470</td>
      <td>528</td>
    </tr>
    <tr>
      <th>12</th>
      <td>12.0</td>
      <td>0.415350</td>
      <td>443</td>
    </tr>
    <tr>
      <th>13</th>
      <td>13.0</td>
      <td>0.404762</td>
      <td>294</td>
    </tr>
    <tr>
      <th>14</th>
      <td>14.0</td>
      <td>0.429003</td>
      <td>331</td>
    </tr>
    <tr>
      <th>15</th>
      <td>15.0</td>
      <td>0.460784</td>
      <td>204</td>
    </tr>
    <tr>
      <th>16</th>
      <td>16.0</td>
      <td>0.378947</td>
      <td>190</td>
    </tr>
    <tr>
      <th>17</th>
      <td>17.0</td>
      <td>0.488722</td>
      <td>133</td>
    </tr>
    <tr>
      <th>18</th>
      <td>18.0</td>
      <td>0.473118</td>
      <td>93</td>
    </tr>
    <tr>
      <th>19</th>
      <td>19.0</td>
      <td>0.580000</td>
      <td>50</td>
    </tr>
    <tr>
      <th>20</th>
      <td>20.0</td>
      <td>0.433962</td>
      <td>53</td>
    </tr>
    <tr>
      <th>21</th>
      <td>21.0</td>
      <td>0.529412</td>
      <td>17</td>
    </tr>
    <tr>
      <th>22</th>
      <td>22.0</td>
      <td>0.181818</td>
      <td>11</td>
    </tr>
    <tr>
      <th>23</th>
      <td>23.0</td>
      <td>0.285714</td>
      <td>7</td>
    </tr>
    <tr>
      <th>24</th>
      <td>24.0</td>
      <td>0.500000</td>
      <td>6</td>
    </tr>
    <tr>
      <th>25</th>
      <td>25.0</td>
      <td>0.500000</td>
      <td>2</td>
    </tr>
    <tr>
      <th>26</th>
      <td>28.0</td>
      <td>0.000000</td>
      <td>1</td>
    </tr>
  </tbody>
</table>
</div>




```python
open_threes = threes.query('CLOSE_DEF_DIST >= 6')
```


```python
tight_threes = threes.query('CLOSE_DEF_DIST < 4')
```


```python
open_threes['FGM'].mean()
```




    np.float64(0.39209173586397783)




```python
tight_threes['FGM'].mean()
```




    np.float64(0.31372209724865896)




```python
)
```


      Cell In[42], line 1
        )
        ^
    SyntaxError: unmatched ')'




```python
ome_away = shots.pivot_table(
    index='LOCATION',
    columns='PTS_TYPE',
    values='FGM',
    aggfunc='mean'
)
```


```python
home_away = shots.pivot_table(
    index='LOCATION',
    columns='PTS_TYPE',
    values='FGM',
    aggfunc='mean'
)
```


```python
home_away
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th>PTS_TYPE</th>
      <th>2</th>
      <th>3</th>
    </tr>
    <tr>
      <th>LOCATION</th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>A</th>
      <td>0.485837</td>
      <td>0.354012</td>
    </tr>
    <tr>
      <th>H</th>
      <td>0.494100</td>
      <td>0.367072</td>
    </tr>
  </tbody>
</table>
</div>




```python
game_shooting = shots.groupby(['GAME_ID', 'LOCATION']).agg({'FGM': 'mean'}).reset_index()
```


```python
game_results = shots.groupby(['GAME_ID', 'LOCATION']).agg({'W': 'first', 'FINAL_MARGIN': 'first'}).reset_index()
```


```python
)
```


      Cell In[48], line 1
        )
        ^
    SyntaxError: unmatched ')'




```python
games = pd.merge(
  left = game_shooting,
  right = game_results,
  on = ['GAME_ID', 'LOCATION'],
  how = 'left'
)
```


```python
games.head()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>GAME_ID</th>
      <th>LOCATION</th>
      <th>FGM</th>
      <th>W</th>
      <th>FINAL_MARGIN</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>21400001</td>
      <td>A</td>
      <td>0.391892</td>
      <td>L</td>
      <td>-17</td>
    </tr>
    <tr>
      <th>1</th>
      <td>21400001</td>
      <td>H</td>
      <td>0.409639</td>
      <td>W</td>
      <td>17</td>
    </tr>
    <tr>
      <th>2</th>
      <td>21400002</td>
      <td>A</td>
      <td>0.461538</td>
      <td>L</td>
      <td>-1</td>
    </tr>
    <tr>
      <th>3</th>
      <td>21400002</td>
      <td>H</td>
      <td>0.521739</td>
      <td>W</td>
      <td>1</td>
    </tr>
    <tr>
      <th>4</th>
      <td>21400003</td>
      <td>A</td>
      <td>0.468085</td>
      <td>W</td>
      <td>18</td>
    </tr>
  </tbody>
</table>
</div>




```python
games.groupby('W').agg({'FGM': 'mean', 'FINAL_MARGIN': 'mean'}).reset_index()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>W</th>
      <th>FGM</th>
      <th>FINAL_MARGIN</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>L</td>
      <td>0.432543</td>
      <td>-10.987723</td>
    </tr>
    <tr>
      <th>1</th>
      <td>W</td>
      <td>0.481373</td>
      <td>10.987723</td>
    </tr>
  </tbody>
</table>
</div>




```python
players = shots.groupby('player_name').agg({'FGM': ['count', 'mean'], 'PTS': 'sum', 'SHOT_DIST': 'mean'}).reset_index()
```


```python
players.columns = ['player_name', 'attempts', 'fg_pct', 'points', 'avg_distance']
```


```python
players['points_per_shot'] = players['points'] / players['attempts']
```


```python
players = players[players['attempts'] >= 500]
```


```python
players.sort_values('points_per_shot', ascending=False).head(10)
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>player_name</th>
      <th>attempts</th>
      <th>fg_pct</th>
      <th>points</th>
      <th>avg_distance</th>
      <th>points_per_shot</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>247</th>
      <td>Stephen Curry</td>
      <td>941</td>
      <td>0.493092</td>
      <td>1113</td>
      <td>17.272370</td>
      <td>1.182784</td>
    </tr>
    <tr>
      <th>276</th>
      <td>Wesley Matthews</td>
      <td>714</td>
      <td>0.455182</td>
      <td>817</td>
      <td>18.402381</td>
      <td>1.144258</td>
    </tr>
    <tr>
      <th>127</th>
      <td>Jj Redick</td>
      <td>636</td>
      <td>0.459119</td>
      <td>721</td>
      <td>19.489780</td>
      <td>1.133648</td>
    </tr>
    <tr>
      <th>3</th>
      <td>Al Horford</td>
      <td>676</td>
      <td>0.548817</td>
      <td>751</td>
      <td>11.923964</td>
      <td>1.110947</td>
    </tr>
    <tr>
      <th>157</th>
      <td>Klay Thompson</td>
      <td>952</td>
      <td>0.464286</td>
      <td>1057</td>
      <td>16.710714</td>
      <td>1.110294</td>
    </tr>
    <tr>
      <th>94</th>
      <td>Goran Dragic</td>
      <td>732</td>
      <td>0.505464</td>
      <td>811</td>
      <td>11.775820</td>
      <td>1.107923</td>
    </tr>
    <tr>
      <th>19</th>
      <td>Anthony Davis</td>
      <td>805</td>
      <td>0.547826</td>
      <td>882</td>
      <td>10.420994</td>
      <td>1.095652</td>
    </tr>
    <tr>
      <th>60</th>
      <td>Danny Green</td>
      <td>522</td>
      <td>0.427203</td>
      <td>571</td>
      <td>18.631801</td>
      <td>1.093870</td>
    </tr>
    <tr>
      <th>71</th>
      <td>Derrick Favors</td>
      <td>666</td>
      <td>0.546547</td>
      <td>728</td>
      <td>7.728979</td>
      <td>1.093093</td>
    </tr>
    <tr>
      <th>179</th>
      <td>Marcin Gortat</td>
      <td>553</td>
      <td>0.546112</td>
      <td>604</td>
      <td>7.280832</td>
      <td>1.092224</td>
    </tr>
  </tbody>
</table>
</div>




```python
player_types = shots.pivot_table(
    index='player_name',
    columns='PTS_TYPE',
    values='FGM',
    aggfunc='mean'
).reset_index()
```


```python
player_types.columns = ['player_name', 'two_pct', 'three_pct']
```


```python
player_types = player_types[player_types['player_name'].isin(players['player_name'])]
```


```python
player_types.head()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>player_name</th>
      <th>two_pct</th>
      <th>three_pct</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>Aaron Brooks</td>
      <td>0.419753</td>
      <td>0.424242</td>
    </tr>
    <tr>
      <th>3</th>
      <td>Al Horford</td>
      <td>0.556068</td>
      <td>0.360000</td>
    </tr>
    <tr>
      <th>4</th>
      <td>Al Jefferson</td>
      <td>0.478426</td>
      <td>1.000000</td>
    </tr>
    <tr>
      <th>12</th>
      <td>Andre Drummond</td>
      <td>0.509259</td>
      <td>NaN</td>
    </tr>
    <tr>
      <th>17</th>
      <td>Andrew Wiggins</td>
      <td>0.453623</td>
      <td>0.357895</td>
    </tr>
  </tbody>
</table>
</div>




```python
player_types_long = player_types.melt(
    id_vars=['player_name'],
    var_name='shot_type',
    value_name='fg_pct')
```


```python
player_types_long.head()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>player_name</th>
      <th>shot_type</th>
      <th>fg_pct</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>Aaron Brooks</td>
      <td>two_pct</td>
      <td>0.419753</td>
    </tr>
    <tr>
      <th>1</th>
      <td>Al Horford</td>
      <td>two_pct</td>
      <td>0.556068</td>
    </tr>
    <tr>
      <th>2</th>
      <td>Al Jefferson</td>
      <td>two_pct</td>
      <td>0.478426</td>
    </tr>
    <tr>
      <th>3</th>
      <td>Andre Drummond</td>
      <td>two_pct</td>
      <td>0.509259</td>
    </tr>
    <tr>
      <th>4</th>
      <td>Andrew Wiggins</td>
      <td>two_pct</td>
      <td>0.453623</td>
    </tr>
  </tbody>
</table>
</div>




```python
quarter_results = pd.DataFrame({
  'quarter': quarters,
  'fg_pct': [None] * len(quarters),
  'attempts': [None] * len(quarters)
})
```


    ---------------------------------------------------------------------------

    NameError                                 Traceback (most recent call last)

    Cell In[63], line 2
          1 quarter_results = pd.DataFrame({
    ----> 2   'quarter': quarters,
          3   'fg_pct': [None] * len(quarters),
          4   'attempts': [None] * len(quarters)
          5 })


    NameError: name 'quarters' is not defined



```python
quarters = [1, 2, 3, 4]

quarter_results = pd.DataFrame({
  'quarter': quarters,
  'fg_pct': [None] * len(quarters),
  'attempts': [None] * len(quarters)
})
```


```python
for quarter in quarters:
  quarter_shots = shots[shots['PERIOD'] == quarter]
  quarter_results.loc[quarter_results['quarter'] == quarter, 'fg_pct'] = quarter_shots['FGM'].mean()
  quarter_results.loc[quarter_results['quarter'] == quarter, 'attempts'] = quarter_shots.shape[0]

quarter_results
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>quarter</th>
      <th>fg_pct</th>
      <th>attempts</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>1</td>
      <td>0.465108</td>
      <td>32300</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2</td>
      <td>0.456066</td>
      <td>30068</td>
    </tr>
    <tr>
      <th>2</th>
      <td>3</td>
      <td>0.462063</td>
      <td>30959</td>
    </tr>
    <tr>
      <th>3</th>
      <td>4</td>
      <td>0.442755</td>
      <td>27880</td>
    </tr>
  </tbody>
</table>
</div>




```python
shots.groupby('month').agg({'FGM': 'mean', 'GAME_ID': 'count'}).reset_index()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>month</th>
      <th>FGM</th>
      <th>GAME_ID</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>1</td>
      <td>0.453638</td>
      <td>31340</td>
    </tr>
    <tr>
      <th>1</th>
      <td>2</td>
      <td>0.449373</td>
      <td>20829</td>
    </tr>
    <tr>
      <th>2</th>
      <td>3</td>
      <td>0.447164</td>
      <td>4249</td>
    </tr>
    <tr>
      <th>3</th>
      <td>10</td>
      <td>0.457126</td>
      <td>3417</td>
    </tr>
    <tr>
      <th>4</th>
      <td>11</td>
      <td>0.460965</td>
      <td>29217</td>
    </tr>
    <tr>
      <th>5</th>
      <td>12</td>
      <td>0.460861</td>
      <td>33151</td>
    </tr>
  </tbody>
</table>
</div>




```python
shots.groupby('day').agg({'FGM': 'mean', 'GAME_ID': 'count'}).reset_index()
```




<div>
<style scoped>
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
  <thead>
    <tr style="text-align: right;">
      <th></th>
      <th>day</th>
      <th>FGM</th>
      <th>GAME_ID</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>0</th>
      <td>Friday</td>
      <td>0.459841</td>
      <td>25474</td>
    </tr>
    <tr>
      <th>1</th>
      <td>Monday</td>
      <td>0.459968</td>
      <td>16262</td>
    </tr>
    <tr>
      <th>2</th>
      <td>Saturday</td>
      <td>0.451129</td>
      <td>18334</td>
    </tr>
    <tr>
      <th>3</th>
      <td>Sunday</td>
      <td>0.451696</td>
      <td>15123</td>
    </tr>
    <tr>
      <th>4</th>
      <td>Thursday</td>
      <td>0.456875</td>
      <td>6945</td>
    </tr>
    <tr>
      <th>5</th>
      <td>Tuesday</td>
      <td>0.467210</td>
      <td>14852</td>
    </tr>
    <tr>
      <th>6</th>
      <td>Wednesday</td>
      <td>0.451235</td>
      <td>25213</td>
    </tr>
  </tbody>
</table>
</div>


