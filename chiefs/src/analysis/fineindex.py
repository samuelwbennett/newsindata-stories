import pandas as pd, json, os
p=pd.read_pickle('plays.pkl'); p=p[(p.season>=2023)&p.time.notna()&p.qtr.notna()]; f=pd.read_pickle('flags.pkl'); f=f[f.season>=2023]
B='0123456789abcdefghijklmnopqrstuvwxyz'
def b36(n): 
    s=''
    while True:
        s=B[n%36]+s; n//=36
        if n==0: return s.rjust(3,'0')
sec=lambda t:int(t.split(':')[0] or 0)*60+int(t.split(':')[1])
code=lambda q,t:b36(int(q)*1000+sec(t))
plays={}; opp={}
for (s,w,h,a),g in p.groupby(['season','week','home_team','away_team'],observed=True):
    k=''.join(sorted({code(q,t) for q,t in zip(g.qtr,g.time)}))
    for t,o in ((h,a),(a,h)): plays[f'{s}|{w}|{t}']=k; opp[f'{s}|{w}|{t}']=o
fl={}
for r in f.itertuples():
    for t,who,ty,st in r.fl: fl.setdefault(f'{r.season}|{r.week}|{t}|{code(r.qtr,r.time)}',[]).append([ty,('d' if st.lower() in('declined','superseded') else 'o' if st.lower()=='offsetting' else 'a'),who])
os.makedirs('/home/claude/newsindata-stories/chiefs/tmp',exist_ok=True)
json.dump({'plays':plays,'opp':opp,'fl':fl},open('/home/claude/newsindata-stories/chiefs/tmp/index.json','w'),separators=(',',':')); print(os.path.getsize('/home/claude/newsindata-stories/chiefs/tmp/index.json')//1024,'KB',len(plays),len(fl))
