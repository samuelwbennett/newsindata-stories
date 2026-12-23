# Data files for the page: every Mahomes start with its biggest calls, and every team and quarterback by season.
import pandas as pd, numpy as np, json, re
M='00-0033873'; OUT='/home/claude/newsindata-stories/chiefs/'
NICK={'ARI':'Cardinals','ATL':'Falcons','BAL':'Ravens','BUF':'Bills','CAR':'Panthers','CHI':'Bears','CIN':'Bengals','CLE':'Browns','DAL':'Cowboys','DEN':'Broncos','DET':'Lions','GB':'Packers','HOU':'Texans','IND':'Colts','JAX':'Jaguars','KC':'Chiefs','LA':'Rams','LAC':'Chargers','LV':'Raiders','MIA':'Dolphins','MIN':'Vikings','NE':'Patriots','NO':'Saints','NYG':'Giants','NYJ':'Jets','PHI':'Eagles','PIT':'Steelers','SEA':'Seahawks','SF':'49ers','TB':'Buccaneers','TEN':'Titans','WAS':'Commanders'}
L=pd.read_pickle('teamgames.pkl'); L['po']=L.po.astype(bool); f=pd.read_pickle('flags.pkl'); a=f[f.acc].copy(); a['g']=a.game_id.astype(str); a['pt']=a.pt.astype(str); a['P']=a.posteam.astype(str); a['D']=a.defteam.astype(str); a['ty']=a.penalty_type.astype(str)
c=a.groupby(['g','pt']).size(); L['mine']=[c.get((x,y),0) for x,y in zip(L.game_id,L.team)]; L['theirs']=[c.get((x,y),0) for x,y in zip(L.game_id,L.opp)]
s=pd.read_parquet('raw/games.parquet')[['game_id','gameday','game_type','home_team','home_score','away_score','location']]
k=L[(L.team=='KC')&(L.qb==M)&(L.season>=2018)].merge(s,on='game_id').sort_values('gameday')
low=lambda t:t[0]+t[1:].lower() if not t.startswith('Defensive 12') else '12 men on the field'
def nm(r):
    m=re.search(r'penalty on '+r.pt+r'-(?:\d+-)?([^,]+), '+re.escape(r.ty.split(' (')[0]),r.desc,re.I)
    if not m: return ''
    n=m.group(1).strip(); return re.sub(r'^([A-Z][a-z]{0,2})\.','\\1. ',n) if '.' in n else n
def note(r):
    o=r.out; t=r.desc; P,D=r.P,r.D; dfl=r.pt==D; pre=t[:re.search('penalty on',t,re.I).start()]; nul=str(r.play_type)=='no_play' or 'NULLIFIED' in pre
    if nul and 'INTERCEPTED' in pre and o[0] in('ball','td') and o[1]!=P:
        who='Mahomes interception' if P=='KC' and 'P.Mahomes pass' in pre else ('Chiefs interception' if P!='KC' else 'interception'); ex=' returned for a touchdown' if o[0]=='td' else ''; return f"wiped out a {who}{ex}"
    if nul and o[0]=='td': return f"wiped out a {NICK[o[1]]} touchdown"
    if nul and 'RECOVERED by' in pre and o[0]=='ball' and o[1]!=P and ' punts ' not in pre: return f"wiped out a {NICK[P]} fumble lost to the {NICK[D]}"
    if nul and o[0]=='to': return f"wiped out a missed {NICK[P]} field goal"
    if nul and o[0]=='fg': return f"wiped out a {NICK[P]} field goal"
    if dfl and o[0]=='gain' and pd.notna(r.down) and r.down>=3 and o[1]<r.ydstogo and (r.first_down_penalty==1): return f"gave the {NICK[P]} a first down on {'third' if r.down==3 else 'fourth'}-and-{int(r.ydstogo)}"
    if not dfl and nul and o[0]=='gain' and o[1]>=10: return f"wiped out a {int(o[1])}-yard {NICK[P]} gain"
    if dfl and nul and o[0]=='gain' and o[1]<=-4: return f"wiped out a sack of the {NICK[P]}' quarterback" if 'sacked' in pre else f"wiped out a {int(-o[1])}-yard loss"
    if not dfl and not nul and o[0]=='gain' and pd.notna(r.yards_gained) and o[1]>=12 and o[1]-r.yards_gained>=8: return f"brought back a {int(o[1])}-yard {NICK[P]} gain"
    y=r.penalty_yards; return f"{int(y)} yard{'s' if y!=1 else ''}" if y>0 else 'automatic first down'
