# One row per flagged play: who was flagged, who gained, and what the flag changed in points and win probability
# compared with letting the play stand as described.
import pandas as pd, numpy as np, re, lightgbm as lgb
p=pd.read_pickle('plays.pkl'); x=pd.read_pickle('extra.pkl'); p=pd.concat([p,x],axis=1)
MAP={'OAK':'LV','SD':'LAC','STL':'LA','JAC':'JAX','ARZ':'ARI','BLT':'BAL','CLV':'CLE','HST':'HOU','SL':'LA'}
nt=lambda t:MAP.get(t,t)
p=p.sort_values(['game_id','play_id'],kind='stable').reset_index(drop=True)
same=(p.game_id.astype(str).shift(-1)==p.game_id.astype(str))
half=np.where(p.qtr<=2,1,np.where(p.qtr<=4,2,3)); samehalf=same&(pd.Series(half).shift(-1).values==half)
p['ngs']=np.where(same,p.game_seconds_remaining.shift(-1),p.game_seconds_remaining); p['nhs']=np.where(samehalf,p.half_seconds_remaining.shift(-1),0.0); p['nhs']=p.nhs.fillna(p.half_seconds_remaining)
d=p.desc.fillna(''); f=p[d.str.contains(r'penalty on [A-Z]{2,3}',case=False,regex=True)].copy()
FL=re.compile(r'penalty on ([A-Z]{2,3})(?:-([^,]*))?, ([^,.]+)(?:, ([^,.]*))?',re.I)
SPOT=re.compile(r'(?:\bto|\bat) (?:([A-Z]{2,3}) (-?\d{1,2})|(50))(?=[ .,;(]|$)')
POSS=re.compile(r'INTERCEPTED by|RECOVERED by ([A-Z]{2,3})|recovered by ([A-Z]{2,3})|and recovers')
def final_text(t):
    i=t.rfind('REVERSED.')
    if i>=0:
        r=re.sub(r'^(\s*\([^)]*\))+','',t[i+9:]).strip()
        if re.search(r'pass|sacked|scrambles|left|right|middle|kneels|punts|kicks|field goal|INTERCEPT|FUMBLES|to [A-Z]{2,3} \d',r): t=t[i+9:]
        else: t=t[:i]
    m=re.search(r'penalty on [A-Z]{2,3}',t,re.I); return t[:m.start()] if m else t
def yl(spot,team): # yards from the opponent's goal line for `team`
    t,n=spot; return 50 if t is None else (100-n if t==team else n)
def outcome(r):
    P,D=str(r.posteam),str(r.defteam); t=final_text(r.desc); b=re.sub(r'\([^)]*\)','',t).strip(' .')
    kick=r.kickoff_attempt==1 or ' kicks ' in t; punt=' punts ' in t
    if 'TWO-POINT' in r.desc or 'extra point' in t.lower(): return ('skip',)
    if not re.search(r'pass|sacked|scrambles|left (end|tackle|guard)|right (end|tackle|guard)|up the middle|kneels|spiked|punts|kicks|field goal|FUMBLES|rushe|to [A-Z]{2,3} \d',b): return ('none',)
    sp=[((nt(a) if a else None),int(n) if n else 50) for a,n,c in SPOT.findall(t)]
    if 'field goal' in t:
        if re.search(r'is GOOD',t): return ('fg',)
        return ('to',max(20,min(80,107-float(r.yardline_100) if False else 100-(float(r.yardline_100)+7)))) if pd.notna(r.yardline_100) else ('skip',)
    pos=P
    if punt: pos=D
    last=None
    for m in POSS.finditer(t):
        if m.group(0).startswith('INTERCEPTED'): pos=D
        elif m.group(1): pos=nt(m.group(1))
        elif m.group(2): pos=nt(m.group(2))
    if 'TOUCHDOWN' in t: return ('td',pos)
    if re.search(r'SAFETY',t): return ('safety',P)
    if kick:
        if 'Touchback' in t or 'out of bounds' in t or not sp: return ('ball',pos,None)
        return ('ball',pos,yl(sp[-1],pos))
    if punt:
        if 'Touchback' in t: return ('ball',pos,80)
        return ('ball',pos,yl(sp[-1],pos)) if sp else ('skip',)
    if pos==D:
        if 'Touchback' in t: return ('ball',D,80)
        return ('ball',D,yl(sp[-1],D)) if sp else ('skip',)
    if 'FUMBLES' in t and sp: return ('gain',float(r.yardline_100)-yl(sp[-1],P))
    if 'incomplete' in t or 'spiked' in t: return ('gain',0.0)
    g=re.search(r'for (-?\d+) yards?|for (no gain)',t)
    if g: return ('gain',float(g.group(1)) if g.group(1) else 0.0)
    if sp and pd.notna(r.yardline_100): return ('gain',float(r.yardline_100)-yl(sp[-1],P))
    return ('skip',)
rows=[]
for r in f.itertuples():
    fl=[(nt(a),(b or ''),c.strip(),(s or '').strip()) for a,b,c,s in FL.findall(r.desc)]
    o=outcome(r); rows.append((r.Index,o,fl))
