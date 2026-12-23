# The home-road gap: a stricter luck test, whose flags cause it, and the numbers for the new charts.
import pandas as pd, numpy as np, json
rng=np.random.default_rng(66); L=pd.read_pickle('site.pkl'); L['po']=L.po.astype(bool); D=L[L.season>=2018].copy(); R=D[~D.po]; teams=sorted(R.team.unique())
k=D[D.team=='KC']; n=lambda d:len(d)
def ci(v,B=20000): v=np.asarray(v,float); return [round(float(x),2) for x in np.quantile(rng.choice(v,(B,len(v))).mean(1),[.025,.975])]
out={'kc':{}}
for nm,d in (('reg_home',k[~k.po&(k.site=='H')]),('reg_road',k[~k.po&(k.site=='A')]),('reg_neutral',k[~k.po&(k.site=='N')]),('po_home',k[k.po&(k.site=='H')]),('po_else',k[k.po&(k.site!='H')]),('reg',k[~k.po]),('po',k[k.po]),('all_home',k[k.site=='H']),('all_else',k[k.site!='H'])): out['kc'][nm]=[round(d.all_v.mean(),2),len(d)]+ci(d.all_v); print(nm,out['kc'][nm])
t=R[R.site!='N'].pivot_table(index='team',columns='site',values='all_v',aggfunc='mean'); t['gap']=t.H-t.A
for c,kk in (('H','home'),('A','road'),('gap','gap')): o=t[c].sort_values(ascending=False); out[kk]=[[i,round(float(v),2)] for i,v in o.items()]; print(kk,'KC rank',list(o.index).index('KC')+1,out[kk][:3],out[kk][-3:])
# swing explained by location, team games
m=k[~k.po].groupby('site').all_v.mean(); mid=(m.H+m.A)/2; w={'H':14/21,'A':2/21,'N':5/21}; e=w['H']*m.H+w['A']*m.A+w['N']*mid; r=k[~k.po]; q=k[k.po]; sw=q.all_v.mean()-r.all_v.mean(); B=[]
for _ in range(20000):
    h=rng.choice(r[r.site=='H'].all_v.values,(r.site=='H').sum()).mean(); a=rng.choice(r[r.site=='A'].all_v.values,(r.site=='A').sum()).mean(); p=rng.choice(q.all_v.values,21).mean(); B.append(p-(w['H']*h+w['A']*a+w['N']*(h+a)/2))
print('swing %.2f, regular-season rates at playoff sites %+.2f, explained %.2f (%.0f%%), left %.2f CI %s'%(sw,e,e-r.all_v.mean(),100*(e-r.all_v.mean())/sw,q.all_v.mean()-e,np.quantile(B,[.025,.975]).round(2)))
# stricter luck test for the widest gap among 32 teams: wild sign flips of game residuals after team strength and league home field
h=R[(R.home==1)&(R.site!='N')].reset_index(drop=True); ix={x:i for i,x in enumerate(teams)}; G=len(h); X=np.zeros((G,33)); X[:,32]=1; X[np.arange(G),h.team.map(ix)]=1; X[np.arange(G),h.opp.map(ix)]=-1; y=h.all_v.values.astype(float); X1=np.delete(X,ix['NYG'],1); P1=np.linalg.pinv(X1); fitv=X1@(P1@y); e0=y-fitv
S=np.zeros((G,32)); S[np.arange(G),h.team.map(ix)]=1; S[np.arange(G),h.opp.map(ix)]=1 # extra home tilt when home, extra road penalty when away
SR=S-X1@(P1@S); ss=(SR**2).sum(0)
def z(Y): 
    E=Y-(Y@P1.T)@X1.T; b=(E@SR)/ss; 
    V=np.stack([(( (E-b[:,[j]]*SR[:,j])**2)@(SR[:,j]**2)) for j in range(32)],1); return b,b/np.sqrt(V)*ss
b,zz=z(y[None]); print('KC extra gap %.2f, z=%.2f; next %s'%(2*b[0,ix['KC']],zz[0,ix['KC']],sorted([(round(float(v),2),t) for v,t in zip(zz[0],teams)],reverse=True)[1:3])); hit1=hit2=0; N=0
for _ in range(40):
    Y=fitv+e0*rng.choice([-1,1],(500,G)); _,q1=z(Y); hit1+=(q1.max(1)>=zz[0,ix['KC']]).sum(); hit2+=(np.abs(q1).max(1)>=zz[0,ix['KC']]).sum(); N+=500
