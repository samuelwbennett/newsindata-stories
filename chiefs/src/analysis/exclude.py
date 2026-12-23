# Do the results survive other ways of pricing? And do comparable quarterbacks show the same split? And what happened when stadiums were empty?
import pandas as pd, numpy as np
rng=np.random.default_rng(44); M='00-0033873'; L=pd.read_pickle('site.pkl'); L['po']=L.po.astype(bool); L['g']=L.game_id.astype(str)
f=pd.read_pickle('flags.pkl'); a=f[f.acc.astype(bool)&(f.season>=2018)].copy(); a['g']=a.game_id.astype(str); a['pt']=a.pt.astype(str); a['ben']=a.ben.astype(str); a['ty']=a.penalty_type.astype(str); a['kind']=a.kind.astype(str); d=a.desc.fillna('')
FREE={'Defensive Offside','Neutral Zone Infraction','Encroachment','Defensive 12 On-field','Defensive Too Many Men on Field','Illegal Substitution','Defensive Delay of Game'}
a['noplay']=d.str.contains('No Play|NULLIFIED',regex=True); a['ran']=~a.kind.isin(['none']); a['free']=a.ty.isin(FREE)&a.ran; a['typev']=a.groupby('ty').val.transform('mean').astype(float); a['v']=a.val.astype(float)
D=L[L.season>=2018].copy(); print('flags',len(a),'| nullified a play that ran %.0f%%'%(100*(a.noplay&a.ran).mean()),'| free plays',int(a.free.sum()),'| wiped out a turnover or touchdown',int((a.noplay&a.kind.isin(['to','td'])).sum()))
def run(mask,col,lab):
    x=a[mask]; s=x.groupby(['g','ben'])[col].sum(); D['x']=[s.get((g,t),0)-s.get((g,o),0) for g,t,o in zip(D.g,D.team,D.opp)]; r=D[~D.po]; p=D[D.po]; n=p.groupby('team').size(); p=p[p.team.isin(n[n>=5].index)]
    mr=r.groupby('team').x.mean(); mp=p.groupby('team').x.mean(); t=r[r.site!='N'].pivot_table(index='team',columns='site',values='x',aggfunc='mean'); g=t.H-t.A
    print('%-62s regular %+.2f (%d/32) playoffs %+.2f (%d/17) | home %+.2f (%d) road %+.2f (%d) gap %+.2f (%d)'%(lab,mr.KC,(mr>mr.KC).sum()+1,mp.KC,(mp>mp.KC).sum()+1,t.H.KC,(t.H>t.H.KC).sum()+1,t.A.KC,(t.A>t.A.KC).sum()+1,g.KC,(g>g.KC).sum()+1))
ALL=pd.Series(True,index=a.index)
run(ALL,'v','As published'); run(~a.free,'v','Without free plays'); run(~(a.noplay&a.kind.isin(['to','td'])),'v','Without erased turnovers and touchdowns'); run(~(a.noplay&a.ran),'v','Without any flag that erased a play'); run(ALL,'typev','Every foul at its league-average price')
JM=a.ty.isin({'Offensive Holding','Defensive Pass Interference','Defensive Holding','Illegal Contact','Offensive Pass Interference','Roughing the Passer','Unnecessary Roughness','Illegal Use of Hands'}); run(JM,'v','Holding, interference, contact, roughing only'); run(~JM,'v','All other flags')
# ---- quarterbacks with many playoff starts
print('\n== quarterbacks with 14+ playoff starts since 1999'); f0=pd.read_parquet('raw/games.parquet'); nm={}
for s in ('home','away'): nm.update(dict(zip(f0[s+'_qb_id'],f0[s+'_qb_name'])))
Q=L[L.qb.notna()]; pc=Q[Q.po].groupby('qb').size(); rows=[]
for q in pc[pc>=14].index:
    x=Q[Q.qb==q]; r=x[~x.po]; p=x[x.po]; h=r[r.site=='H'].all_v.mean(); w=r[r.site=='A'].all_v.mean(); mix=p.site.value_counts(normalize=True); e=mix.get('H',0)*h+mix.get('A',0)*w+mix.get('N',0)*(h+w)/2; se=np.sqrt(p.all_v.var(ddof=1)/len(p)+r.all_v.var(ddof=1)/len(r)); rows.append((nm[q],len(r),len(p),mix.get('H',0),r.all_v.mean(),p.all_v.mean(),p.all_v.mean()-r.all_v.mean(),h,w,h-w,p.all_v.mean()-e,(p.all_v.mean()-e)/se,(p.all_n>0).sum(),(p.all_n<0).sum()))
