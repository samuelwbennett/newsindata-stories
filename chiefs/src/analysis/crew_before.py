# Referees, before-and-after, own flags, other winners.
import pandas as pd, numpy as np
rng=np.random.default_rng(11); M='00-0033873'
L=pd.read_pickle('teamgames.pkl'); A=pd.read_pickle('adj.pkl')
o=pd.read_parquet('raw/officials.parquet'); r=o[o.position=='Referee'].drop_duplicates('game_id').set_index('game_id').official_name
# --- referees: does Kansas City's margin differ by referee more than chance?
def refs(L0,team,lab,col):
    k=L0[(L0.team==team)].copy(); k['ref']=k.game_id.map(r); k=k[k.ref.notna()]; n=k.groupby('ref')[col].agg(['mean','size']); 
    mu=k[col].mean(); stat=((n['mean']-mu)**2*n['size']).sum(); v=k[col].values; code=pd.factorize(k.ref)[0]; cnt=np.bincount(code)
    sim=np.empty(10000)
    for i in range(10000):
        p=rng.permutation(v); m=np.bincount(code,weights=p)/cnt; sim[i]=((m-mu)**2*cnt).sum()
    return stat,(sim>=stat).mean(),n
s18=A[A.season>=2018]; st,p,n=refs(s18,'KC','KC','adj_v'); print('referee spread for KC, share of shuffles at least as spread out: %.1f%%'%(100*p),'referees',len(n)); print(n[n['size']>=5].sort_values('mean',ascending=False).round(2).to_string())
ps={t:refs(s18,t,t,'adj_v')[1] for t in sorted(s18.team.unique())}; print('teams with p<5%:',{k:round(v,3) for k,v in ps.items() if v<.05},'KC rank',sorted(ps.values()).index(ps['KC'])+1)
# --- before and after, all teams
def mean(d,c): return d.groupby('team')[c].mean()
a=L[L.season.between(2013,2017)]; b=L[L.season>=2018]
for c in ('all_n','all_y','all_v','all_w','clutch_w'):
    d=(mean(b,c)-mean(a,c)).sort_values(ascending=False); print(f"{c}: KC before {mean(a,c)['KC']:+.3f} (rank {(mean(a,c)>mean(a,c)['KC']).sum()+1}) after {mean(b,c)['KC']:+.3f} change {d['KC']:+.3f} rank {list(d.index).index('KC')+1}/32")
k=L[(L.team=='KC')&(L.season>=2018)]; print('since 2018 with Mahomes',k[k.qb==M].all_v.mean().round(2),len(k[k.qb==M]),'without',k[k.qb!=M].all_v.mean().round(2),len(k[k.qb!=M]))
# --- other winners
names=pd.concat([pd.read_parquet('raw/games.parquet')[['home_qb_id','home_qb_name']].set_axis(['i','n'],axis=1),pd.read_parquet('raw/games.parquet')[['away_qb_id','away_qb_name']].set_axis(['i','n'],axis=1)]).dropna().drop_duplicates('i').set_index('i').n
g=L.groupby('qb').agg(st=('all_v','size'),v=('all_v','mean'),y=('all_y','mean'),n=('all_n','mean'),w=('all_w','mean'),cw=('clutch_w','mean')); g['name']=names; e=g[g.st>=100].sort_values('v',ascending=False); e['rank']=range(1,len(e)+1); print('QBs with 100+ starts since 1999',len(e)); print(e[['rank','name','st','v','y','n','w','cw']].round(3).to_string(index=False))
po=L[L.po].groupby('qb').agg(st=('all_v','size'),v=('all_v','mean'),y=('all_y','mean'),n=('all_n','mean')); po['name']=names; q=po[po.st>=8].sort_values('v',ascending=False); print('playoff starts 8+'); print(q.round(2).to_string(index=False))
