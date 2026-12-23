# Expected flag value from game situation (play level) and playing style / opponent discipline (team-game level).
# Each team is judged by models that never saw its games.
import pandas as pd, numpy as np, lightgbm as lgb, time
t0=time.time(); NT={'OAK':'LV','SD':'LAC','STL':'LA'}
p=pd.read_pickle('plays.pkl'); f=pd.read_pickle('flags.pkl'); p=p[p.season>=2018]; f=f[(f.season>=2018)&f.acc]
f=f.assign(k=f.game_id.astype(str)+'_'+f.play_id.astype(int).astype(str)); p=p.assign(k=p.game_id.astype(str)+'_'+p.play_id.astype(int).astype(str))
vo=pd.Series(np.where(f.ben.astype(str)==f.posteam.astype(str),f.val,-f.val),index=f.k); p['vo']=p.k.map(vo[~vo.index.duplicated()]).fillna(0.0)
s=p[p.down.notna()&p.yardline_100.notna()&p.score_differential.notna()&(p.qb_kneel!=1)&(p.qb_spike!=1)].copy()
s['off']=s.posteam.astype(str); s['def']=s.defteam.astype(str); s['hm']=(s.off==s.home_team.astype(str)).astype(int); s['xp']=s.xpass.astype(float)
F=['down','ydstogo','yardline_100','qtr','half_seconds_remaining','score_differential','hm','season','xp']
X=s[F].astype('float32'); y=s.vo.values; teams=sorted(set(s.off)); print('snaps',len(s),'teams',len(teams))
par=dict(objective='regression_l2',learning_rate=0.05,num_leaves=31,min_data_in_leaf=800,num_threads=2,verbose=-1,feature_fraction=.9,lambda_l2=20)
gd={g:i for i,g in enumerate(s.game_id.astype(str).unique())}; fold=s.game_id.astype(str).map(gd).values%5
def model(mask): return lgb.train(par,lgb.Dataset(X[mask],y[mask]),150)
kc=(s.off=='KC')|(s['def']=='KC')
# others: 5-fold by game, never trained on the game being judged; KC: trained on the other 31 teams only
s['ex']=0.0
for k in range(5):
    m=model((fold!=k)&~kc.values); te=(fold==k)&~kc.values; s.loc[te,'ex']=m.predict(X[te])
mk=model(~kc.values); s.loc[kc,'ex']=mk.predict(X[kc]); print('mean actual %.4f expected %.4f per snap'%(y.mean(),s.ex.mean()),round(time.time()-t0),'s')
g=s.groupby(['game_id','off'],observed=True).agg(ex=('ex','sum'),n=('ex','size')).reset_index(); g['game_id']=g.game_id.astype(str)
L=pd.read_pickle('teamgames.pkl'); L=L[L.season>=2018].copy()
e=g.set_index(['game_id','off']).ex; L['ex_sit']=[e.get((a,b),0)-e.get((a,c),0) for a,b,c in zip(L.game_id,L.team,L.opp)]
# style, by team-season
v=p[(p['pass']==1)|(p['rush']==1)].copy(); v['off']=v.posteam.astype(str)
st=pd.DataFrame({'adot':v[v.air_yards.notna()].groupby(['season','off']).air_yards.mean(),'proe':(v['pass']-v.xpass).groupby([v.season,v.off]).mean(),'scr':v[v['pass']==1].groupby(['season','off']).qb_scramble.mean()})
n=pd.read_parquet('raw/ngs_passing.parquet'); n=n[(n.season>=2018)&(n.week>0)]; n['t']=n.team_abbr.replace({**NT,'LAR':'LA','JAC':'JAX'}); 
st['ttt']=n.groupby(['season','t']).apply(lambda d:np.average(d.avg_time_to_throw,weights=d.attempts),include_groups=False).rename_axis(['season','off'])
print(st.isna().sum().to_dict()); st=(st-st.groupby(level=0).transform('mean')); Z=st/st.std(); 
for c in Z: 
    L['s_'+c]=[Z[c].get((a,b),0) for a,b in zip(L.season,L.team)]; L['o_'+c]=[Z[c].get((a,b),0) for a,b in zip(L.season,L.opp)]; L['d_'+c]=L['s_'+c].fillna(0)-L['o_'+c].fillna(0)
L['r0']=L.all_v-L.ex_sit
# opponent discipline: what the opponent's other games that season were worth to its opponents
tot=L.groupby(['season','team']).r0.agg(['sum','size']); m=[(-(tot.loc[(a,o),'sum']-r_o)/(tot.loc[(a,o),'size']-1)) for a,o,r_o in zip(L.season,L.opp,-L.r0)]; L['opp_und']=m
V=['home','opp_und']+[c for c in L if c.startswith('d_')]
def resid(team):
    tr=(L.team!=team)&(L.opp!=team); A=np.c_[np.ones(tr.sum()),L.loc[tr,V].astype(float)]; b,*_=np.linalg.lstsq(A,L.loc[tr,'r0'].astype(float),rcond=None)
    te=L.team==team; return b,pd.Series(np.c_[np.ones(te.sum()),L.loc[te,V].astype(float)]@b,index=L.index[te])
L['ex_sty']=0.0
for t in teams:
    b,q=resid(t); L.loc[q.index,'ex_sty']=q
    if t=='KC': print('coefficients (points per game)',dict(zip(['const']+V,b.round(3))))
L['exp_v']=L.ex_sit+L.ex_sty; L['adj_v']=L.all_v-L.exp_v; L.to_pickle('adj.pkl')
r=L.groupby('team')[['all_v','ex_sit','ex_sty','adj_v']].mean().sort_values('adj_v',ascending=False); print(r.round(2).to_string())
k=L[(L.team=='KC')]; print(k.groupby('po')[['all_v','ex_sit','ex_sty','adj_v']].mean().round(2).to_string()); print(st.xs('KC',level='off').round(3).to_string())
