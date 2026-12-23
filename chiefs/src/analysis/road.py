# Why is the Chiefs' home-road gap so wide? By season, by era, by kind of flag, by who drew it.
import pandas as pd, numpy as np
rng=np.random.default_rng(5); L=pd.read_pickle('site.pkl'); R=L[~L.po&(L.site!='N')]
def split(d,c='all_v'): t=d.pivot_table(index='team',columns='site',values=c,aggfunc='mean'); t['split']=t.H-t.A; return t
print('== KC by season (regular season): home, road, rank of split'); 
for y in range(2013,2027):
    t=split(R[R.season==y]); k=t.loc['KC']; print(y,'home %+.1f road %+.1f split %+.1f rank %d'%(k.H,k.A,k.split,(t.split>k.split).sum()+1), '| home rank',int((t.H>k.H).sum()+1),'road rank',int((t.A>k.A).sum()+1))
print('\n== by era')
for a,b in ((1999,2012),(2013,2017),(2018,2021),(2022,2026),(2018,2026)):
    t=split(R[R.season.between(a,b)]); k=t.loc['KC']; print(a,b,'home %+.2f (rank %d) road %+.2f (rank %d) split %+.2f (rank %d of %d), league split %+.2f'%(k.H,(t.H>k.H).sum()+1,k.A,(t.A>k.A).sum()+1,k.split,(t.split>k.split).sum()+1,len(t),t.split.mean()))
# every 9-season window for every team since 1999: is this a rare split?
W=[]
for a in range(1999,2019):
    t=split(R[R.season.between(a,a+8)]); W+= [(a,x,t.loc[x,'H'],t.loc[x,'A'],t.loc[x,'split']) for x in t.index]
W=pd.DataFrame(W,columns=['from','team','H','A','split']).sort_values('split',ascending=False); print('\nwidest 9-season splits since 1999'); print(W.drop_duplicates('team').head(6).round(2).to_string(index=False)); print('worst road, 9 seasons'); print(W.sort_values('A').drop_duplicates('team').head(5).round(2).to_string(index=False))
# by kind of flag, KC against the league, per game
f=pd.read_pickle('flags.pkl'); a=f[f.acc.astype(bool)&(f.season>=2018)&(f.season_type.astype(str)=='REG')].copy(); a['g']=a.game_id.astype(str); a['pt']=a.pt.astype(str); a['ty']=a.penalty_type.astype(str)
PRE={'False Start','Delay of Game','Defensive Offside','Neutral Zone Infraction','Encroachment','Illegal Formation','Illegal Shift','Illegal Motion','Defensive 12 On-field','Defensive Too Many Men on Field','Offensive 12 On-field','Offensive Too Many Men on Field','Illegal Substitution','Defensive Delay of Game','Offensive Offside'}
GRP={'False Start':'false start','Offensive Holding':'offensive holding','Defensive Pass Interference':'coverage','Defensive Holding':'coverage','Illegal Contact':'coverage','Roughing the Passer':'roughing/personal','Unnecessary Roughness':'roughing/personal','Face Mask':'roughing/personal','Horse Collar Tackle':'roughing/personal','Offensive Pass Interference':'offensive PI'}
a['gr']=[GRP.get(t,'other pre-snap' if t in PRE else 'other') for t in a.ty]
S=R[R.season>=2018][['game_id','team','opp','site']].copy(); S['g']=S.game_id.astype(str)
c=a.groupby(['g','pt','gr']).agg(n=('val','size'),v=('val','sum')); ng=S.groupby(['team','site']).size()
rows=[]
for gr in sorted(a.gr.unique()):
    q=c.xs(gr,level='gr'); own=[q.n.get((g,t),0) for g,t in zip(S.g,S.team)]; op=[q.n.get((g,t),0) for g,t in zip(S.g,S.opp)]; ov=[-q.v.get((g,t),0) for g,t in zip(S.g,S.team)]; pv=[q.v.get((g,t),0) for g,t in zip(S.g,S.opp)]
    X=S.assign(own=own,op=op,ov=ov,pv=pv); K=X[X.team=='KC'].groupby('site')[['own','op','ov','pv']].mean(); Z=X.groupby('site')[['own','op','ov','pv']].mean()
    rows.append((gr,K.own.H,K.own.A,Z.own.H,Z.own.A,K.op.H,K.op.A,(K.ov+K.pv).H,(K.ov+K.pv).A,(Z.ov+Z.pv).H,(Z.ov+Z.pv).A))
T=pd.DataFrame(rows,columns=['kind','KC own H','KC own A','lg own H','lg own A','KC opp H','KC opp A','KC net H','KC net A','lg net H','lg net A']); T['KC split']=T['KC net H']-T['KC net A']; T['lg split']=T['lg net H']-T['lg net A']; T['extra']=T['KC split']-T['lg split']; print('\nper game, by kind of flag (own = flags on the team itself; net = points)'); print(T.sort_values('extra',ascending=False).round(2).to_string(index=False)); print('totals',T[['KC net H','KC net A','lg net H','lg net A','KC split','lg split','extra']].sum().round(2).to_dict())
own=a.groupby(['g','pt']).size(); X=S.assign(own=[own.get((g,t),0) for g,t in zip(S.g,S.team)],op=[own.get((g,t),0) for g,t in zip(S.g,S.opp)]); z=X.groupby(['team','site'])[['own','op']].mean().unstack(); print('\nflags per game: KC own home %.2f road %.2f, opponents at Arrowhead %.2f, opponents hosting KC %.2f | league own home %.2f road %.2f'%(z.own.H['KC'],z.own.A['KC'],z.op.H['KC'],z.op.A['KC'],X[X.site=='H'].own.mean(),X[X.site=='A'].own.mean())); 
for nm,s,asc in (('KC own flags on the road',z.own.A,False),('KC own flags at home',z.own.H,False),('flags on opponents hosting KC',z.op.A,True),('flags on visitors to Arrowhead',z.op.H,False)): print('  ',nm,'%.2f'%s['KC'],'rank',list(s.sort_values(ascending=asc).index).index('KC')+1,'(1 = worst for KC)' if nm!='flags on visitors to Arrowhead' else '(1 = most flags on visitors)')