t=pd.DataFrame(rows,columns=['qb','reg','po','home share','reg pts','po pts','swing','home','road','gap','swing after location','z','opp more','own more']).sort_values('swing',ascending=False); print(t.round(2).to_string(index=False))
# ---- empty stadiums
print('\n== league home edge by season, regular season (home minus road points per game from flags)'); R=L[(~L.po)&(L.site=='H')]; e=R.groupby('season').all_v.agg(['mean','std','size']); e['edge']=2*e['mean']; print((e.edge.loc[2010:]).round(2).to_dict()); o=R[(R.season!=2020)&(R.season>=2012)]; z=(R[R.season==2020].all_v.mean()-o.all_v.mean())/np.sqrt(R[R.season==2020].all_v.var()/256+o.all_v.var()/len(o)); print('2020 %+.2f vs other seasons since 2012 %+.2f, z=%.2f'%(2*R[R.season==2020].all_v.mean(),2*o.all_v.mean(),z))
for c in ('all_n','all_y'): print(c,'2020 %+.2f vs %+.2f'%(2*R[R.season==2020][c].mean(),2*o[c].mean()))
# ---- same players at home and on the road: flags per chance
P=pd.read_pickle('plays.pkl'); P=P[(P.season>=2018)&(P.season_type.astype(str)=='REG')].copy(); P['g']=P.game_id.astype(str); P['k']=P.g+'_'+P.play_id.astype(int).astype(str); fl=f[f.season>=2018].assign(k=lambda x:x.game_id.astype(str)+'_'+x.play_id.astype(int).astype(str)).drop_duplicates('k').set_index('k').fl; P['fl']=P.k.map(fl); P['O']=P.posteam.astype(str); P['Df']=P.defteam.astype(str); P['H']=P.home_team.astype(str); ns=set(L[(L.site=='N')].g); P=P[~P.g.isin(ns)]
COV={'Defensive Pass Interference','Defensive Holding','Illegal Contact'}; HOLD={'Offensive Holding','Illegal Use of Hands'}
has=lambda fl,team,ty:[int(isinstance(x,list) and any(t==b and y in ty for t,_,y,s in x)) for x,b in zip(fl,team)]
P['cov']=has(P.fl,P.Df,COV); P['hold']=has(P.fl,P.O,HOLD); inc=P[P.desc.fillna('').str.contains('pass incomplete')]; dr=P[P['pass']==1]; ru=P[P['rush']==1]
for lab,X,col,tm in (('coverage flags per 100 incompletions',inc,'cov','Df'),('holding per 100 pass plays',dr,'hold','O'),('holding per 100 runs',ru,'hold','O')):
    kc=X[X[tm]=='KC']; h=kc[kc.H=='KC'][col]; w=kc[kc.H!='KC'][col]; oh=X[(X[tm]!='KC')&(X[tm]==X.H)][col]; ow=X[(X[tm]!='KC')&(X[tm]!=X.H)][col]; pr=(h.sum()+w.sum())/(len(h)+len(w)); zz=(w.mean()-h.mean())/np.sqrt(pr*(1-pr)*(1/len(h)+1/len(w))); print('%-40s Chiefs home %.1f (%d) road %.1f (%d), z=%.1f | everyone else home %.1f road %.1f'%(lab,100*h.mean(),h.sum(),100*w.mean(),w.sum(),zz,100*oh.mean(),100*ow.mean()))
