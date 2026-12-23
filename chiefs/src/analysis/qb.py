# Quarterback tests: roughing and late-hit calls per hit, and interceptions wiped out by flags or replay.
import pandas as pd, numpy as np, re
rng=np.random.default_rng(5); M='00-0033873'
p=pd.read_pickle('plays.pkl'); p=p[p.season>=2006].copy(); f=pd.read_pickle('flags.pkl'); f=f[f.season>=2006]
key=lambda d:d.game_id.astype(str)+'_'+d.play_id.astype(int).astype(str); p['k']=key(p); f=f.assign(k=key(f)).drop_duplicates('k').set_index('k')
p['fl']=p.k.map(f.fl); p['out']=p.k.map(f.out); p['acc']=p.penalty==1
D=p[p['pass']==1].groupby('passer_id').size(); qbs=set(D[(D>=200)&(D.index!='')].index)
nm=p[p.passer_id.isin(qbs)].groupby('passer_id').passer.agg(lambda s:s.value_counts().index[0])
dq=p.passer_id.where((p['pass']==1)&p.passer_id.isin(qbs)); rq=p.rusher_id.where((p['rush']==1)&p.rusher_id.isin(qbs)&(p.qb_kneel!=1)); p['qb']=dq.fillna(rq); q=p[p.qb.notna()].copy()
q['run']=((q.qb_scramble==1)|((q['rush']==1)&rq.loc[q.index].notna()))
RTP='Roughing the Passer'; LATE={'Unnecessary Roughness','Personal Foul','Horse Collar Tackle','Horse Collar','Face Mask','Lowering the Head to Initiate Contact','Low Block','Unsportsmanlike Conduct'}
def calls(r,ok,types):
    if not isinstance(r.fl,list): return 0
    return sum(1 for t,_,ty,st in r.fl if t==str(r.defteam) and ty in types and (ok or st.lower() not in('declined','offsetting','superseded')))
g=q[q.fl.notna()]
q['rtp']=0; q['late']=0; q['rtp_all']=0; q['late_all']=0
q.loc[g.index,'rtp']=[calls(r,False,{RTP}) for r in g.itertuples()]; q.loc[g.index,'rtp_all']=[calls(r,True,{RTP}) for r in g.itertuples()]
onqb=(g.run|(g.sack==1)|g.desc.str.contains('sacked')); LT=LATE-{'Unsportsmanlike Conduct'}
q.loc[g.index,'late']=[calls(r,False,LT) if o else 0 for r,o in zip(g.itertuples(),onqb)]; q.loc[g.index,'late_all']=[calls(r,True,LT) if o else 0 for r,o in zip(g.itertuples(),onqb)]
q['call']=((q.rtp+q.late)>0).astype(int); q['call_all']=((q.rtp_all+q.late_all)>0).astype(int)
q['hit']=((q.qb_hit==1)|(q.sack==1)|q.run|(q.call_all==1)).astype(int)
q['po']=q.season_type.astype(str)=='POST'; q.to_pickle('qbplays.pkl')
# check against the NFL's own 2024 table
t=q[(q.season==2024)&~q.po].groupby('qb').agg(hits=('hit','sum'),calls=('call','sum'),calls_all=('call_all','sum')); t['name']=nm; t['r']=100*t.calls/t.hits; t['ra']=100*t.calls_all/t.hits
NFL={'T.Tagovailoa':7.32,'J.Allen':6.73,'B.Young':5.45,'C.Rush':4.88,'K.Murray':4.0,'J.Goff':3.81,'B.Mayfield':3.6,'P.Mahomes':3.53,'D.Jones':3.41,'A.Rodgers':3.31,'M.Stafford':3.03,'J.Daniels':2.53,'J.Love':2.47,'B.Purdy':2.46,'J.Burrow':2.44,'C.Williams':2.26,'K.Cousins':2.25,'S.Darnold':2.1,'G.Smith':2.05,'J.Herbert':2.01,'T.Lawrence':1.96,'W.Levis':1.92,'L.Jackson':1.74,'D.Prescott':1.59,'J.Winston':1.49,'A.Richardson':1.47,'G.Minshew':1.32,'R.Wilson':.96,'D.Maye':.85,'D.Carr':0,'J.Hurts':0,'C.Stroud':0,'B.Nix':0}
c=t[t.name.isin(NFL)].copy(); c['nfl']=c.name.map(NFL); c=c[c.hits>25]; print('2024 check: corr with NFL table accepted %.2f, all flags %.2f'%(c.r.corr(c.nfl),c.ra.corr(c.nfl))); print(c.sort_values('nfl',ascending=False).round(2).to_string(index=False))