f['out']=[a[1] for a in rows]; f['fl']=[a[2] for a in rows]; f['kind']=f.out.str[0]
print(f.kind.value_counts().to_dict())
# ---- price the counterfactual
me,mw=lgb.Booster(model_file='ep.txt'),lgb.Booster(model_file='wp.txt')
E=['half_seconds_remaining','yardline_100','down','ydstogo','home','dome','era','posteam_timeouts_remaining','defteam_timeouts_remaining','goal_to_go']
W=['score_differential','game_seconds_remaining','half_seconds_remaining','posteam_timeouts_remaining','defteam_timeouts_remaining','down','ydstogo','yardline_100','home','r2h','qtr']
TB=lambda s:80 if s<=2015 else 75 if s<=2023 else 70 if s==2024 else 65
st=[]
for r in f.itertuples():
    P,D=str(r.posteam),str(r.defteam); o=r.out; k=o[0]; pts=0.0; own=None; y=dn=tg=np.nan
    if k in('none','skip'): st.append((np.nan,)*6); continue
    kickoff=r.kickoff_attempt==1
    if k=='td': pts=7.0 if o[1]==P else -7.0; own=D if o[1]==P else P; y=TB(r.season); dn,tg=1,10
    elif k=='safety': pts=-2.0; own=D; y=65; dn,tg=1,10
    elif k=='fg': pts=3.0; own=D; y=TB(r.season); dn,tg=1,10
    elif k=='to': own=D; y=o[1]; dn,tg=1,10
    elif k=='ball': own=o[1]; y=o[2] if o[2] is not None else TB(r.season); dn,tg=1,10
    elif k=='gain':
        if pd.isna(r.down) or pd.isna(r.yardline_100): st.append((np.nan,)*6); continue
        g=o[1]; y=r.yardline_100-g
        if y<=0: pts=7.0; own=D; y=TB(r.season); dn,tg=1,10
        elif y>=100: pts=-2.0; own=D; y=65; dn,tg=1,10
        elif g>=r.ydstogo: own=P; dn,tg=1,min(10,y)
        elif r.down>=4: own=D; y=100-y; dn,tg=1,10
        else: own=P; dn=r.down+1; tg=min(r.ydstogo-g,y)
    y=float(np.clip(y,1,99)); st.append((pts,1.0 if own==P else 0.0,y,dn,min(tg,y),1.0))
f[['c_pts','c_own','c_y','c_dn','c_tg','c_ok']]=np.array(st,dtype=float)
c=f[f.c_ok==1]; own=c.c_own==1; sg=np.where(own,1,-1)
X=pd.DataFrame({'half_seconds_remaining':c.nhs,'game_seconds_remaining':c.ngs,'yardline_100':c.c_y,'down':c.c_dn,'ydstogo':c.c_tg,'home':np.where(own,c.home,1-c.home),'dome':c.dome,'era':c.era,
 'posteam_timeouts_remaining':np.where(own,c.posteam_timeouts_remaining,c.defteam_timeouts_remaining),'defteam_timeouts_remaining':np.where(own,c.defteam_timeouts_remaining,c.posteam_timeouts_remaining),
 'goal_to_go':(c.c_tg>=c.c_y).astype(int),'score_differential':sg*(c.score_differential+c.c_pts),'r2h':np.where(own,c.r2h,((c.qtr<=2)&(c.r2h==0)).astype(int)),'qtr':c.qtr},index=c.index).astype('float32')
scored=(c.c_pts!=0); dead=(~scored)&(c.nhs<=0)
f.loc[c.index,'ep_cf']=np.where(scored,c.c_pts,np.where(dead,0.0,sg*me.predict(X[E]))); wpc=np.clip(mw.predict(X[W]),0,1); f.loc[c.index,'wp_cf']=np.where(own,wpc,1-wpc)
over=c.index[(c.ngs<=0)&(c.qtr>=4)]; m=(f.score_differential+f.c_pts); f.loc[over,'wp_cf']=np.where(m[over]>0,1.0,np.where(m[over]<0,0.0,0.5))
f['ep_after']=f.ep+f.epa; f['wp_after']=(f.wp+f.wpa).clip(0,1)
pre=f.kind=='none'; f.loc[pre,'ep_cf']=f.ep; f.loc[pre,'wp_cf']=f.wp
f['v_pos']=f.ep_after-f.ep_cf; f['w_pos']=f.wp_after-f.wp_cf
# a touchdown that stood: the yards came on the try or the kickoff, so the flag changed almost nothing
st2=(f.kind=='td')&(f.play_type.astype(str)!='no_play')&~f.desc.str.contains('NULLIFIED'); f.loc[st2,['v_pos','w_pos']]=0.0; print('touchdowns that stood',int(st2.sum()))
sk=f.kind=='skip'; f.loc[sk,'v_pos']=np.where(f.play_type[sk].astype(str)=='no_play',f.epa[sk],0); f.loc[sk,'w_pos']=np.where(f.play_type[sk].astype(str)=='no_play',f.wpa[sk],0)
f['pt']=f.penalty_team.astype(str).map(nt); f['acc']=(f.penalty==1)&f.penalty_team.notna()
f['ben']=np.where(f.pt==f.posteam.astype(str),f.defteam.astype(str),f.posteam.astype(str))
sgn=np.where(f.ben==f.posteam.astype(str),1,-1); f['val']=np.where(f.acc,sgn*f.v_pos,np.nan); f['wval']=np.where(f.acc,sgn*f.w_pos,np.nan)
f.to_pickle('flags.pkl')
a=f[f.acc]; print('accepted',len(a),'priced',a.val.notna().mean().round(4),'negative share',(a.val<-0.05).mean().round(3))
print(a.groupby(a.penalty_type.astype(str)).agg(n=('val','size'),val=('val','mean'),wp=('wval','mean'),yds=('penalty_yards','mean')).query('n>300').sort_values('val').round(3).to_string())
