# How big a swing can luck produce? All 32 teams pooled; no team is named or ranked here.
import pandas as pd, numpy as np
from math import sqrt
rng=np.random.default_rng(7)
p=pd.read_pickle('/home/claude/work/chiefs/all.pkl')
print('accepted flags 1999-2026',int(p.penalty.sum()),'roughing',int(((p.penalty==1)&(p.penalty_type=='Roughing the Passer')).sum()))
m=p[(p.season>=2018)]
q=m[(m.penalty==1)&m.penalty_team.notna()]
g=m.groupby('game_id').agg(home=('home_team','first'),away=('away_team','first'),st=('season_type','first')).reset_index()
c=q.groupby(['game_id','penalty_team']).agg(n=('penalty','sum'),y=('penalty_yards','sum')).reset_index()
rt=q[q.penalty_type=='Roughing the Passer'].groupby(['game_id','penalty_team']).size().rename('r').reset_index()
def side(col):
    t=g.rename(columns={col:'penalty_team'})[['game_id','penalty_team']].merge(c,how='left').merge(rt,how='left').fillna(0); return t
h,a=side('home'),side('away')
g['dn']=a.n-h.n; g['dy']=a.y-h.y; g['hn']=h.n; g['an']=a.n; g['rh']=a.r; g['ra']=h.r
for st in ['REG','POST']:
    x=g[g.st==st]; # treat each team-game symmetrically: +d for home, -d for away
    d=np.r_[x.dn,-x.dn]; y=np.r_[x.dy,-x.dy]; n=np.r_[x.hn,x.an]; r=np.r_[x.rh,x.ra]
    print(st,'games',len(x),'flags per team-game %.2f'%n.mean(),'SD of flag edge %.2f'%d.std(),'SD of yard edge %.1f'%y.std(),'roughing drawn per team-game %.3f'%r.mean(), 'total roughing',int(r.sum()))
    for k in (3,21,140):
        print('   over',k,'games, 95%% of luck: flags ±%.2f, yards ±%.1f per game (total yards ±%.0f)'%(1.96*d.std()/sqrt(k),1.96*y.std()/sqrt(k),1.96*y.std()*sqrt(k)))
    lam=r.mean()*21; s=rng.poisson(lam,1_000_000); print('   roughing calls expected in 21 games %.2f, 95%% luck range %d-%d'%(lam,np.quantile(s,.025),np.quantile(s,.975)))
# luckiest of 32 fair teams
z=rng.standard_normal((400000,32)).max(1); print('luckiest of 32 fair teams: mean %.2f SD above average; top team beats 1.96 SD in %.0f%% of fair leagues'%(z.mean(),100*(z>1.96).mean()))
yr=g[g.st=='REG']; y=np.r_[yr.dy,-yr.dy]; print('so over 140 fair regular-season games the luckiest team would still look %.1f yards a game ahead'%(z.mean()*y.std()/sqrt(140)))
# sample sizes only for the quarterback question
mah=m[m.passer_player_id=='00-0033873']; print('Mahomes id check',m[m.passer_player_id=='00-0033873'].desc.iloc[0][:60])
db=p[(p.passer_player_id=='00-0033873')&(p.qb_dropback==1)]
print('Mahomes dropbacks with a pass or sack',len(db),'playoffs',(db.season_type=='POST').sum(),'QB hits',int(db.qb_hit.sum()),'sacks',int(db.sack.sum()))
lg=m[(m.qb_dropback==1)&(m.passer_player_id!='00-0033873')]; rr=((lg.penalty==1)&(lg.penalty_type=='Roughing the Passer')).sum()/len(lg)
E=rr*len(db); print('league roughing per 1000 dropbacks %.2f; expected in that many dropbacks %.0f; luck range %.0f to %.0f (±%.0f%%)'%(1000*rr,E,E-1.96*sqrt(E),E+1.96*sqrt(E),100*1.96/sqrt(E)))
Ep=rr*(db.season_type=='POST').sum(); print('playoff dropbacks: expected %.1f'%Ep)
o=pd.read_parquet('/home/claude/work/chiefs/raw/officials.parquet'); s=pd.read_parquet('/home/claude/work/chiefs/raw/games.parquet')
s=s[s.result.notna()]; k=s[((s.home_team=='KC')&(s.home_qb_id=='00-0033873'))|((s.away_team=='KC')&(s.away_qb_id=='00-0033873'))]
ref=o[o.position.isin(['R','Referee'])]; print('positions',o.position.value_counts().to_dict()); j=k.merge(ref[['game_id','official_name']],on='game_id',how='left')
print('Mahomes starts',len(k),'with referee',j.official_name.notna().sum(),'different referees',j.official_name.nunique(),'median games each',j.official_name.value_counts().median(),'max',j.official_name.value_counts().max())
