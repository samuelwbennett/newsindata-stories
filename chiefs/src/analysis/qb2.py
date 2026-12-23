import pandas as pd, numpy as np, re
rng=np.random.default_rng(5); M='00-0033873'
q=pd.read_pickle('qbplays.pkl'); nm=q.groupby('qb').passer.agg(lambda s:s.value_counts().index[0] if len(s.dropna()) else '')
nm=nm.where(nm!='',q.groupby('qb').rusher.agg(lambda s:s.value_counts().index[0] if len(s.dropna()) else ''))
def table(d,lab,minh,num='call_all'):
    # expected calls: the league's rate that season, for hits in the same mix of pocket hits and runs
    d=d.copy(); d['h']=d.hit; r=d[d.hit==1].groupby(['season','run'])[num].mean(); k=list(zip(d.season,d.run)); d['e']=np.where(d.hit==1,pd.Series(k).map(r.to_dict()).values,0.0)
    g=d.groupby('qb').agg(hits=('hit','sum'),calls=(num,'sum'),exp=('e','sum'),db=('hit','size')); g['name']=nm; g['r']=100*g.calls/g.hits; g['ratio']=g.calls/g.exp; e=g[g.hits>=minh].copy()
    sim=rng.poisson(e.exp.values,(20000,len(e))); z=(e.calls-e.exp)/np.sqrt(e.exp); zs=(sim-e.exp.values)/np.sqrt(e.exp.values); i=list(e.index).index(M)
    e['z']=z; o=e.sort_values('ratio',ascending=False); rk=list(o.index).index(M)+1; m=e.loc[M]
    print(f"== {lab} [{num}] QBs {len(e)} | Mahomes {int(m.calls)} calls on {int(m.hits)} hits = {m.r:.2f}/100 (expected {m.exp:.1f}, ratio {m.ratio:.2f}) rank {rk} | luck this QB {100*(sim[:,i]>=m.calls).mean():.1f}%, any QB {100*(zs.max(1)>=m.z).mean():.1f}%")
    print(o.head(8)[['name','hits','calls','exp','r','ratio','z']].round(2).to_string(index=False)); return o
q18=q[q.season>=2018]
a=table(q18,'2018-26 regular+playoffs',300); table(q18,'2018-26 regular+playoffs',300,'call'); 
b=table(q18[~q18.po],'2018-26 regular',300); c=table(q18[q18.po],'2018-25 playoffs',30); d=table(q,'2006-26 all',500)
table(q[q.po],'2006-25 playoffs',40)
for nmx in ('J.Allen','L.Jackson','J.Burrow','T.Brady','A.Rodgers','J.Hurts','D.Prescott','J.Goff','K.Cousins','P.Mahomes'):
    r=d[d.name==nmx]; 
    if len(r): print(nmx,r[['hits','calls','exp','r','ratio']].round(2).to_string(index=False,header=False))
# roughing only per dropback
x=q18[q18['pass']==1]; r=x.groupby('season').rtp_all.mean(); x=x.assign(e=x.season.map(r)); g=x.groupby('qb').agg(db=('rtp_all','size'),c=('rtp_all','sum'),e=('e','sum')); g['name']=nm; print('roughing flags per dropback, Mahomes',g.loc[M].to_dict()); g=g[g.db>=1500]; g['ratio']=g.c/g.e; g=g.sort_values('ratio',ascending=False); print('rank',list(g.index).index(M)+1,'of',len(g)); print(g.head(12).round(2).to_string(index=False))
y=x[x.po]; print('playoffs roughing',int(y[y.qb==M].rtp_all.sum()),'accepted',int(y[y.qb==M].rtp.sum()),'dropbacks',len(y[y.qb==M]),'expected at league playoff rate %.1f'%(len(y[y.qb==M])*y.rtp_all.mean()))
print(y.groupby('qb').agg(db=('rtp_all','size'),c=('rtp_all','sum')).assign(name=nm).query('db>=100').assign(r=lambda d:1000*d.c/d.db).sort_values('r',ascending=False).head(12).round(1).to_string(index=False))
