import pandas as pd, numpy as np
rng=np.random.default_rng(12); L=pd.read_pickle('teamgames.pkl'); L['po']=L.po.astype(bool); f=pd.read_pickle('flags.pkl'); a=f[f.acc].copy(); a['g']=a.game_id.astype(str); a['pt']=a.pt.astype(str)
G=pd.read_parquet('raw/games.parquet')[['game_id','gameday','spread_line','location']]; c=a.groupby(['g','pt']).size(); L['mine']=[c.get((x,y),0) for x,y in zip(L.game_id,L.team)]; L['theirs']=[c.get((x,y),0) for x,y in zip(L.game_id,L.opp)]; L=L.merge(G,on='game_id'); L['fav']=np.where(L.home==1,L.spread_line,-L.spread_line)
S=L[L.season>=2018]; k=S[(S.team=='KC')]; print('flags per game: KC regular own %.2f drawn %.2f | playoffs own %.2f drawn %.2f | league regular %.2f playoffs %.2f'%(k[~k.po].mine.mean(),k[~k.po].theirs.mean(),k[k.po].mine.mean(),k[k.po].theirs.mean(),S[~S.po].mine.mean(),S[S.po].mine.mean()))
# were these opponents sloppy teams?
rows=[]
for r in k[k.po].itertuples():
    o=S[(S.team==r.opp)&(S.season==r.season)]; reg=o[~o.po].mine.mean(); oth=o[o.po&(o.game_id!=r.game_id)].mine; rows.append((r.gameday,r.opp,r.theirs,reg,oth.mean() if len(oth) else np.nan,len(oth),r.mine,k[(k.season==r.season)&~k.po].mine.mean(),r.fav))
d=pd.DataFrame(rows,columns=['day','opp','flags_vs_KC','reg_avg','other_po_avg','n_other','KC','KC_reg','KC_fav']); print(d.round(1).to_string(index=False)); print(d[['flags_vs_KC','reg_avg','other_po_avg','KC','KC_reg']].mean().round(2).to_dict(), 'other playoff games weighted %.2f'%((d.other_po_avg*d.n_other).sum()/d.n_other.sum()))
# favorites and flags
for lab,m in (('regular',~S.po),('playoffs since 1999',None)):
    z=(S if lab=='regular' else L)[(~S.po) if lab=='regular' else L.po]; z=z[(z.all_n!=0)]; print(lab,'share less flagged: favorites by 3+ %.3f, underdogs by 3+ %.3f'%((z[z.fav>=3].all_n>0).mean(),(z[z.fav<=-3].all_n>0).mean()))
# expected chance of being less flagged from spread, site and both teams' regular-season flag habits
import statsmodels.api as sm
rg=L[~L.po].groupby(['season','team'])[['mine']].mean().mine; L['hab']=[rg.get((s,o),6)-rg.get((s,t),6) for s,t,o in zip(L.season,L.team,L.opp)]; L['hf']=np.where(L.location=='Neutral',0,np.where(L.home==1,1,-1))
P=L[L.po&(L.all_n!=0)&(L.team!='KC')&(L.opp!='KC')]; m=sm.Logit((P.all_n>0).astype(int),P[['hf','fav','hab']].astype(float)).fit(disp=0); print('logit on other playoff games since 1999',m.params.round(3).to_dict()); q=L[(L.team=='KC')&L.po&(L.season>=2018)&(L.all_n!=0)]; pr=m.predict(q[['hf','fav','hab']].astype(float)).values; sim=(rng.random((200000,len(pr)))<pr).sum(1); print('expected wins of the flag count %.1f of %d, actual %d, chance %.2f%%'%(pr.sum(),len(pr),(q.all_n>0).sum(),100*(sim>=(q.all_n>0).sum()).mean()))
# judgment calls vs mechanical fouls, on KC's playoff opponents
MECH={'False Start','Delay of Game','Defensive Offside','Neutral Zone Infraction','Encroachment','Illegal Formation','Illegal Shift','Illegal Motion','Defensive 12 On-field','Defensive Too Many Men on Field','Offensive 12 On-field','Offensive Too Many Men on Field','Illegal Substitution','Defensive Delay of Game','Kickoff Out of Bounds','Offside on Free Kick','Offensive Offside','Kickoff Short of Landing Zone','Ineligible Downfield Pass','Ineligible Downfield Kick','Illegal Touch Pass','Illegal Touch Kick','Player Out of Bounds on Punt','Illegal Forward Pass','Illegal Procedure'}
a['mech']=a.penalty_type.astype(str).isin(MECH); kg=set(k[k.po].game_id); x=a[a.g.isin(kg)]; oth=a[(a.season>=2018)&(a.season_type.astype(str)=='POST')&~a.g.isin(kg)]
print('playoff flags per team-game: KC opponents judgment %.2f mechanical %.2f | KC judgment %.2f mechanical %.2f | other playoff teams judgment %.2f mechanical %.2f'%((~x[x.pt!='KC'].mech).sum()/21,x[x.pt!='KC'].mech.sum()/21,(~x[x.pt=='KC'].mech).sum()/21,x[x.pt=='KC'].mech.sum()/21,(~oth.mech).sum()/(2*79),oth.mech.sum()/(2*79)))
# referees who had already worked a Chiefs playoff game
o=pd.read_parquet('raw/officials.parquet'); rf=o[o.position=='Referee'].drop_duplicates('game_id').set_index('game_id').official_name; w=k[k.po].sort_values('gameday').copy(); w['ref']=w.game_id.map(rf); seen=set(); fl=[]
for r in w.ref: fl.append(r in seen); seen.add(r)
w['before']=fl; print(w.groupby('before').agg(n=('all_n','size'),flags=('all_n','mean'),yards=('all_y','mean'),points=('all_v','mean')).round(2).to_string())
