# 10,000 fair leagues: in each, a coin flip decides which side every real game's flag margin went to.
import pandas as pd, numpy as np
rng=np.random.default_rng(20261222); N=10000
L=pd.read_pickle('adj.pkl'); L=L.sort_values(['game_id','home'],ascending=[True,False]).reset_index(drop=True)
h=L[L.home==1].reset_index(drop=True); w=L[L.home==0].reset_index(drop=True); assert (h.game_id==w.game_id).all()
teams=sorted(L.team.unique()); T=len(teams); ti={t:i for i,t in enumerate(teams)}; G=len(h)
A=np.zeros((G,T),dtype='float32'); A[np.arange(G),h.team.map(ti)]=1; A[np.arange(G),w.team.map(ti)]=-1
S=rng.choice(np.array([-1,1],dtype='float32'),size=(N,G))
adjg=((h.adj_v-w.adj_v)/2).values # symmetric game residual
def test(name,r,mask,minn=5,show=True):
    r=np.where(mask,r,0.0).astype('float32'); n=(np.abs(A)*mask.values[:,None]).sum(0); ok=n>=minn
    act=(r@A)/np.where(ok,n,1); se=np.sqrt((r[:,None]**2*np.abs(A)).sum(0))/np.where(ok,n,1); z=np.where(ok,act/np.where(se>0,se,1),-9)
    sim=((S*r)@A)/np.where(ok,n,1); zs=np.where(ok,sim/np.where(se>0,se,1),-9); k=ti['KC']
    one=(zs[:,k]>=z[k]).mean(); fam=(zs.max(1)>=z[k]).mean(); low=(zs[:,k]<=z[k]).mean(); zmin=np.where(ok,zs,9).min(1); famlow=(zmin<=z[k]).mean()
    rk=int((act[ok]>act[k]).sum()+1)
    if show: print(f"{name:34s} KC {act[k]:+.3f} per game (n={int(n[k])}) rank {rk}/{ok.sum()} z={z[k]:+.2f} | as favored by luck: this team {100*one:.1f}%, any team {100*fam:.1f}% | as punished: this team {100*low:.1f}%, any team {100*famlow:.1f}% | 95% band ±{1.96*se[k]:.2f}")
    return dict(name=name,act=act,z=z,se=se,ok=ok,zs=zs,n=n)
al=pd.Series(True,index=h.index); reg=~h.po; po=h.po.astype(bool)
R=[]
for nm,m in (('all games',al),('regular season',reg),('playoffs',po)):
    R.append(test('points, raw, '+nm,h.all_v.values,m)); R.append(test('points, style-adjusted, '+nm,adjg,m)); test('yards, '+nm,h.all_y.values,m); test('flags, '+nm,h.all_n.values,m); R.append(test('win prob, '+nm,h.all_w.values,m))
    test('late one-score points, '+nm,h.clutch_v.values,m); test('late one-score win prob, '+nm,h.clutch_w.values,m); test('last 5 min one-score WP, '+nm,h.late_w.values,m); test('3rd/4th down points, '+nm,h.d34_v.values,m); test('judgment calls points, '+nm,h.jud_v.values,m)
# playoff-minus-regular gap
def gap(r):
    a=(np.where(po,r,0).astype('float32')@A); b=(np.where(reg,r,0).astype('float32')@A); na=(np.abs(A)*po.values[:,None]).sum(0); nb=(np.abs(A)*reg.values[:,None]).sum(0); ok=na>=5
    d=np.where(ok,a/np.where(na>0,na,1)-b/nb,np.nan); sa=(S*np.where(po,r,0).astype('float32'))@A; sb=(S*np.where(reg,r,0).astype('float32'))@A; ds=np.where(ok,sa/np.where(na>0,na,1)-sb/nb,np.nan)
    sd=np.nanstd(ds,axis=0); k=ti['KC']; zz=d/sd; zs=ds/sd; print('playoff minus regular-season gap KC %+.2f points, z=%.2f, this team %.1f%%, any team %.1f%%'%(d[k],zz[k],100*(zs[:,k]>=zz[k]).mean(),100*(np.nanmax(zs,1)>=zz[k]).mean()), 'rank',int(np.nansum(d>d[k])+1),'/',ok.sum())
gap(h.all_v.values.astype('float32')); gap(adjg.astype('float32'))
print('spread of real team averages vs luck (raw points, all games): actual SD %.2f, fair-league SD %.2f'%(R[0]['act'].std(),((S*h.all_v.values.astype('float32'))@A/R[0]['n']).std(1).mean()))
