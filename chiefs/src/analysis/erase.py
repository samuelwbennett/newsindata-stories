# Interceptions (and fumbles) wiped out by a flag or replay, by quarterback.
import pandas as pd, numpy as np, re
rng=np.random.default_rng(9); M='00-0033873'
q=pd.read_pickle('qbplays.pkl'); q=q[q['pass']==1].copy(); nm=q.groupby('qb').passer.agg(lambda s:s.value_counts().index[0])
d=q.desc.fillna('')
def before(t): 
    m=re.search(r'penalty on [A-Z]{2,3}',t,re.I); return t[:m.start()] if m else t
def last(t): 
    i=t.rfind('REVERSED.'); return t[i+9:] if i>=0 else t
q['off_int']=(q.interception==1).astype(int)
npx=(q.play_type.astype(str)=='no_play')
q['flag_int']=0; m=npx&d.str.contains('INTERCEPT'); q.loc[m,'flag_int']=[int('INTERCEPT' in before(last(t))) for t in d[m]]
q['who']=[ (r.penalty_team==r.defteam) if v else None for r,v in zip(q[['penalty_team','defteam']].itertuples(),q.flag_int)]
rv=d.str.contains('REVERSED')&(q.off_int==0); q['rep_int']=0; q.loc[rv,'rep_int']=[int('INTERCEPT' in t[:t.rfind('REVERSED')] and 'INTERCEPT' not in before(last(t))) for t in d[rv]]
q['er_def']=((q.flag_int==1)&(q.who==True)).astype(int)
def tab(x,lab,mn):
    g=x.groupby('qb').agg(o=('off_int','sum'),fl=('er_def','sum'),allf=('flag_int','sum'),rep=('rep_int','sum'),db=('hit','size')); g['name']=nm; g['tot']=g.o+g.allf+g.rep; g['er']=g.allf+g.rep
    s=x.groupby('season')[['off_int','flag_int','rep_int']].sum(); rt=((s.flag_int+s.rep_int)/s.sum(axis=1)).to_dict()
    y=x[(x.off_int+x.flag_int+x.rep_int)>0]; e=y.assign(e=y.season.map(rt)).groupby('qb').e.sum(); g['exp']=e; e=g[g.tot>=mn].copy(); e['sh']=100*e.er/e.tot; p0=(e.exp/e.tot).values
    sim=rng.binomial(e.tot.astype(int).values,p0,(20000,len(e))); sd=np.sqrt(e.tot*p0*(1-p0)); z=(e.er-e.exp)/sd; zs=(sim-e.exp.values)/sd.values; i=list(e.index).index(M); o=e.sort_values('sh',ascending=False); r=e.loc[M]
    print(f"== {lab}: QBs {len(e)} | Mahomes official {int(r.o)}, wiped by defensive flag {int(r.fl)}, any flag {int(r.allf)}, by replay {int(r.rep)} = {r.sh:.1f}% of {int(r.tot)}; expected {r.exp:.1f}; rank {list(o.index).index(M)+1} | luck this QB {100*(sim[:,i]>=r.er).mean():.1f}%, any QB {100*(zs.max(1)>=z[M]).mean():.1f}%")
    print('league share %.1f%%'%(100*g.er.sum()/g.tot.sum())); print(o.head(10)[['name','o','allf','rep','sh','exp']].round(1).to_string(index=False)); return o
a=tab(q[q.season>=2018],'2018-26',40); b=tab(q[(q.season>=2018)&~q.po],'2018-26 regular season',40); c=tab(q,'2006-26',60)
y=q[(q.qb==M)&(q.season>=2018)&((q.flag_int==1)|(q.rep_int==1))]
for r in y.itertuples(): print(r.game_id,'Q%d'%r.qtr,r.time,'PO' if r.po else '',('REPLAY' if r.rep_int else str(r.penalty_team)+' '+str(r.penalty_type)),'|',r.desc[:150])
print('\n---- by kind of foul')
FREE={'Defensive Offside','Neutral Zone Infraction','Encroachment','Defensive 12 On-field','Defensive Too Many Men on Field','Illegal Substitution','Defensive Delay of Game'}
q['pty']=q.penalty_type.astype(str); q['er_free']=((q.er_def==1)&q.pty.isin(FREE)).astype(int); q['er_jud']=((q.er_def==1)&~q.pty.isin(FREE)).astype(int)
def tab2(x,col,mn,lab):
    g=x.groupby('qb').agg(o=('off_int','sum'),e=(col,'sum'),thr=('hit','size')); g['name']=nm; g['tot']=g.o+g.e; s=x.groupby('season')[['off_int',col]].sum(); rt=(s[col]/s.sum(axis=1)).to_dict()
    y=x[(x.off_int+x[col])>0]; g['exp']=y.assign(v=y.season.map(rt)).groupby('qb').v.sum(); e=g[g.tot>=mn].copy(); p0=(e.exp/e.tot).values; sim=rng.binomial(e.tot.astype(int).values,p0,(20000,len(e))); sd=np.sqrt(e.tot*p0*(1-p0)); z=(e.e-e.exp)/sd; zs=(sim-e.exp.values)/sd.values; i=list(e.index).index(M); e['sh']=100*e.e/e.tot; o=e.sort_values('sh',ascending=False); r=e.loc[M]
    print(f"{lab}: Mahomes {int(r.e)} of {int(r.tot)} = {r.sh:.1f}% (expected {r.exp:.1f}; league {100*g.e.sum()/g.tot.sum():.1f}%) rank {list(o.index).index(M)+1}/{len(e)} | luck this QB {100*(sim[:,i]>=r.e).mean():.1f}%, any QB {100*(zs.max(1)>=z[M]).mean():.1f}%"); print('    top:',', '.join(f"{a.name_} {int(a.e)}/{int(a.tot)}" for a in o.head(6).rename(columns={'name':'name_'}).itertuples()))
x=q[q.season>=2018]
tab2(x,'er_free',40,'offside-type free plays'); tab2(x,'er_jud',40,'judgment fouls (interference, holding, contact, roughing)'); tab2(x,'rep_int',40,'replay')
tab2(q,'er_free',60,'offside-type since 2006'); tab2(q,'er_jud',60,'judgment since 2006')
# how often does each quarterback get a free play, and how does he throw on them?
fr=x[x.pty.isin(FREE)&(x.play_type.astype(str)=='no_play')&(x.penalty_team==x.defteam)]; d2=fr.desc.fillna(''); deep=d2.str.contains('pass (?:incomplete )?deep'); thr=d2.str.contains(' pass ')
t=pd.DataFrame({'qb':fr.qb,'thr':thr,'deep':deep}); g=t.groupby('qb').agg(n=('thr','size'),thr=('thr','sum'),deep=('deep','sum')); g['db']=x.groupby('qb').size(); g['name']=nm; g=g[g.db>=1500]; g['per100']=100*g.thr/g.db; g['dp']=100*g.deep/g.thr; g=g.sort_values('per100',ascending=False); print('free plays thrown per 100 dropbacks: Mahomes',g.loc[M,['thr','deep','per100','dp']].round(2).to_dict(),'rank',list(g.index).index(M)+1,'of',len(g),'| league',round(100*g.thr.sum()/g.db.sum(),2),'deep share',round(100*g.deep.sum()/g.thr.sum(),1)); print(g.head(6)[['name','thr','deep','per100','dp']].round(2).to_string(index=False))
q.to_pickle('ints.pkl')
