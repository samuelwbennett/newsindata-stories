# Second route to the headline numbers: raw play-by-play columns only, no text parsing, no home-made models.
import pandas as pd, numpy as np, re
NT={'OAK':'LV','SD':'LAC','STL':'LA'}; M='00-0033873'
s=pd.read_parquet('raw/games.parquet'); s=s[(s.season>=2018)&s.result.notna()]
R=[]
for y in range(2018,2027):
    p=pd.read_parquet(f'raw/play_by_play_{y}.parquet',columns=['game_id','season','season_type','home_team','away_team','posteam','defteam','penalty','penalty_team','penalty_yards','epa','wpa','play_type','desc','ep']); R.append(p[(p.penalty==1)&p.penalty_team.notna()])
p=pd.concat(R); 
for c in ('home_team','away_team','posteam','defteam','penalty_team'): p[c]=p[c].replace(NT)
p['ben']=np.where(p.penalty_team==p.home_team,p.away_team,p.home_team)
nop=p.play_type=='no_play'; v=np.where(p.penalty_team==p.posteam,-p.epa,p.epa); per=v[nop&(p.penalty_yards>0)].sum()/p.penalty_yards[nop&(p.penalty_yards>0)].sum(); p['simple']=np.where(nop,v,p.penalty_yards*per)
teams=sorted(set(p.home_team)); gm=s.assign(h=s.home_team.replace(NT),a=s.away_team.replace(NT),po=s.game_type!='REG')
def tab(col,po):
    q=p[(p.season_type=='POST')==po]; g=q.assign(x=(q[col] if col else 1)).groupby('ben').x.sum(); l=q.assign(x=(q[col] if col else 1)).groupby('penalty_team').x.sum(); d=gm[gm.po==po]; n=d.h.value_counts().add(d.a.value_counts(),fill_value=0); t=((g-l)/n).dropna(); t=t[n.reindex(t.index)>=5]; return t.sort_values(ascending=False)
for po in (False,True):
    for col in (None,'penalty_yards','simple'):
        t=tab(col,po); print('playoffs' if po else 'regular ',(col or 'flags').ljust(14),'KC %+.2f rank %d of %d | worst: %s'%(t['KC'],list(t.index).index('KC')+1,len(t),', '.join(f'{k} {x:+.2f}' for k,x in t.tail(3).items())))
# The Ringer's published figures cover 2018-24 before Super Bowl LIX: regular -954 yards, playoffs +288
k=p[(p.season<=2024)]; f=lambda q:int(q[q.ben=='KC'].penalty_yards.sum()-q[q.penalty_team=='KC'].penalty_yards.sum()); kc=k[(k.home_team=='KC')|(k.away_team=='KC')]
print('Ringer check: regular',f(kc[kc.season_type=='REG']),'(published -954) playoffs before SB LIX',f(kc[(kc.season_type=='POST')&(kc.game_id!='2024_22_KC_PHI')]),'(published +288)')
# CBS: 11 straight playoff games without more penalties than the opponent, through the Jan. 18, 2025 game
z=kc[kc.season_type=='POST'].assign(o=lambda d:(d.penalty_team!='KC').astype(int),m=lambda d:(d.penalty_team=='KC').astype(int)).groupby('game_id')[['m','o']].sum(); print('playoff flags KC-opponent',' '.join(f'{a}-{b}' for a,b in zip(z.m,z.o)))
# sensitivity: drop each season
L=pd.read_pickle('teamgames.pkl'); q=L[(L.season>=2018)&~L.po.astype(bool)]
print('regular-season KC rank dropping one season:',{int(y):int((lambda t:(t>t['KC']).sum()+1)(q[q.season!=y].groupby('team').all_v.mean())) for y in range(2018,2027)}); w=L[(L.season>=2019)&~L.po.astype(bool)].groupby('team').all_v.mean(); print('since 2019: KC %.2f rank %d'%(w['KC'],(w>w['KC']).sum()+1))
# flags thrown, whether or not they counted
f=pd.read_pickle('flags.pkl'); f=f[f.season>=2018]; rows=[(g,po,t) for g,po,fl in zip(f.game_id.astype(str),f.season_type.astype(str),f.fl) for t,_,_,_ in fl]; d=pd.DataFrame(rows,columns=['g','st','t']); 
for st in ('REG','POST'):
    e=d[d.st==st]; own=e.groupby('t').size(); G=gm[gm.po==(st=='POST')]; n=G.h.value_counts().add(G.a.value_counts(),fill_value=0); tot=e.groupby('g').size(); opp={t:tot.reindex(G[(G.h==t)|(G.a==t)].game_id).fillna(0).sum()-own.get(t,0) for t in teams}; r=((pd.Series(opp)-own)/n).dropna(); r=r[n.reindex(r.index)>=5].sort_values(ascending=False); print(st,'all flags thrown, net per game KC %+.2f rank %d of %d'%(r['KC'],list(r.index).index('KC')+1,len(r)))
x=pd.read_pickle('kcgames.pkl'); x=x[x.qb==M].sort_values('all_v',ascending=False); print('most helpful Mahomes games'); print(x.head(5)[['gameday','away_team','home_team','all_n','all_y','all_v']].round(1).to_string(index=False)); print('rank of Dec 21, 2026:',list(x.gameday.astype(str)).index('2026-12-21')+1,'of',len(x))
a=pd.read_pickle('flags.pkl'); a=a[(a.game_id.astype(str)=='2026_15_NE_KC')&a.acc]; 
for r in a.sort_values('val',ascending=False).itertuples(): print(f"  {r.pt} {r.penalty_type}: {'+' if r.ben=='KC' else '-'}{r.val:.1f} | {r.desc[:110]}")
