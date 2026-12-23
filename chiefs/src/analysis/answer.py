# Every team's place on each test, for the figure that answers the question. Positive always means the calls helped.
import pandas as pd, numpy as np, json
L=pd.read_pickle('teamgames.pkl'); L['po']=L.po.astype(bool); D=L[L.season>=2018]; R=D[~D.po]; P=D[D.po]; M='00-0033873'
def rank(s,k): s=s.sort_values(ascending=False); return list(s.index).index(k)+1,len(s)
ok=P.groupby('team').size(); ok=ok[ok>=5].index; P=P[P.team.isin(ok)]
out={'reg':[[t,round(v,3),int(n)] for t,v,n in R.groupby('team').all_v.agg(['mean','size']).sort_values('mean',ascending=False).itertuples()],
     'po':[[t,round(v,3),int(n)] for t,v,n in P.groupby('team').all_v.agg(['mean','size']).sort_values('mean',ascending=False).itertuples()]}
T=[]
def add(sec,name,s,k): r,n=rank(s,k); z=(s-s.mean())/s.std(); T.append(dict(sec=sec,name=name,v=float(s[k]),rank=r,n=n,z=float(z[k]),others=[round(float(x),3) for i,x in z.items() if i!=k])); print(f'{sec:12s} {name:44s} KC {s[k]:+.3f} rank {r}/{n} z {z[k]:+.2f} best {s.idxmax()} {s.max():+.3f} worst {s.idxmin()} {s.min():+.3f}')
g=R.groupby('team')
add('reg','Points from all flags',g.all_v.mean(),'KC'); add('reg','Penalty yards',g.all_y.mean(),'KC'); add('reg','Judgment calls',g.jud_v.mean(),'KC'); add('reg','Late flags in close games',g.clutch_w.mean(),'KC'); add('reg','Flag count',g.all_n.mean(),'KC')
g=P.groupby('team')
add('po','Points from all flags',g.all_v.mean(),'KC'); add('po','Penalty yards',g.all_y.mean(),'KC'); add('po','Judgment calls',g.jud_v.mean(),'KC'); add('po','Late flags in close games',g.clutch_w.mean(),'KC'); add('po','Flag count',g.all_n.mean(),'KC')
q=pd.read_pickle('qbplays.pkl'); q=q[q.season>=2018]; e=q.groupby('qb').agg(h=('hit','sum'),c=('call_all','sum')); e=e[e.h>=300]; add('qb','Roughing calls, per hit',100*e.c/e.h,M)
z=pd.read_pickle('ints.pkl'); z=z[z.season>=2018]; t=z.groupby('qb').agg(o=('off_int','sum'),fl=('flag_int','sum'),rp=('rep_int','sum'),fr=('er_free','sum')); t['tot']=t.o+t.fl+t.rp; t=t[t.tot>=40]; add('qb','Interceptions erased',100*(t.fl+t.rp)/t.tot,M); add('qb','Interceptions erased, without free plays',100*(t.fl+t.rp-t.fr)/(t.tot-t.fr),M)
f=pd.read_csv('data/fines.csv',index_col=0); add('miss','Own dangerous fouls missed',100*f.u/f.n,'KC'); add('miss','Dangerous fouls against them missed',-100*f.au/f.an,'KC'); add('miss','Missed fouls, theirs minus opponents’',100*(f.u/f.n-f.au/f.an),'KC')
out['tests']=T; json.dump(out,open('data/answer.json','w'))
k=D[(D.team=='KC')&(D.qb==M)]; print('playoff flag count: opponents flagged more',int((k[k.po].all_n>0).sum()),'KC more',int((k[k.po].all_n<0).sum()),'even',int((k[k.po].all_n==0).sum()),'| regular season: opp more',int((k[~k.po].all_n>0).sum()),'KC more',int((k[~k.po].all_n<0).sum()),'even',int((k[~k.po].all_n==0).sum()))
