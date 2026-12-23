# Sample sizes and coverage only. No flags are counted for or against Kansas City here.
import pandas as pd, numpy as np
from math import sqrt
R='/home/claude/work/chiefs/raw/'; M='00-0033873'
c=['game_id','season','season_type','qtr','posteam','defteam','pass','passer_id','penalty','penalty_type','qb_hit','sack','interception','score_differential','down','play_type','wpa','epa','air_yards','desc']
p=pd.concat([pd.read_parquet(f'{R}play_by_play_{y}.parquet',columns=c) for y in range(1999,2027)],ignore_index=True)
q=p[p.penalty==1]; print('wpa present on penalty plays by era', q.wpa.notna().groupby(q.season).mean().round(3).min())
e=q.desc.fillna('').str.upper().str.count('ENFORCED'); print('plays with 2+ enforced flags: %.2f%%'%(100*(e>=2).mean()),' none marked enforced: %.2f%%'%(100*(e==0).mean()))
s=p[p.season>=2018]; db=s[(s['pass']==1)&(s.passer_id==M)]; ot=s[(s['pass']==1)&s.passer_id.notna()&(s.passer_id!=M)]
rt=(ot.penalty==1)&(ot.penalty_type=='Roughing the Passer'); rate=rt.sum()/len(ot); allr=((s.penalty==1)&(s.penalty_type=='Roughing the Passer')).sum()
print('league roughing since 2018',allr,'captured on other QBs dropbacks',rt.sum(),'rate per 1000 %.2f'%(1000*rate))
for n,d in (('all',db),('playoffs',db[db.season_type=='POST'])):
    E=rate*len(d); print(n,'Mahomes dropbacks',len(d),'expected roughing %.1f'%E,'luck %.1f to %.1f (±%.0f%%)'%(E-1.96*sqrt(E),E+1.96*sqrt(E),196/sqrt(E)))
o=p[(p.season>=2006)&(p['pass']==1)&p.passer_id.notna()&(p.passer_id!='')]; n=o.groupby('passer_id').size(); print('QBs since 2006 with 1000+ dropbacks',(n>=1000).sum(),'2000+',(n>=2000).sum(),'3000+',(n>=3000).sum())
g=s[(s.passer_id==M)].game_id.unique(); k=s[s.game_id.isin(g)&(s.posteam=='KC')]
l=k[(k.qtr>=4)&(k.score_differential.abs()<=8)]; print('Mahomes games',len(g),'games with a one-score 4th quarter/OT snap for KC offense',l.game_id.nunique(),'plays',len(l))
print('Mahomes official interceptions since 2018 incl playoffs',int(s[(s.passer_id==M)].interception.sum()))
f=pd.read_parquet(R+'officials.parquet'); print('officials seasons',f.season.min(),f.season.max(),'games',f.game_id.nunique()); print(f[f.position=='Referee'].groupby('season').size().to_dict())
