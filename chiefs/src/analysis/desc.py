import pandas as pd, numpy as np
L=pd.read_pickle('teamgames.pkl'); f=pd.read_pickle('flags.pkl'); a=f[f.acc].copy(); M='00-0033873'; s=pd.read_parquet('raw/games.parquet')
k=L[(L.team=='KC')&(L.qb==M)&(L.season>=2018)]
for lab,d in (('all',k),('regular',k[~k.po.astype(bool)]),('playoffs',k[k.po.astype(bool)])): print(lab,len(d),'per game: flags %+.2f yards %+.1f points %+.2f | totals: flags %+d yards %+d points %+.0f wins %+.1f late one-score wins %+.1f'%(d.all_n.mean(),d.all_y.mean(),d.all_v.mean(),d.all_n.sum(),d.all_y.sum(),d.all_v.sum(),d.all_w.sum(),d.clutch_w.sum()))
g=set(k.game_id); x=a[a.game_id.astype(str).isin(g)].copy(); x['kw']=np.where(x.ben=='KC',x.wval,-x.wval); x['kv']=np.where(x.ben=='KC',x.val,-x.val); x['po']=x.season_type.astype(str)=='POST'
print('flags',len(x),'helped KC',(x.kv>0).sum(),'hurt',(x.kv<0).sum()); o=x.reindex(x.kw.abs().sort_values(ascending=False).index)
for n in (10,20,30,50,100): h=o.head(n); print('top',n,'helped',(h.kw>0).sum(),'hurt',(h.kw<0).sum(),'net wins %+.2f'%h.kw.sum(),'| playoffs only among them: helped',((h.kw>0)&h.po).sum(),'hurt',((h.kw<0)&h.po).sum())
y=x[x.po&(x.pt!='KC')&(x.pt==x.defteam.astype(str))]; print('playoff flags on opponents defense',len(y)); print(y.penalty_type.astype(str).value_counts().to_string()); b=a[(a.season>=2018)&(a.season_type.astype(str)=='POST')&(a.pt==a.defteam.astype(str))&~a.game_id.astype(str).isin(g)]; print('other playoff teams share', (b.penalty_type.astype(str).value_counts(normalize=True).head(10).round(2)).to_dict(),'KC opp share',y.penalty_type.astype(str).value_counts(normalize=True).head(10).round(2).to_dict())
db=pd.read_pickle('plays.pkl'); db=db[(db.season>=2018)&(db['pass']==1)]; db['po']=db.season_type.astype(str)=='POST'; n=db.groupby(['game_id','posteam','po'],observed=True).size().reset_index(name='n'); print('dropbacks per game playoffs KC %.1f others %.1f | regular KC %.1f others %.1f'%(n[(n.posteam=='KC')&n.po].n.mean(),n[(n.posteam!='KC')&n.po].n.mean(),n[(n.posteam=='KC')&~n.po].n.mean(),n[(n.posteam!='KC')&~n.po].n.mean()))
pl=o[o.po].head(12)
for r in pl.itertuples(): print(f"{r.game_id} Q{int(r.qtr)} {r.time} {r.pt} {r.penalty_type} KC {r.kw:+.2f} {r.kv:+.1f} | {r.desc[:170]}")
sb=x[(x.game_id=='2022_22_KC_PHI')]; print('--- SB LVII'); 
for r in sb.reindex(sb.kw.abs().sort_values(ascending=False).index).head(4).itertuples(): print(f"Q{int(r.qtr)} {r.time} {r.pt} {r.penalty_type} KC {r.kw:+.2f} {r.kv:+.1f} | {r.desc[:200]}")
yr=k.groupby('season')[['all_v','all_w']].agg(['sum']).round(2); print(yr.to_string())
r=L[(L.season>=2018)].groupby(['season','team']).all_v.mean().reset_index(); r['rk']=r.groupby('season').all_v.rank(ascending=False); print('KC rank by season (all games)',r[r.team=='KC'].set_index('season')[['all_v','rk']].round(2).T.to_string())
r=L[~L.po.astype(bool)].groupby(['season','team']).all_v.mean().reset_index(); r['rk']=r.groupby('season').all_v.rank(ascending=False); print('KC regular-season rank by season',r[(r.team=='KC')].set_index('season').rk.astype(int).to_dict())
