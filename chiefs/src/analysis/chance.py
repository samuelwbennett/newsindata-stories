# Flags per chance: coverage calls on deep incompletions, holding at the same time to throw, roughing per hit on quarterbacks.
import pandas as pd, numpy as np
rng=np.random.default_rng(4); p=pd.read_pickle('plays.pkl'); p=p[p.season>=2013].copy(); d=p.desc.fillna('')
COV={'Defensive Pass Interference','Defensive Holding','Illegal Contact'}; HOLD={'Offensive Holding','Illegal Use of Hands'}
f=pd.read_pickle('flags.pkl'); f=f[f.season>=2013]; k=lambda x:x.game_id.astype(str)+'_'+x.play_id.astype(int).astype(str); f=f.assign(k=k(f)).drop_duplicates('k').set_index('k').fl; p['k']=k(p); p['fl']=p.k.map(f)
O,D=p.posteam.astype(str),p.defteam.astype(str)
def has(fl,team,types): return [int(isinstance(a,list) and any(t==b and ty in types for t,_,ty,st in a)) for a,b in zip(fl,team)]
p['cov']=has(p.fl,D,COV); p['hold']=has(p.fl,O,HOLD); p['rtp']=has(p.fl,D,{'Roughing the Passer'})
def cmp(x,num,by,team,lab,ctrl):
    r=x.groupby(ctrl)[num].mean(); x=x.assign(e=pd.Series(list(map(tuple,x[ctrl].values)) if len(ctrl)>1 else x[ctrl[0]].values,index=x.index).map(r.to_dict()).values)
    g=x.groupby(by).agg(n=(num,'size'),c=(num,'sum'),e=('e','sum')); g=g[g.index!='nan']; g['ratio']=g.c/g.e; g['r']=100*g.c/g.n; o=g.sort_values('ratio'); t=g.loc[team]; z=(g.c-g.e)/np.sqrt(g.e); sim=rng.poisson(g.e.values,(20000,len(g))); zs=(sim-g.e.values)/np.sqrt(g.e.values); i=list(g.index).index(team)
    print(f"{lab}: KC {int(t.c)} on {int(t.n)} ({t.r:.1f}%) vs {t.e:.0f} expected, ratio {t.ratio:.2f}, rank {list(o.index).index(team)+1}/{len(g)} fewest first | as few by luck: this team {100*(sim[:,i]<=t.c).mean():.1f}%, any {100*(zs.min(1)<=z[team]).mean():.1f}% | as many: this team {100*(sim[:,i]>=t.c).mean():.1f}%, any {100*(zs.max(1)>=z[team]).mean():.1f}% | lowest {o.index[0]} {o.ratio.iloc[0]:.2f} highest {o.index[-1]} {o.ratio.iloc[-1]:.2f}"); return o
for lab,s in (('2018-26',p[p.season>=2018]),('2013-26',p)):
    di=s[s.desc.fillna('').str.contains('pass incomplete deep')].copy(); di['O']=di.posteam.astype(str); di['D']=di.defteam.astype(str); print('==',lab,'deep incompletions',len(di),'flagged %.1f%%'%(100*di['cov'].mean()))
    cmp(di,'cov','D','KC','coverage calls ON KC defenders per deep incompletion',['season']); cmp(di,'cov','O','KC','coverage calls FOR KC receivers per deep incompletion',['season'])
    al=s[s.desc.fillna('').str.contains('pass incomplete')&~s.desc.fillna('').str.contains('spiked')].copy(); al['O']=al.posteam.astype(str); al['D']=al.defteam.astype(str); al['dp']=al.desc.str.contains('incomplete deep').astype(int)
    cmp(al,'cov','D','KC','coverage calls ON KC defenders, all incompletions',['season','dp']); cmp(al,'cov','O','KC','coverage calls FOR KC receivers, all incompletions',['season','dp'])
    h=s[((s.qb_hit==1)|(s.sack==1)|(s.rtp==1))&(s['pass']==1)].copy(); h['O']=h.posteam.astype(str); h['D']=h.defteam.astype(str); cmp(h,'rtp','D','KC','roughing calls ON KC per hit on a passer',['season'])
    db=s[s['pass']==1].copy(); db['O']=db.posteam.astype(str); cmp(db,'hold','O','KC','holding calls ON KC per dropback',['season'])
q=[]
for y in range(2016,2026):
    a=pd.read_parquet(f'raw/pbp_participation_{y}.parquet'); a=a[['nflverse_game_id','play_id','time_to_throw','was_pressure']].rename(columns={'nflverse_game_id':'game_id'}); q.append(a)
q=pd.concat(q); q['k']=k(q); q=q.drop_duplicates('k').set_index('k'); p['ttt']=p.k.map(q.time_to_throw); p['prs']=p.k.map(q.was_pressure)
np_=p[(p['pass']==1)&(p.play_type.astype(str)=='no_play')&(p.hold==1)]; print('time to throw present on nullified holding plays by season',np_.groupby('season').ttt.apply(lambda s:round(s.notna().mean(),2)).to_dict())
t=p[(p.season.between(2023,2025))&(p['pass']==1)&p.ttt.notna()].copy(); t['O']=t.posteam.astype(str); t['b']=pd.cut(t.ttt,[0,2,2.5,3,3.5,4,5,99],labels=False); print('holding rate by time to throw, league',t.groupby('b').hold.mean().mul(100).round(2).to_dict(),'KC',t[t.O=='KC'].groupby('b').hold.mean().mul(100).round(2).to_dict()); cmp(t,'hold','O','KC','holding calls ON KC at the same time to throw, 2023-25',['season','b'])
print('KC average time to throw %.2f league %.2f'%(t[t.O=='KC'].ttt.mean(),t.ttt.mean()))
