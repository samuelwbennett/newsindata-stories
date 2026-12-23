import pandas as pd, numpy as np
L=pd.read_pickle('teamgames.pkl'); L['po']=L.po.astype(bool); G=pd.read_parquet('raw/games.parquet')[['game_id','home_team','result']]; L=L.merge(G[['game_id','result']],on='game_id'); L['won']=np.where(L.home==1,L.result>0,L.result<0)
f=pd.read_pickle('flags.pkl'); a=f[f.acc].copy(); c=a.groupby([a.game_id.astype(str),a.pt.astype(str)]).size(); L['mine']=[c.get((x,y),0) for x,y in zip(L.game_id,L.team)]
o=L[L.po&(L.team!='KC')&(L.opp!='KC')]
for lab,d in (('since 2018',o[o.season>=2018]),('since 1999',o)): 
    u=d[(d.all_n!=0)&d.won]; print(lab,'other playoff games: winners flagged %.2f, losers %.2f; winner less flagged in %.1f%% of %d untied games'%(d[d.won].mine.mean(),d[~d.won].mine.mean(),100*(u.all_n>0).mean(),len(u)))
k=L[(L.team=='KC')&L.po&(L.season>=2018)]; print('KC playoff record',k.won.sum(),(~k.won).sum(),'| less flagged in wins',((k.all_n>0)&k.won).sum(),'of',k.won.sum(),'in losses',((k.all_n>0)&~k.won).sum(),'of',(~k.won).sum())
p=(o[(o.all_n!=0)&o.won].all_n>0).mean(); rng=np.random.default_rng(2); w=(k[k.all_n!=0].won).values; pr=np.where(w,p,1-p); s=(rng.random((300000,len(pr)))<pr).sum(1); print('expected given wins and losses %.1f of %d, chance of 17+ %.2f%%'%(pr.sum(),len(pr),100*(s>=17).mean()))
k2=L[(L.opp=='KC')&L.po&(L.season>=2018)]; print('opponents flagged vs KC when they lost %.2f, when they won %.2f'%(k2[~k2.won].mine.mean(),k2[k2.won].mine.mean()))
r=L[~L.po&(L.season>=2018)&(L.team=='KC')]; print('regular season KC less flagged %d of %d untied (%.0f%%)'%((r.all_n>0).sum(),(r.all_n!=0).sum(),100*(r.all_n>0).sum()/(r.all_n!=0).sum()))
