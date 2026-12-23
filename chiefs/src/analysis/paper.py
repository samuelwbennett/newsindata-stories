# Rerun the 2025 Financial Review test: defensive penalties, 2015-2023, then with the 2024 playoffs, then for every team.
import pandas as pd, numpy as np, statsmodels.formula.api as smf, warnings; warnings.filterwarnings('ignore')
p=pd.read_pickle('plays.pkl'); q=p[(p.season>=2015)&(p.penalty==1)&p.penalty_team.notna()&(p.penalty_team.astype(str)==p.defteam.astype(str))].copy()
print('all accepted flags on the defense 2015-23',len(q[q.season<=2023]),'games',q[q.season<=2023].game_id.nunique()); q=q[q.down.notna()]; print('from scrimmage',len(q[q.season<=2023]),'(paper: 13,136 in 2,435 games)')
SUB={'Defensive Pass Interference','Roughing the Passer','Unnecessary Roughness','Defensive Holding','Illegal Contact','Illegal Use of Hands','Personal Foul','Face Mask','Horse Collar Tackle','Unsportsmanlike Conduct','Taunting','Tripping','Lowering the Head to Initiate Contact'}
q['y']=q.penalty_yards.astype(float); q['fd']=q.first_down_penalty.astype(float); q['sub']=q.penalty_type.astype(str).isin(SUB).astype(float); q['off']=q.posteam.astype(str); q['dfn']=q.defteam.astype(str); q['po']=(q.season_type.astype(str)=='POST').astype(int); q['home']=(q.off==q.home_team.astype(str)).astype(int); q['late']=(q.qtr>=4).astype(int)
q['sd']=q.score_differential.astype(float); q['tg']=q.ydstogo.astype(float); q['yl']=q.yardline_100.astype(float); q['dn']=q.down.astype(int)
def run(d,team,since,show=False):
    d=d.copy(); d['T']=((d.off==team)&(d.season>=since)).astype(int); d['TP']=d['T']*d.po; r={}
    for v in ('y','fd','sub'):
        m=smf.ols(v+' ~ T + TP + po + C(dn) + tg + yl + sd + home + late + C(dfn) + C(season)',data=d).fit(cov_type='cluster',cov_kwds={'groups':pd.factorize(d.game_id)[0]}); r[v]=(m.params['T'],m.pvalues['T'],m.params['TP'],m.pvalues['TP'],m.params['T']+m.params['TP'])
    return r
d=q[q.season<=2023]; r=run(d,'KC',2018); print('2015-23 KC with Mahomes: outcome (regular coef, p, extra in playoffs, p, playoff total)'); print({k:tuple(round(x,3) for x in v) for k,v in r.items()}); k=d[(d.off=='KC')&(d.season>=2018)]; print('KC penalties in sample: regular',(k.po==0).sum(),'playoffs',(k.po==1).sum())
r=run(q[q.season<=2024],'KC',2018); print('adding 2024 season and playoffs',{k:tuple(round(x,3) for x in v) for k,v in r.items()}); k=q[(q.off=='KC')&(q.season==2024)&(q.po==1)]; print('2024 playoffs flags on Chiefs opponents',len(k),'mean yards %.1f first down %.2f judgment %.2f'%(k.y.mean(),k.fd.mean(),k['sub'].mean()))
res=[]
for t in sorted(d.off.unique()):
    n=((d.off==t)&(d.season>=2018)&(d.po==1)).sum(); g=d[(d.off==t)&(d.season>=2018)&(d.po==1)].game_id.nunique()
    if g<4: continue
    r=run(d,t,2018); res.append((t,g,n,r['y'][2],r['y'][3],r['fd'][2],r['fd'][3],r['sub'][2],r['sub'][3]))
R=pd.DataFrame(res,columns=['team','games','flags','yds','p_y','fd','p_fd','sub','p_sub']); R['sig']=((R.p_y<.05).astype(int)*np.sign(R.yds)+(R.p_fd<.05).astype(int)*np.sign(R.fd)+(R.p_sub<.05).astype(int)*np.sign(R['sub'])); print(R.sort_values('fd',ascending=False).round(3).to_string(index=False)); print('teams with any significant playoff effect',((R[['p_y','p_fd','p_sub']]<.05).any(axis=1)).sum(),'of',len(R))
# the per-game view the paper leaves out
L=pd.read_pickle('teamgames.pkl'); z=L[(L.season>=2018)]; u=z.groupby(['team','po'])[['hoff_draw_v','hoff_draw_n','hoff_commit_v','hoff_commit_n','hdef_draw_v','hdef_draw_n','hdef_commit_v','hdef_commit_n']].mean()
print('per game, KC'); print(u.loc['KC'].round(2).T.to_string()); lg=z.groupby('po')[['hoff_draw_v','hoff_draw_n','hoff_commit_v','hoff_commit_n','hdef_draw_v','hdef_draw_n','hdef_commit_v','hdef_commit_n']].mean(); print('league'); print(lg.round(2).T.to_string())
