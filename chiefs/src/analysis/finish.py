# After export.py and gap.py: mark neutral sites in games.json and add each team's home and road averages to seasons.json.
import json, pandas as pd
O='/home/claude/newsindata-stories/chiefs/'; J=json.load(open(O+'games.json')); L=pd.read_pickle('site.pkl'); k=L[(L.team=='KC')&(L.season>=2018)].assign(d=lambda x:x.gameday.astype(str).str[:10]).set_index('d').site
for g in J['games']: g[3]={'H':1,'A':-1,'N':0}[k[g[0]]]
json.dump(J,open(O+'games.json','w'),ensure_ascii=False,separators=(',',':'))
Q=json.load(open('data/gap.json')); S=json.load(open(O+'seasons.json')); h,r=dict(Q['home']),dict(Q['road']); hi,ri=[t for t,_ in Q['home']],[t for t,_ in Q['road']]
S['sum']['hr']={t:[h[t],hi.index(t)+1,r[t],ri.index(t)+1] for t in h}; json.dump(S,open(O+'seasons.json','w'),ensure_ascii=False,separators=(',',':'))
