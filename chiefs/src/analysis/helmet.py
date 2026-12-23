# Same player, different helmet: flags per 1,000 snaps with a team vs. with every other team, for players who did both.
import pandas as pd, numpy as np
rng=np.random.default_rng(3); NT={'OAK':'LV','SD':'LAC','STL':'LA','LAR':'LA','JAC':'JAX'}
s=pd.concat([pd.read_parquet(f'raw/snap_counts_{y}.parquet') for y in range(2012,2027)]); pl=pd.read_parquet('raw/players.parquet')[['pfr_id','gsis_id']].dropna()
s=s.merge(pl,left_on='pfr_player_id',right_on='pfr_id'); s['team']=s.team.replace(NT); s['sn']=s.offense_snaps.fillna(0)+s.defense_snaps.fillna(0)
S=s.groupby(['gsis_id','season','team']).agg(sn=('sn','sum'),pos=('position','first'),pl=('player','first')).reset_index(); S=S[S.sn>0]
f=pd.read_pickle('flags.pkl'); f=f[f.season>=s.season.min()]; p=pd.read_pickle('plays.pkl'); p=p[(p.season>=s.season.min())&(p.penalty==1)&p.penalty_player_id.notna()]
# snap counts are offense and defense, so leave out kicking-game fouls
p=p[~p.play_type.astype(str).isin(['punt','kickoff','field_goal','extra_point'])&~p.desc.str.contains(' punts | kicks |field goal|extra point',regex=True)]
p['t']=p.penalty_team.astype(str).replace(NT); p['wv']=1
F=p.groupby(['penalty_player_id','season','t']).size().rename('fl').reset_index().rename(columns={'penalty_player_id':'gsis_id','t':'team'})
S=S.merge(F,how='left').fillna({'fl':0})
# expected flags from league rate for that position and season (rules and emphasis change)
S['g']=S.pos.replace({'T':'OL','G':'OL','C':'OL','OT':'OL','OG':'OL','LT':'OL','RT':'OL','CB':'DB','S':'DB','FS':'DB','SS':'DB','DB':'DB','DE':'DL','DT':'DL','NT':'DL','OLB':'LB','ILB':'LB','MLB':'LB','LB':'LB','EDGE':'DL','WR':'WR','TE':'TE','RB':'RB','FB':'RB','HB':'RB','QB':'QB'})
r=S.groupby(['season','g'])[['fl','sn']].sum(); r=(r.fl/r.sn).to_dict(); S['ex']=[r[(a,b)]*c for a,b,c in zip(S.season,S.g,S.sn)]
def one(team,mn=200):
    a=S[S.team==team].groupby('gsis_id')[['fl','sn','ex']].sum(); b=S[S.team!=team].groupby('gsis_id')[['fl','sn','ex']].sum(); j=a.join(b,lsuffix='_a',rsuffix='_b',how='inner'); j=j[(j.sn_a>=mn)&(j.sn_b>=mn)]
    # each player's own rate elsewhere (relative to position norm) predicts his flags here, shrunk toward the norm
    k=8.0; rel=(j.fl_b+k)/(j.ex_b+k); j['pred']=j.ex_a*rel; return j
R={}
for t in sorted(S.team.unique()):
    j=one(t); R[t]=(len(j),j.sn_a.sum(),j.fl_a.sum(),j.pred.sum(),1000*j.fl_a.sum()/j.sn_a.sum(),1000*j.pred.sum()/j.sn_a.sum(),1000*j.fl_b.sum()/j.sn_b.sum())
d=pd.DataFrame(R,index=['players','snaps','flags','pred','rate','pred_rate','elsewhere']).T; d['ratio']=d['flags']/d['pred']; d=d.sort_values('ratio'); print(d.round(2).to_string())
j=one('KC'); B=np.array([ (lambda i:j.fl_a.values[i].sum()/j.pred.values[i].sum())(rng.integers(0,len(j),len(j))) for _ in range(10000)]); print('KC ratio %.3f, 95%% by resampling players %.3f to %.3f'%(j.fl_a.sum()/j.pred.sum(),*np.quantile(B,[.025,.975])),'rank (fewest flags first)',list(d.index).index('KC')+1)
for era,q in (('2018 on',S[S.season>=2018]),('2013-17',S[S.season<2018])):
    a=q[q.team=='KC'].groupby('gsis_id')[['fl','sn','ex']].sum(); b=S[S.team!='KC'].groupby('gsis_id')[['fl','sn','ex']].sum(); z=a.join(b,lsuffix='_a',rsuffix='_b',how='inner'); z=z[(z.sn_a>=200)&(z.sn_b>=200)]; pr=(z.ex_a*(z.fl_b+8)/(z.ex_b+8)).sum(); print(era,'players',len(z),'flags',int(z.fl_a.sum()),'predicted %.0f'%pr,'ratio %.2f'%(z.fl_a.sum()/pr),'rate as Chief %.2f elsewhere %.2f per 1000'%(1000*z.fl_a.sum()/z.sn_a.sum(),1000*z.fl_b.sum()/z.sn_b.sum()))
nm=S.groupby('gsis_id').pl.first(); j['n']=nm; print(j.sort_values('sn_a',ascending=False).head(22)[['n','sn_a','fl_a','pred','sn_b','fl_b']].round(1).to_string(index=False))
# luck: spread of ratios across the 32 teams vs Poisson
ex=d.pred.values; sim=rng.poisson(ex,(10000,32))/ex; k=list(d.index).index('KC'); act=d.ratio['KC']; zc=(act-1)*np.sqrt(ex[k]); zs=(sim-1)*np.sqrt(ex); print('as few flags as this by luck: this team %.1f%%, any team %.1f%%'%(100*(sim[:,k]<=act).mean(),100*(zs.min(1)<=zc).mean()),'| as many: this team %.1f%%, any %.1f%%'%(100*(sim[:,k]>=act).mean(),100*(zs.max(1)>=zc).mean()))
