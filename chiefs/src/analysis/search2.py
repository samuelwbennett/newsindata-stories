# Do searches for "chiefs refs" still follow helpful flags after playoffs, prime time, closeness, result and season are allowed for?
import pandas as pd, numpy as np, statsmodels.api as sm
rng=np.random.default_rng(55); w=pd.read_csv('data/trends_week.csv',index_col=0,parse_dates=True).iloc[:,0]
L=pd.read_pickle('site.pkl'); L['po']=L.po.astype(bool); G=pd.read_parquet('raw/games.parquet')[['game_id','result']]; k=L[(L.team=='KC')].merge(G,on='game_id'); k['d']=pd.to_datetime(k.gameday); k=k[(k.d>='2022-08-01')&k.result.notna()].copy()
k['m']=np.where(k.home==1,k.result,-k.result); hr=k.gametime.str[:2].astype(float); k['prime']=((hr>=19)|k.weekday.isin(['Thursday','Friday','Saturday'])|(k.weekday=='Monday')).astype(float); k['late']=((k.weekday=='Sunday')&hr.between(16,18.9)).astype(float); k['close']=(k.m.abs()<=8).astype(float); k['win']=(k.m>0).astype(float)
k['wk']=k.d-pd.to_timedelta((k.d.dt.dayofweek+1)%7,unit='D'); k['s']=k.wk.map(w); two=k.groupby('wk').size(); print('games',len(k),'weeks',k.wk.nunique(),'weeks with two games',int((two>1).sum()))
q=k.groupby('wk').agg(s=('s','first'),v=('all_v','sum'),po=('po','max'),prime=('prime','max'),late=('late','max'),close=('close','max'),win=('win','min'),season=('season','first'),n=('m','size'),home=('home','mean')).reset_index(); q['ls']=np.log1p(q.s); q['po']=q.po.astype(float)
def fit(cols,lab,x=q,term='v'):
    X=sm.add_constant(pd.concat([x[[term]+cols],pd.get_dummies(x.season,prefix='s',dtype=float).iloc[:,1:]] if 'season' in lab else [x[[term]+cols]],axis=1).astype(float)); r=sm.OLS(x.ls,X).fit(cov_type='HC3'); c=r.conf_int().loc[term]; print('%-70s each 5 points to the Chiefs multiplies searches by %.2f (95%% CI %.2f to %.2f) p=%.4f n=%d'%(lab,np.exp(5*r.params[term]),np.exp(5*c[0]),np.exp(5*c[1]),r.pvalues[term],len(x))); return r
fit([],'No controls'); fit(['po'],'+ playoffs'); r=fit(['po','prime','late','close','win','n','home'],'+ playoffs, prime time, late window, close, result, home, season'); print(r.params.round(2).to_dict())
fit(['prime','late','close','win','n','home'],'Regular season only, same controls, season',q[q.po==0])
hi=q[q.v>=5]; lo=q[q.v<=-5]; print('raw means: helped 5+ %d weeks %.1f; hurt 5+ %d weeks %.1f'%(len(hi),hi.s.mean(),len(lo),lo.s.mean())); 
for lab,x in (('regular season',q[q.po==0]),('regular season wins',q[(q.po==0)&(q.win==1)]),('regular season losses',q[(q.po==0)&(q.win==0)]),('regular season close',q[(q.po==0)&(q.close==1)]),('regular season prime time',q[(q.po==0)&(q.prime==1)])): a,b=x[x.v>=5],x[x.v<=-5]; print('  %-28s helped 5+: %d weeks, %.1f | hurt 5+: %d weeks, %.1f'%(lab,len(a),a.s.mean(),len(b),b.s.mean()))
# permutation: shuffle net points within season and playoff status
z=q.copy(); res=sm.OLS(z.ls,sm.add_constant(pd.concat([z[['po','prime','late','close','win','n','home']],pd.get_dummies(z.season,dtype=float).iloc[:,1:]],axis=1).astype(float).rename(columns=str))).fit().resid; obs=np.corrcoef(res,z.v)[0,1]; t=0
for _ in range(20000): t+=np.corrcoef(res,z.groupby(['season','po']).v.transform(lambda s:rng.permutation(s.values)))[0,1]>=obs
print('permutation p=%.4f'%(t/20000))
# asymmetry: do helpful flags matter more than harmful ones?
q['up']=q.v.clip(lower=0); q['dn']=(-q.v).clip(lower=0); X=sm.add_constant(q[['up','dn','po','prime','late','close','win','n','home']].astype(float)); r=sm.OLS(q.ls,X).fit(cov_type='HC3'); print('per 5 points: helpful x%.2f (p=%.3f), harmful x%.2f (p=%.3f)'%(np.exp(5*r.params.up),r.pvalues.up,np.exp(5*r.params.dn),r.pvalues.dn))
