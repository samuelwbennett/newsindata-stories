# Team-game table of what flags were worth, and raw league ranks.
import pandas as pd, numpy as np
f=pd.read_pickle('flags.pkl'); a=f[f.acc].copy()
for c in ('game_id','home_team','away_team','posteam','defteam','penalty_type','season_type'): a[c]=a[c].astype(str)
s=pd.read_parquet('raw/games.parquet'); s=s[s.result.notna()].copy()
s['po']=s.game_type!='REG'
NT={'OAK':'LV','SD':'LAC','STL':'LA'}
for c in ('home_team','away_team'): s[c]=s[c].replace(NT)
JUD={'Offensive Holding','Defensive Pass Interference','Defensive Holding','Illegal Contact','Offensive Pass Interference','Roughing the Passer','Unnecessary Roughness','Illegal Use of Hands','Personal Foul','Illegal Block Above the Waist','Illegal Blindside Block','Lowering the Head to Initiate Contact','Unsportsmanlike Conduct','Taunting','Illegal Crackback','Low Block','Chop Block','Clipping','Tripping','Roughing the Kicker','Running Into the Kicker','Illegal Forward Pass','Intentional Grounding'}
a['clutch']=(a.qtr>=4)&(a.score_differential.abs()<=8); a['late']=(a.game_seconds_remaining<=300)&(a.score_differential.abs()<=8); a['jud']=a.penalty_type.isin(JUD); a['d34']=a.down>=3
hs=np.where(a.ben==a.home_team,1.0,-1.0)
def add(name,mask,col): 
    m=mask.values; v=(hs*a[col].astype(float).values if col else hs)[m]
    g=pd.Series(v,index=a.game_id.values[m]).groupby(level=0).sum(); s[name]=s.game_id.astype(str).map(g).fillna(0.0)
T=pd.Series(True,index=a.index)
for n,m in (('all',T),('clutch',a.clutch),('late',a.late),('jud',a.jud),('d34',a.d34)):
    add(n+'_n',m,None); add(n+'_y',m,'penalty_yards'); add(n+'_v',m,'val'); add(n+'_w',m,'wval')
# by unit: value to home from flags when home has the ball and flags on the defense, etc.
hoff=a.posteam==a.home_team; dfl=a.pt==a.defteam
for n,m in (('hoff_draw',hoff&dfl),('hoff_commit',hoff&~dfl),('hdef_draw',~hoff&~dfl),('hdef_commit',~hoff&dfl)): 
    add(n+'_v',m,'val'); add(n+'_n',m,None)
s.to_pickle('games.pkl')
def long(d):
    keep=[c for c in d if c.endswith(('_n','_y','_v','_w'))]
    h=d[['game_id','season','week','po','referee','home_team','away_team','home_qb_id','home_coach']+keep].rename(columns={'home_team':'team','away_team':'opp','home_qb_id':'qb','home_coach':'coach'}); h['home']=1
    w=d[['game_id','season','week','po','referee','away_team','home_team','away_qb_id','away_coach']+keep].rename(columns={'away_team':'team','home_team':'opp','away_qb_id':'qb','away_coach':'coach'}); w['home']=0; w[keep]=-w[keep]
    # unit columns swap sides for the visitor
    r={'hoff_draw':'hdef_commit','hoff_commit':'hdef_draw','hdef_draw':'hoff_commit','hdef_commit':'hoff_draw'}
    for sf in ('_v','_n'):
        t={k:w[v+sf].copy() for k,v in r.items()}
        for k in r: w[k+sf]=t[k]
    return pd.concat([h,w],ignore_index=True)
L=long(s); L.to_pickle('teamgames.pkl')
M='00-0033873'
def rank(d,c): 
    t=d.groupby('team')[c].mean(); return t.sort_values(ascending=False)
pd.set_option('display.width',220)
for lab,d in (('2018-26 regular+playoffs',L[L.season>=2018]),('2018-26 regular',L[(L.season>=2018)&~L.po]),('2018-24 playoffs',L[(L.season>=2018)&L.po])):
    n=d.groupby('team').size(); ok=n[n>=(5 if 'playoffs' in lab and 'regular' not in lab else 1)].index; e=d[d.team.isin(ok)]
    print('==',lab,'teams',len(ok))
    for c in ('all_n','all_y','all_v','all_w','clutch_v','clutch_w','late_w','d34_v','jud_v'):
        t=rank(e,c); print(f"  {c:9s} KC {t['KC']:+.3f} rank {list(t.index).index('KC')+1}/{len(t)} | top {t.index[0]} {t.iloc[0]:+.3f}, {t.index[1]} {t.iloc[1]:+.3f} | bottom {t.index[-1]} {t.iloc[-1]:+.3f} | SD across teams {t.std():.3f}")
k=L[(L.team=='KC')&(L.qb==M)&(L.season>=2018)]; print('Mahomes starts',len(k),k[['all_n','all_y','all_v','all_w','clutch_v','clutch_w','late_w']].mean().round(3).to_dict())
print('playoffs',k.po.sum(),k[k.po][['all_n','all_y','all_v','all_w','clutch_v','clutch_w','late_w']].mean().round(3).to_dict())
print(L[(L.team=='KC')&(L.season>=2013)].groupby(['season','po'])[['all_n','all_y','all_v','all_w']].mean().round(2).unstack().to_string())
