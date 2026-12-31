"""One dot is 50,000 babies. Share the world's dots out by country with largest remainders, so the totals match the U.N.'s head counts."""
import pandas as pd, numpy as np
D=pd.read_csv('countries.csv'); UNIT=50.
pa=pd.read_pickle('popProjAge.pkl'); mi=pd.read_pickle('misc1dt.pkl'); mp=pd.read_pickle('miscproj1dt.pkl')
b54=float(mi[(mi.country_code==900)&(mi.year==1954)].births.iloc[0]); b27=float(mp[(mp.country_code==900)&(mp.year==2027)].births.iloc[0])
w=lambda y: float(pa[(pa.country_code==900)&(pa.year==y)&(pa.age==72)]['pop'].iloc[0])
a27,a00=w(2026),w(2099)
print('sum of countries births',D.b54.sum(),b54,D.b27.sum(),b27); print('sum of countries alive',(D.b54*D.s54).sum(),a27,(D.b27*D.s27).sum(),a00)
def share_out(x,total):
    f=np.floor(x).astype(int); r=x-f; k=int(total-f.sum()); o=np.argsort(-r)
    if k>0: f[o[:k]]+=1
    elif k<0:
        o=np.argsort(r); o=[i for i in o if f[i]>0][:(-k)]; f[o]-=1
    return f
for y,b,s,B,A in (('54','b54','s54',b54,a27),('27','b27','s27',b27,a00)):
    N=round(B/UNIT); G=round(A/UNIT); D['n'+y]=share_out((D[b]*B/D[b].sum()/UNIT).to_numpy(),N); g=(D['n'+y]*D[s]).to_numpy(); g=g*G/g.sum(); D['g'+y]=np.minimum(share_out(g,G),D['n'+y]); print(y,'dots',D['n'+y].sum(),'alive',D['g'+y].sum(),D['g'+y].sum()/D['n'+y].sum(), A/B)
D.to_csv('dots.csv',index=False)
print(D.sort_values('n54',ascending=False).head(14)[['name','n54','g54','s54','b54']].round(3).to_string()); print(D.sort_values('n27',ascending=False).head(24)[['name','n27','g27','s27','b27']].round(3).to_string())
