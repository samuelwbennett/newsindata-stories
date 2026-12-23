import pandas as pd, numpy as np
R='/home/claude/work/chiefs/raw/'
C='''play_id game_id season season_type week game_date home_team away_team posteam defteam qtr time quarter_seconds_remaining half_seconds_remaining game_seconds_remaining
down ydstogo yardline_100 goal_to_go score_differential posteam_timeouts_remaining defteam_timeouts_remaining ep epa wp wpa vegas_wp vegas_wpa desc play_type yards_gained
penalty penalty_team penalty_type penalty_yards penalty_player_id penalty_player_name first_down_penalty first_down pass rush qb_dropback qb_hit sack qb_scramble qb_kneel qb_spike
passer_id passer rusher_id rusher id name interception fumble_lost touchdown td_team air_yards shotgun no_huddle xpass roof spread_line home_coach away_coach
drive series special replay_or_challenge replay_or_challenge_result two_point_attempt field_goal_result home_score away_score location kickoff_attempt punt_attempt extra_point_attempt field_goal_attempt timeout order_sequence'''.split()
import pyarrow.parquet as pq
fr=[]
for y in range(1999,2027):
    f=f'{R}play_by_play_{y}.parquet'; have=set(pq.ParquetFile(f).schema.names); d=pd.read_parquet(f,columns=[c for c in C if c in have]); 
    for c in C:
        if c not in d: d[c]=np.nan
    fr.append(d[C])
p=pd.concat(fr,ignore_index=True)
for c in p.select_dtypes('float64'): p[c]=p[c].astype('float32') if c not in('play_id','order_sequence') else p[c]
for c in ('game_id','season_type','home_team','away_team','posteam','defteam','play_type','penalty_team','penalty_type','roof','home_coach','away_coach','location','replay_or_challenge_result','field_goal_result','td_team'): p[c]=p[c].astype('category')
p.to_pickle('/home/claude/work/chiefs/plays.pkl'); print(p.shape, round(p.memory_usage(deep=True).sum()/1e9,2),'GB')
q=p[p.penalty==1]
print(q.penalty_type.value_counts().head(60).to_string())
