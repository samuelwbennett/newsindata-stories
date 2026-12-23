# What size of edge is worth calling large, and what can the sample detect? League-wide only.
import pandas as pd, numpy as np
from math import sqrt
R='/home/claude/work/chiefs/raw/'
c=['game_id','season','season_type','home_team','away_team','posteam','defteam','penalty','penalty_team','penalty_yards','first_down_penalty','epa','desc','ydstogo','down','yards_gained']
p=pd.concat([pd.read_parquet(f'{R}play_by_play_{y}.parquet',columns=c) for y in range(2018,2027)],ignore_index=True)
q=p[(p.penalty==1)&p.penalty_team.notna()&p.posteam.notna()].copy()
np_=q.desc.fillna('').str.contains('No Play',case=False)
print('share of accepted flags on nullified plays %.2f'%np_.mean())
# value to the team that benefits: nullified plays use their own expected points; tack-ons use the league's points per penalty yard
benef_off=(q.penalty_team!=q.posteam); v=np.where(benef_off,q.epa,-q.epa)
k=np_&(q.penalty_yards>0); slope=np.polyfit(q.penalty_yards[k].astype(float),v[k].astype(float),1); print('points per penalty yard on nullified plays: slope %.3f, mean value %.2f at mean yards %.1f'%(slope[0],np.nanmean(v[k]),q.penalty_yards[k].mean()))
q['val']=np.where(np_,v,q.penalty_yards.astype(float)*np.nanmean(v[k])/q.penalty_yards[k].mean())
g=p.groupby('game_id').agg(h=('home_team','first'),a=('away_team','first'),st=('season_type','first'))
t=q.groupby(['game_id','penalty_team']).val.sum()
g['hv']=[t.get((i,r.a),0)-t.get((i,r.h),0) for i,r in g.iterrows()]
for st in ('REG','POST'):
    x=g[g.st==st].hv; d=np.r_[x,-x]; sd=d.std()
    print(st,'SD of points edge per game %.2f'%sd,{n:round(1.96*sd/sqrt(n),2) for n in (21,139,160)},'luckiest of 32 over 139 games %.2f'%(2.07*sd/sqrt(139)))
s=pd.read_parquet(R+'games.parquet'); s=s[s.result.notna()&(s.season>=2018)&(s.game_type=='REG')&(s.location=='Home')]; print('home-field edge since 2018 %.2f points'%s.result.mean())