G=[]; ab={'WC':'Wild card','DIV':'Divisional round','CON':'AFC title game','SB':'Super Bowl'}
for r in k.itertuples():
    x=a[a.g==r.game_id].copy(); x['s']=np.where(x.ben=='KC',x.val,-x.val); x=x.reindex(x.s.abs().sort_values(ascending=False).index).head(4)
    kc,op=(r.home_score,r.away_score) if r.home==1 else (r.away_score,r.home_score)
    w={'WC':19,'DIV':20,'CON':21,'SB':22}.get(r.game_type,int(r.week))
    G.append([r.gameday,int(r.season),w,(1 if r.location!='Neutral' or r.game_type!='SB' else 0) and (1 if r.home==1 else -1),r.opp,int(kc),int(op),round(float(r.all_v),1),int(r.theirs),int(r.mine),int(round(r.all_y)),round(float(r.all_w),2),[[('OT' if q.qtr>4 else f'Q{int(q.qtr)}'),re.sub(r'^0(\d)','\\1',str(q.time)),q.pt,low(q.ty),nm(q),round(float(q.s),1),note(q)] for q in x.itertuples()]])
print(len(G)); 
for g in (G[-1],G[-11],next(x for x in G if x[0]=='2025-10-06'),next(x for x in G if x[0]=='2019-01-20'),next(x for x in G if x[0]=='2023-02-12')): print(g[:12]); [print('    ',q) for q in g[12]]
# seasons
names=pd.concat([pd.read_parquet('raw/games.parquet')[['home_qb_id','home_qb_name']].set_axis(['i','n'],axis=1),pd.read_parquet('raw/games.parquet')[['away_qb_id','away_qb_name']].set_axis(['i','n'],axis=1)]).dropna().drop_duplicates('i',keep='last').set_index('i').n
R=L[~L.po]; t=R.groupby(['season','team']).all_v.agg(['mean','size']); T={x:[[int(y),round(float(t.loc[(y,x),'mean']),2),int(t.loc[(y,x),'size'])] for y in range(1999,2027) if (y,x) in t.index] for x in NICK}
q=R.groupby(['season','qb']).agg(m=('all_v','mean'),n=('all_v','size'),t=('team',lambda s:s.value_counts().index[0])); q=q[q.n>=8]; st=R.groupby('qb').size(); Q={}
FIX={'Kurt Waner':'Kurt Warner'}
for i in q.index.get_level_values(1).unique():
    Q[i]=[FIX.get(names[i],names[i]),int(st[i]),[[int(y),round(float(q.loc[(y,i),'m']),2),int(q.loc[(y,i),'n']),q.loc[(y,i),'t']] for y in range(1999,2027) if (y,i) in q.index]]
print('QBs',len(Q),'with 48+ starts',sum(v[1]>=48 for v in Q.values()))
def sm(d,key,mn):
    z=d.groupby(key).all_v.agg(['mean','size']); z=z[z['size']>=mn].sort_values('mean',ascending=False); return {i:[round(float(v['mean']),2),int(v['size']),n+1] for n,(i,v) in enumerate(z.iterrows())},len(z)
S={}; S['t18'],S['nt18']=sm(R[R.season>=2018],'team',1); S['t99'],S['nt99']=sm(R,'team',1); S['p18'],S['np18']=sm(L[L.po&(L.season>=2018)],'team',5); S['q'],S['nq']=sm(R,'qb',48); S['qp'],S['nqp']=sm(L[L.po],'qb',8)
print('KC 2018',S['t18']['KC'],S['nt18'],'| 1999',S['t99']['KC'],'| playoffs',S['p18']['KC'],S['np18'],'| Mahomes',S['q'][M],S['nq'],S['qp'][M],S['nqp'])
json.dump({'nick':NICK,'games':G},open(OUT+'games.json','w'),separators=(',',':'),ensure_ascii=False); json.dump({'nick':NICK,'teams':T,'qbs':Q,'sum':S},open(OUT+'seasons.json','w'),separators=(',',':'),ensure_ascii=False)
import os; print({n:os.path.getsize(OUT+n)//1024 for n in('games.json','seasons.json')},'KB')