print('chance some team of 32 has a gap this wide by luck: %.1f%% (either direction %.1f%%)'%(100*hit1/N,100*hit2/N)); out['gap_luck']=round(100*hit1/N,1); out['gap_luck2']=round(100*hit2/N,1)
# whose flags cause it
f=pd.read_pickle('flags.pkl'); a=f[f.acc.astype(bool)&(f.season>=2018)&(f.season_type.astype(str)=='REG')].copy(); a['g']=a.game_id.astype(str); a['pt']=a.pt.astype(str); a['v']=a.val.astype(float); c=a.groupby(['g','pt']).v.agg(['size','sum']); Z=R[R.site!='N'].copy(); Z['g']=Z.game_id.astype(str)
Z['own']=[c['size'].get((g,t),0) for g,t in zip(Z.g,Z.team)]; Z['opf']=[c['size'].get((g,t),0) for g,t in zip(Z.g,Z.opp)]; Z['ownv']=[-c['sum'].get((g,t),0) for g,t in zip(Z.g,Z.team)]; Z['oppv']=[c['sum'].get((g,t),0) for g,t in zip(Z.g,Z.opp)]
u=Z.groupby(['team','site'])[['own','opf','ownv','oppv']].mean().unstack(); lg=Z[Z.team!='KC'].groupby('site')[['own','opf','ownv','oppv']].mean(); K=u.loc['KC']; print(K.unstack().round(2).to_string()); print('others',lg.round(2).to_string())
g1=K['ownv']['H']-K['ownv']['A']; g2=K['oppv']['H']-K['oppv']['A']; l1=lg.ownv.H-lg.ownv.A; l2=lg.oppv.H-lg.oppv.A; print('gap from own flags %.2f (others %.2f), from opponents’ flags %.2f (others %.2f)'%(g1,l1,g2,l2)); 
for cc,nm in (('own','own flags'),):
    for s in 'HA': o=u[cc][s].sort_values(ascending=False); print(nm,s,'KC %.2f rank %d most'%(o['KC'],list(o.index).index('KC')+1))
a['ty']=a.penalty_type.astype(str); GR={'Coverage':{'Defensive Pass Interference','Defensive Holding','Illegal Contact'},'Offensive holding':{'Offensive Holding'},'Personal fouls':{'Roughing the Passer','Unnecessary Roughness','Face Mask','Horse Collar Tackle','Lowering the Head to Initiate Contact','Taunting','Unsportsmanlike Conduct'},'False starts':{'False Start'}}
out['own']={}
for nm,s in list(GR.items())+[('Everything else',None)]:
    al=set().union(*GR.values()); x=a[a.ty.isin(s) if s else ~a.ty.isin(al)].groupby(['g','pt']).size(); Z['q']=[x.get((g,t),0) for g,t in zip(Z.g,Z.team)]; w1=Z[Z.team=='KC'].groupby('site').q.mean(); w2=Z[Z.team!='KC'].groupby('site').q.mean(); Z['qo']=[x.get((g,t),0) for g,t in zip(Z.g,Z.opp)]; w3=Z[Z.team=='KC'].groupby('site').qo.mean(); w4=Z[Z.team!='KC'].groupby('site').qo.mean(); out['own'][nm]=[round(float(v),2) for v in (w1.H,w1.A,w2.H,w2.A)]; print('%-18s Chiefs own: home %.2f road %.2f | others home %.2f road %.2f || visitors to Arrowhead %.2f, visitors elsewhere %.2f'%(nm,w1.H,w1.A,w2.H,w2.A,w3.H,w4.H))
# overtime check on the picker: era before Mahomes
for lab,x in (('2013-17',L[(~L.po)&L.season.between(2013,2017)&(L.site!='N')]),): tt=x.pivot_table(index='team',columns='site',values='all_v',aggfunc='mean'); gg=(tt.H-tt.A).sort_values(ascending=False); print(lab,'KC gap %.2f rank %d'%(gg['KC'],list(gg.index).index('KC')+1))
json.dump(out,open('data/gap.json','w'))
