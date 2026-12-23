# Stress tests: 17 of 21 with real schedules, ties, habits, site and overlapping windows; leave-one-out; exclusions; similar teams.
import pandas as pd, numpy as np, statsmodels.api as sm
rng=np.random.default_rng(33); M='00-0033873'; L=pd.read_pickle('site.pkl'); L['po']=L.po.astype(bool)
f=pd.read_pickle('flags.pkl'); a=f[f.acc.astype(bool)].copy(); a['g']=a.game_id.astype(str); a['pt']=a.pt.astype(str); c=a.groupby(['g','pt']).size(); L['mine']=[c.get((g,t),0) for g,t in zip(L.game_id.astype(str),L.team)]
hab=L[~L.po].groupby(['season','team']).mine.mean(); L['hab']=[hab.get((s,o),6)-hab.get((s,t),6) for s,t,o in zip(L.season,L.team,L.opp)]; L['hf']=L.site.map({'H':1,'A':-1,'N':0}).astype(float)
print('== flag count by site, Mahomes starts: opponent flagged more / Chiefs more / even')
k=L[(L.team=='KC')&(L.qb==M)&(L.season>=2018)]
for po in (False,True):
    for s in 'HAN': d=k[(k.po==po)&(k.site==s)]; print('playoffs' if po else 'regular ',s,(d.all_n>0).sum(),(d.all_n<0).sum(),(d.all_n==0).sum(),'share of untied %.0f%%'%(100*(d.all_n>0).sum()/max(1,(d.all_n!=0).sum())),'mean flags %+.2f'%d.all_n.mean())
R=L[(~L.po)&(L.season>=2018)&(L.site=='H')]; s=R.groupby('team').all_n.agg(lambda x:(x>0).sum()/(x!=0).sum()).sort_values(ascending=False); print('KC home share rank',list(s.index).index('KC')+1,'of 32; league home share %.0f%%'%(100*(R.all_n>0).sum()/(R.all_n!=0).sum()))
# ---- playoffs since 1999, one row per game
q=L[L.po&(L.home==1)].sort_values(['gameday','game_id']).reset_index(drop=True); y=np.sign(q.all_n.values); tie=(y==0).mean(); G=len(q); T=sorted(set(q.team)|set(q.opp)); print('\nplayoff games since 1999',G,'ties %.1f%%'%(100*tie))
m=sm.Logit((L[L.po&(L.all_n!=0)&(L.home==1)&(L.team!='KC')&(L.opp!='KC')].all_n>0).astype(int),L[L.po&(L.all_n!=0)&(L.home==1)&(L.team!='KC')&(L.opp!='KC')][['hf','fav','hab']].astype(float)).fit(disp=0); pr=m.predict(q[['hf','fav','hab']].astype(float)).values
# KC's own regular-season home and road tendencies as an extra shift
kr=k[~k.po&(k.all_n!=0)]; lg=lambda p:np.log(p/(1-p)); ph=(kr[kr.site=='H'].all_n>0).mean(); pa=(kr[kr.site=='A'].all_n>0).mean(); print('Chiefs regular-season share of untied games with the opponent flagged more: home %.2f road %.2f'%(ph,pa))
sched={}
for t in T: i=np.where((q.team==t)|(q.opp==t))[0]; sched[t]=(i,np.where(q.team.values[i]==t,1,-1))
def best(Y,w=21,which=None):
    # Y: sims x games, sign for the home side; returns for each sim the most 'opponent flagged more' games in any run of w for any team
    b=np.zeros(len(Y),int)
    for t in (which or T):
        i,sg=sched[t]
        if len(i)<w: continue
        W=np.cumsum(np.c_[np.zeros(len(Y),int),(Y[:,i]*sg>0)],axis=1); b=np.maximum(b,(W[:,w:]-W[:,:-w]).max(1))
    return b
N=40000
def sim(p): u=rng.random((N,G)); s=np.where(u<p,1,-1); s[rng.random((N,G))<tie]=0; return s
obs=best(y[None,:].astype(int)); print('observed best run by any team',obs)
fair=sim(np.full(G,.5)); print('fair coin, any team, any 21-game run since 1999: 17 or more in %.2f%%'%(100*(best(fair)>=17).mean()))
Y=sim(pr); print('site, spread and habits, any team, any run: %.2f%%'%(100*(best(Y)>=17).mean()))
i,sg=sched['KC']; kk=[j for j in i if q.season[j]>=2018]; sk=np.where(q.team.values[kk]=='KC',1,-1)
def one(P,lab): # keep the one tie that happened
    pk=np.where(sk>0,P[kk],1-P[kk]); nt=y[kk]!=0; w=(rng.random((400000,nt.sum()))<pk[nt]).sum(1); print('%-60s expected %.1f of %d, 17+ in %.2f%%'%(lab,pk[nt].sum(),nt.sum(),100*(w>=17).mean()))
one(np.full(G,.5),'Chiefs alone, fair coin'); one(pr,'Chiefs alone, site, spread and habits')
own=pr.copy(); 
for j,sj in zip(kk,sk):
    st=q.hf[j]*sj; pp={1:ph,-1:pa,0:(ph+pa)/2}[int(st)]; own[j]=pp if sj>0 else 1-pp
one(own,'Chiefs alone, their own regular-season home and road rates')
# ---- leave one out
print('\n== leave one out, playoffs (points per game)'); v=k[k.po].sort_values('gameday'); x=v.all_v.values; loo=(x.sum()-x)/(len(x)-1); print('mean %.2f; leaving one game out: %.2f to %.2f'%(x.mean(),loo.min(),loo.max())); 
D=L[L.season>=2018]
for s in range(2018,2025):
    P=D[D.po&(D.season!=s)].groupby('team').all_v.agg(['mean','size']); P=P[P['size']>=5]['mean']; r=D[~D.po&(D.season!=s)].groupby('team').all_v.mean(); w=v[v.season!=s]; print('without',s,'playoffs %+.2f rank %d of %d, opponents flagged more %d of %d | regular %+.2f rank %d'%(P['KC'],(P>P['KC']).sum()+1,len(P),(w.all_n>0).sum(),len(w),r['KC'],(r>r['KC']).sum()+1))
r=D[(~D.po)&(D.site!='N')]; print('home-road gap leaving a season out:',{s:(lambda t:(round(t.H['KC']-t.A['KC'],2),int(((t.H-t.A)>(t.H['KC']-t.A['KC'])).sum()+1)))(r[r.season!=s].pivot_table(index='team',columns='site',values='all_v',aggfunc='mean')) for s in range(2018,2027)})
