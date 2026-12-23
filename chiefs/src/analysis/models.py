# Stand-ins for nflverse's expected-points and win-probability models, so a flag can be priced against the play it changed.
import pandas as pd, numpy as np, lightgbm as lgb, time
p=pd.read_pickle('plays.pkl'); t0=time.time()
o=p[p.kickoff_attempt==1].sort_values(['game_id','play_id']).groupby('game_id',observed=True).first()
kick=o.defteam.astype(str) # nflverse lists the receiving team as posteam on kickoffs, so defteam kicked off
p['kick1']=p.game_id.map(kick).astype(str)
p['r2h']=((p.qtr<=2)&(p.posteam.astype(str)==p.kick1)).astype('int8')
p['home']=(p.posteam.astype(str)==p.home_team.astype(str)).astype('int8')
p['era']=np.select([p.season<=2001,p.season<=2005,p.season<=2013,p.season<=2017],[0,1,2,3],4).astype('int8')
p['dome']=p.roof.astype(str).map({'outdoors':0,'open':0,'dome':1,'closed':2}).fillna(0).astype('int8')
E=['half_seconds_remaining','yardline_100','down','ydstogo','home','dome','era','posteam_timeouts_remaining','defteam_timeouts_remaining','goal_to_go']
W=['score_differential','game_seconds_remaining','half_seconds_remaining','posteam_timeouts_remaining','defteam_timeouts_remaining','down','ydstogo','yardline_100','home','r2h','qtr']
s=p[p.down.notna()&p.ep.notna()&p.wp.notna()&p.yardline_100.notna()&(p.qtr<=4)]
hold=s.game_id.astype(str).str[-1].isin(['A','B'])|(s.season%7==3)
base=dict(objective='regression_l2',learning_rate=0.12,num_leaves=255,min_data_in_leaf=40,num_threads=2,verbose=-1,max_bin=1023,feature_fraction=1.0)
def fit(F,y,rounds):
    tr=lgb.Dataset(s.loc[~hold,F].astype('float32'),s.loc[~hold,y],free_raw_data=True); return lgb.train(base,tr,rounds)
me=fit(E,'ep',500); h=s[hold]; e=me.predict(h[E].astype('float32'))-h.ep; print('EP held-out MAE %.3f, 95th pct %.3f'%(e.abs().mean(),e.abs().quantile(.95)),round(time.time()-t0),'s')
mw=fit(W,'wp',900); e=np.clip(mw.predict(h[W].astype('float32')),0,1)-h.wp; l=h.game_seconds_remaining<300
print('WP held-out MAE %.4f, 95th %.4f | last 5 min MAE %.4f, 95th %.4f'%(e.abs().mean(),e.abs().quantile(.95),e[l].abs().mean(),e[l].abs().quantile(.95)),round(time.time()-t0),'s')
me.save_model('ep.txt'); mw.save_model('wp.txt'); p[['r2h','home','era','dome']].to_pickle('extra.pkl'); print('rows',len(s))
