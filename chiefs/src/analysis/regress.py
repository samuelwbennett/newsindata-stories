# League-wide regression: does the Chiefs' playoff edge survive location, opponents, strength, situation, style and referee?
import pandas as pd, numpy as np, statsmodels.api as sm
rng=np.random.default_rng(21); L=pd.read_pickle('site.pkl'); A=pd.read_pickle('adj.pkl')[['game_id','team','ex_sit','opp_und']+[c for c in pd.read_pickle('adj.pkl').columns if c.startswith('d_')]]
L=L[L.season>=2018].merge(A,on=['game_id','team'],how='left'); h=L[L.home==1].reset_index(drop=True); teams=sorted(L.team.unique()); n=len(h); print('games',n,'playoff',int(h.po.sum()))
# snaps run by each side, for play volume
p=pd.read_pickle('plays.pkl'); p=p[(p.season>=2018)&((p['pass']==1)|(p['rush']==1))]; sn=p.groupby([p.game_id.astype(str),p.posteam.astype(str)]).size(); h['dsn']=[sn.get((g,o),0)-sn.get((g,t),0) for g,t,o in zip(h.game_id.astype(str),h.team,h.opp)] # opponent snaps minus own
h['real']=(h.location!='Neutral').astype(float); y=h.all_v.astype(float).values; sgn=lambda t:(h.team==t).astype(float).values-(h.opp==t).astype(float).values
T=pd.DataFrame({'t_'+t:sgn(t) for t in teams if t!='NYG'}); po=h.po.astype(float).values
base=pd.DataFrame({'home':h.real}); yr=pd.get_dummies(h.season,prefix='hs',dtype=float).mul(h.real,axis=0).iloc[:,1:]
cov=pd.DataFrame({'spread':h.fav,'habit':h.opp_und,'snaps':h.dsn}); sit=pd.DataFrame({'situation':h.ex_sit}); sty=h[[c for c in h if c.startswith('d_')]].astype(float)
rf=pd.get_dummies(h.referee.astype(str),prefix='ref',dtype=float); rf=rf.loc[:,rf.sum()>=40].mul(h.real,axis=0)
def loc(ts): return pd.DataFrame({'loc_'+t:(h.team==t).astype(float).values*h.real+(h.opp==t).astype(float).values*h.real for t in ts}) # extra home tilt when this team is at home, and extra road penalty when away: same sign on the home-minus-away scale
def fit(X,lab,kc='KC'):
    X=X.assign(kpo=sgn(kc)*po,allpo=po*h.real); r=sm.OLS(y,sm.add_constant(X.astype(float)*1.0,has_constant='skip') if False else X.astype(float)).fit(cov_type='HC3'); c=r.conf_int().loc['kpo']; 
    if lab: print('%-74s %+.2f  95%% CI %+.2f to %+.2f  p=%.3f'%(lab,r.params['kpo'],c[0],c[1],r.pvalues['kpo'])); 
    return r
print('\nChiefs x playoffs: extra points a game in the playoffs, compared with the Chiefs in the regular season')
X0=T[['t_KC']]; fit(X0,'0. No adjustment (all other teams treated as average)')
X1=pd.concat([base,T],axis=1); fit(X1,'1. League home field and every opponent')
X2=pd.concat([X1,cov,sit,sty,yr],axis=1); fit(X2,'2. + point spread, habits, snaps, game situation, style, season')
X3=pd.concat([X2,rf],axis=1); fit(X3,'3. + referee')
X4=pd.concat([X1,loc(['KC'])],axis=1); r4=fit(X4,'4. Model 1 + the Chiefs’ own home-road gap'); print('     the Chiefs’ extra home-road gap: %+.2f per side (p=%.4f)'%(r4.params['loc_KC'],r4.pvalues['loc_KC']))
X5=pd.concat([X3,loc(['KC'])],axis=1); r5=fit(X5,'5. Everything + the Chiefs’ own home-road gap'); print("     gap in model 5: %+.2f per side, p=%.4f"%(r5.params["loc_KC"],r5.pvalues["loc_KC"]))
X6=pd.concat([X1,loc(teams)],axis=1).drop(columns='home'); fit(X6,'6. Model 1 + every team’s own home-road gap')
# the same question for every team with 5+ playoff games
np_=L[L.po].groupby('team').size(); ts=np_[np_>=5].index; rows=[]
for t in ts:
    a=fit(X1,None,t); b=fit(pd.concat([X1,loc([t])],axis=1),None,t); rows.append((t,int(np_[t]),a.params['kpo'],a.params['kpo']/a.bse['kpo'],b.params['kpo'],b.params['kpo']/b.bse['kpo'],b.params['loc_'+t]*2,b.pvalues['loc_'+t]))
q=pd.DataFrame(rows,columns=['team','games','po_extra','z1','po_extra_loc','z4','own_gap','p_gap']).sort_values('z1',ascending=False); print('\nplayoff extra for each playoff team (model 1, then with its own home-road gap)'); print(q.round(2).to_string(index=False))
# family-wise: how often would some team reach the Chiefs' z if signs were random residuals?
def fam(X,zobs,B=1500):
    M=X.astype(float).values; keep=[]; Z=[]
    for t in ts: 
        V=np.c_[M,(sgn(t)*po)[:,None]]; V=V[:,np.r_[np.any(V!=0,axis=0)].astype(bool)] if False else V; P=np.linalg.pinv(V); Z.append((V,P))
    b,*_=np.linalg.lstsq(M,y,rcond=None); e=y-M@b; hit=0; 
    for _ in range(B):
        ys=M@b+e*rng.choice([-1,1],n); m=-9
        for V,P in Z:
            c=P@ys; u=ys-V@c; se=np.sqrt(((P[-1]*u)**2).sum()); m=max(m,c[-1]/se)
        hit+=m>=zobs
    return hit/B
z1=q.set_index('team').z1['KC']; print('\nchance any of %d teams looks this playoff-favored by luck, model 1: %.0f%%'%(len(ts),100*fam(X1,z1)))
z4=q.set_index('team').z4['KC']; print('same, model 4: %.0f%%'%(100*fam(X4,z4)))
# gap test across all 32 teams
gz=[]
for t in teams: r=sm.OLS(y,pd.concat([X1,loc([t])],axis=1).astype(float)).fit(cov_type='HC3'); gz.append((t,2*r.params['loc_'+t],r.params['loc_'+t]/r.bse['loc_'+t],r.pvalues['loc_'+t]))
g=pd.DataFrame(gz,columns=['team','extra_gap','z','p']).sort_values('z',ascending=False); print('\nextra home-road gap beyond the league, all games since 2018, top and bottom'); print(pd.concat([g.head(4),g.tail(3)]).round(3).to_string(index=False)); print('chance the widest of 32 is this wide by luck %.1f%%'%(100*(rng.standard_normal((400000,32)).max(1)>=g.z.max()).mean()), '| two-sided %.1f%%'%(100*(np.abs(rng.standard_normal((400000,32))).max(1)>=g.z.max()).mean()))
