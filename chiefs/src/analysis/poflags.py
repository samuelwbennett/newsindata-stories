# How unusual is it to be the less-flagged team in 17 of 21 playoff games?
import pandas as pd, numpy as np
from math import comb
rng=np.random.default_rng(8); L=pd.read_pickle('teamgames.pkl'); g=pd.read_parquet('raw/games.parquet')[['game_id','gameday','location']]; q=L[L.po.astype(bool)].merge(g,on='game_id').sort_values(['gameday','game_id'])
r=L[~L.po.astype(bool)]; print('regular season: home team less flagged %.3f of untied games'%((r[r.home==1].all_n>0).sum()/(r[r.home==1].all_n!=0).sum()))
s=q[q.season>=2018]; t=s.groupby('team').all_n.agg(w=lambda x:(x>0).sum(),l=lambda x:(x<0).sum(),t=lambda x:(x==0).sum()); t['n']=t.sum(axis=1); t['pct']=t.w/(t.w+t.l); print(t[t.n>=5].sort_values('pct',ascending=False).round(2).to_string())
# fair-coin simulation on the real playoff schedule since 2018, ties kept as ties
h=s[s.home==1]; T=sorted(s.team.unique()); ix={a:i for i,a in enumerate(T)}; H=h.team.map(ix).values; A=h.opp.map(ix).values; nt=(h.all_n!=0).values; n=np.bincount(np.r_[H[nt],A[nt]],minlength=len(T)); ok=np.array([t.loc[a,'n']>=5 for a in T])
tail={}
def p(w,m): 
    if (w,m) not in tail: tail[(w,m)]=sum(comb(m,j) for j in range(w,m+1))/2**m
    return tail[(w,m)]
act=p(int(t.loc['KC','w']),int(t.loc['KC','w']+t.loc['KC','l'])); hit=0; N=20000
for _ in range(N):
    c=rng.random(nt.sum())<.5; w=np.bincount(np.where(c,H[nt],A[nt]),minlength=len(T)); hit+=min(p(int(w[i]),int(n[i])) for i in range(len(T)) if ok[i])<=act+1e-12
print('KC %d-%d-%d, chance for one team %.2f%%, for any of %d teams %.1f%%'%(t.loc['KC','w'],t.loc['KC','l'],t.loc['KC','t'],100*act,ok.sum(),100*hit/N))
best=[]
for a,d in q.groupby('team'):
    v=np.sign(d.all_n.values); 
    if len(v)<21: continue
    b=[((v[i:i+21]>0).sum(),(v[i:i+21]<0).sum(),d.gameday.values[i],d.gameday.values[i+20]) for i in range(len(v)-20)]; best.append((a,)+max(b))
print('best 21-game playoff run since 1999 (less flagged, more flagged)'); print(pd.DataFrame(best,columns=['team','less','more','from','to']).sort_values('less',ascending=False).to_string(index=False))
v=np.sign(q[q.team=='KC'].all_n.values); 
# rolling 21-game playoff points, all teams since 1999
bp=[]
for a,d in q.groupby('team'):
    if len(d)<21: continue
    x=d.all_v.rolling(21).mean(); i=x.values.argmax() if False else np.nanargmax(x.values); bp.append((a,round(np.nanmax(x),2),d.gameday.values[i-20],d.gameday.values[i],len(d)))
print('best 21-game playoff run by points'); print(pd.DataFrame(bp,columns=['team','pts','from','to','games']).sort_values('pts',ascending=False).to_string(index=False))
