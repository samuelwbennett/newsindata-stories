"""Share of the babies born in calendar year `born` who are alive on Jan. 1 of `upto` (U.N. WPP 2024, medium projection).

Babies are born evenly through the year (u = moment of birth, 0..1). On Jan. 1 of born+k the baby is aged k-u, so in calendar
year born+k it is age k-1 for the first u of the year and age k for the rest. Each stretch is lived at the U.N.'s death rate for
that single age in that single calendar year, so a 1954 baby faces 1955's rates at age 0-1, 1960's at age 5-6 and so on.
"""
import pandas as pd, numpy as np
m=pd.read_pickle('./mx.pkl')
P={}
def grid(code,col='mxB'):
    if (code,col) not in P:
        P[code,col]=m[m.country_code==code].pivot(index='age',columns='year',values=col).to_numpy()
    return P[code,col]
U=(np.arange(400)+.5)/400
def q0(m0):
    """first-year chance of dying from the first-year death rate (Coale-Demeny West separation factor, both sexes)"""
    a=np.where(m0>=.107,.34,.049+2.742*m0)
    return m0/(1+(1-a)*m0)
def H0(m0): return -np.log(1-q0(m0))
SHAPE=.25   # deaths in the first year come early: the share of first-year risk behind a baby aged x (0..1) is x**.25
def alive(code,born,upto,col='mxB',freeze=None,ages=None):
    g=grid(code,col); y=lambda t: (min(t,freeze) if freeze else t)-1950
    x=1-U
    h0a,h0b=H0(g[0,y(born)]),H0(g[0,y(born+1)])
    H=h0a*x**SHAPE+h0b*(1-x**SHAPE)
    if upto==born+1: H=h0a*x**SHAPE
    for k in range(1,upto-born):
        t=y(born+k)
        if k-1>=1: H=H+g[min(k-1,100),t]*U
        H=H+g[min(k,100),t]*(1-U)
    return np.exp(-H).mean()
def e0_period(code,year):
    g=grid(code)[:,year-1950]; q=np.empty(101); q[0]=q0(g[0]); q[1:]=g[1:]/(1+.5*g[1:]); q[100]=1
    l=np.concatenate([[1],np.cumprod(1-q)]); a0=.34 if g[0]>=.107 else .049+2.742*g[0]
    L=(l[1:101]+.5*(l[:100]-l[1:101])); L[0]=l[1]+a0*(l[0]-l[1]); return L.sum()+l[100]/g[100]
if __name__=='__main__':
    from load import rd
    e=pd.concat([pd.read_pickle('e01dt.pkl')[['country_code','year','e0B']],pd.read_pickle('e0proj1dt.pkl')[['country_code','year','e0B']]])
    for c,y in [(900,1954),(900,2023),(900,2050),(900,2099),(840,1954),(840,2027),(566,1954),(566,2027),(392,2027),(356,1960)]:
        print(c,y,'life expectancy from these rates',round(e0_period(c,y),2),'U.N. says',float(e[(e.country_code==c)&(e.year==y)].e0B.iloc[0]))
    # direct check for the world, which has no migration: people counted at each age / babies counted
    pa=rd('popAge1dt'); pp=rd('popprojAge1dt')
    for d in (pa,pp): d['year']=d.year.astype(int); d['age']=d.age.astype(int); d['pop']=d.popM+d.popF
    mi=pd.read_pickle('misc1dt.pkl'); mp=pd.read_pickle('miscproj1dt.pkl')
    print(pa.columns.tolist(),pp.columns.tolist()); print(sorted(pp.year.unique())[:2],sorted(pp.year.unique())[-2:])
    b54=float(mi[(mi.country_code==900)&(mi.year==1954)].births.iloc[0]); b27=float(mp[(mp.country_code==900)&(mp.year==2027)].births.iloc[0])
    s27=float(pp[(pp.country_code==900)&(pp.year==2026)&(pp.age==72)]['pop'].iloc[0]); s00=float(pp[(pp.country_code==900)&(pp.year==2099)&(pp.age==72)]['pop'].iloc[0])
    print('births 1954',b54,'alive Jan 1 2027',s27,s27/b54,'| from death rates',alive(900,1954,2027))
    print('births 2027',b27,'alive Jan 1 2100',s00,s00/b27,'| from death rates',alive(900,2027,2100))
    print('frozen at 2027 rates',alive(900,2027,2100,freeze=2027),' frozen at 2023',alive(900,2027,2100,freeze=2023))
    for c,n in [(840,'US'),(356,'India'),(566,'Nigeria'),(156,'China'),(392,'Japan')]: print(n,'frozen',round(alive(c,2027,2100,freeze=2027),3),'projected',round(alive(c,2027,2100),3))
    pa.to_pickle('popAge.pkl'); pp.to_pickle('popProjAge.pkl')
