# How much of the regular-season-to-playoff reversal is home field?
import pandas as pd, numpy as np
rng=np.random.default_rng(11); M='00-0033873'
L=pd.read_pickle('teamgames.pkl'); L['po']=L.po.astype(bool)
G=pd.read_parquet('raw/games.parquet')[['game_id','gameday','weekday','gametime','spread_line','location','stadium']]; L=L.merge(G,on='game_id',how='left')
L['site']=np.where(L.location=='Neutral','N',np.where(L.home==1,'H','A')); L['fav']=np.where(L.home==1,L.spread_line,-L.spread_line); L.to_pickle('site.pkl')
D=L[L.season>=2018]; k=D[(D.team=='KC')&(D.qb==M)]
def ci(v,B=20000): v=np.asarray(v,float); b=rng.choice(v,(B,len(v))).mean(1); return np.quantile(b,[.025,.975])
print('== Mahomes starts: points per game from flags, by site')
for po in (False,True):
    for s in 'HAN':
        v=k[(k.po==po)&(k.site==s)].all_v
        if len(v): c=ci(v); print('%-8s %s n=%3d mean %+.2f  95%% CI %+.2f to %+.2f  helped %d hurt %d'%('playoffs' if po else 'regular',s,len(v),v.mean(),*c,(v>0).sum(),(v<0).sum()))
    v=k[k.po==po].all_v; c=ci(v); print('%-8s all n=%3d mean %+.2f  95%% CI %+.2f to %+.2f'%('playoffs' if po else 'regular',len(v),v.mean(),*c))
d=k[k.po].all_v.mean()-k[~k.po].all_v.mean(); b=rng.choice(k[k.po].all_v.values,(20000,21)).mean(1)-rng.choice(k[~k.po].all_v.values,(20000,139)).mean(1); print('swing %+.2f, 95%% CI %+.2f to %+.2f'%(d,*np.quantile(b,[.025,.975])))
print('\n== KC games by site among all 32 teams, regular season since 2018')
R=D[~D.po]; t=R[R.site!='N'].pivot_table(index='team',columns='site',values='all_v',aggfunc='mean'); t['split']=t.H-t.A; print('league home %+.2f away %+.2f'%(R[R.site=='H'].all_v.mean(),R[R.site=='A'].all_v.mean()))
for c in ('H','A','split'): o=t[c].sort_values(ascending=False); print(c,'KC %+.2f rank %d of 32 | top %s | bottom %s'%(t.loc['KC',c],list(o.index).index('KC')+1,', '.join(f'{i} {x:+.2f}' for i,x in o.head(4).items()),', '.join(f'{i} {x:+.2f}' for i,x in o.tail(4).items())))
for c in ('all_n','all_y'): u=R[R.site!='N'].pivot_table(index='team',columns='site',values=c,aggfunc='mean'); u['split']=u.H-u.A; print(c,{x:(round(u.loc['KC',x],2),int((u[x]>u.loc['KC',x]).sum()+1)) for x in ('H','A','split')},'league split',round(u.split.mean(),2))
# is a split that big more than luck? shuffle home/away labels within team
z=[]; 
for tm,g in R[R.site!='N'].groupby('team'):
    v=g.all_v.values; h=(g.site=='H').values; a=v[h].mean()-v[~h].mean(); se=np.sqrt(v[h].var(ddof=1)/h.sum()+v[~h].var(ddof=1)/(~h).sum()); z.append((tm,a,se,(a-.6)/se))
z=pd.DataFrame(z,columns=['team','split','se','z']).sort_values('z',ascending=False); print(z.head(3).round(2).to_string(index=False)); print('KC split z vs league split of 0.6: %.2f; chance any of 32 teams is that high by luck %.1f%%'%(z.set_index('team').z['KC'],100*(rng.standard_normal((200000,32)).max(1)>=z.set_index('team').z['KC']).mean()))
print('\n== how much of the swing is where they played')
r=k[~k.po]; q=k[k.po]; m=r.groupby('site').all_v.mean(); w=q.site.value_counts(normalize=True); w0=r.site.value_counts(normalize=True); print('site mix: regular',w0.round(2).to_dict(),'playoffs',q.site.value_counts().to_dict())
for nm,nv in (('neutral = average of home and away',(m.H+m.A)/2),('neutral = the 3 real neutral games',m.N)):
    e=w.get('H',0)*m.H+w.get('A',0)*m.A+w.get('N',0)*nv; print('%s: regular-season rates in the playoff locations give %+.2f a game, so location explains %.2f of %.2f (%.0f%%)'%(nm,e,e-r.all_v.mean(),d,100*(e-r.all_v.mean())/d))
    B=[]; 
    for _ in range(4000):
        a=r.sample(len(r),replace=True,random_state=int(rng.integers(1e9))); p=q.sample(len(q),replace=True,random_state=int(rng.integers(1e9))); mm=a.groupby('site').all_v.mean(); n2=(mm.H+mm.A)/2; ww=p.site.value_counts(normalize=True); ex=ww.get('H',0)*mm.H+ww.get('A',0)*mm.A+ww.get('N',0)*n2; B.append((p.all_v.mean()-ex,ex-a.all_v.mean()))
    B=np.array(B); print('   left over after location %+.2f, 95%% CI %+.2f to %+.2f'%(q.all_v.mean()-e,*np.quantile(B[:,0],[.025,.975])))
    break
# league location effect alone
hl=(R[R.site=='H'].all_v.mean()-R[R.site=='A'].all_v.mean())/2; print('with the league-average home effect (%+.2f per side): location explains %.2f'%(hl,hl*(w.get('H',0)-w.get('A',0))-hl*(w0.get('H',0)-w0.get('A',0))))
print('\n== playoff games'); print(q[['gameday','opp','site','fav','all_n','all_y','all_v']].round(1).to_string(index=False))
