# League-wide coverage and noise only. Kansas City is never split out here, so the answer stays unseen.
import pandas as pd, numpy as np, sys
R='/home/claude/work/chiefs/raw/'
cols=['game_id','season','season_type','week','posteam','defteam','home_team','away_team','penalty','penalty_team','penalty_type','penalty_yards','penalty_player_name','first_down_penalty','epa','wpa','qb_hit','sack','qb_dropback','qb_scramble','desc','interception','qtr','score_differential','down','play_type','passer_player_id','replay_or_challenge','replay_or_challenge_result']
fr=[]
for y in range(1999,2027):
    d=pd.read_parquet(f'{R}play_by_play_{y}.parquet',columns=cols); fr.append(d)
p=pd.concat(fr,ignore_index=True); p.to_pickle('/home/claude/work/chiefs/all.pkl')
print('plays',len(p),'games',p.game_id.nunique())
D=p.desc.fillna('').str.upper()
p['txt']=D.str.contains('PENALTY'); p['decl']=D.str.contains('PENALTY')&D.str.contains('DECLINED'); p['off']=D.str.contains('OFFSETTING')
g=p.groupby('season').agg(games=('game_id','nunique'),flags=('penalty','sum'),txt=('txt','sum'),declined=('decl','sum'),offset=('off','sum'),qb_hit=('qb_hit','sum'),sacks=('sack','sum'),replay=('replay_or_challenge','sum'))
q=p[p.penalty==1]
g['type%']=(q.penalty_type.notna().groupby(q.season).mean()*100).round(1); g['team%']=(q.penalty_team.notna().groupby(q.season).mean()*100).round(1); g['player%']=(q.penalty_player_name.notna().groupby(q.season).mean()*100).round(1); g['epa%']=(q.epa.notna().groupby(q.season).mean()*100).round(1)
g['RTP']=(q.penalty_type=='Roughing the Passer').groupby(q.season).sum()
print(g.to_string())
