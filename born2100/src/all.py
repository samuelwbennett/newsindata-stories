import pandas as pd, numpy as np
from cohort import alive
L=pd.read_csv('wpp2024/data/UNlocations.txt',sep='\t',encoding='utf-8-sig')
L=L[L.location_type==4][['name','country_code','reg_code','reg_name','area_name']].copy()
mi=pd.read_pickle('misc1dt.pkl'); mp=pd.read_pickle('miscproj1dt.pkl')
b54=mi[mi.year==1954].set_index('country_code').births; b27=mp[mp.year==2027].set_index('country_code').births
pop=pd.read_pickle('popProjAge.pkl'); p26=pop[pop.year==2026].groupby('country_code')['pop'].sum()
r=[]
for _,x in L.iterrows():
    c=int(x.country_code)
    try: r.append(dict(code=c,name=x['name'],region=x.reg_name,area=x.area_name,s54=alive(c,1954,2027),s27=alive(c,2027,2100),f27=alive(c,2027,2100,freeze=2027),b54=b54.get(c,np.nan),b27=b27.get(c,np.nan),pop=p26.get(c,np.nan)))
    except Exception as e: print(x['name'],e)
D=pd.DataFrame(r); D.to_csv('countries.csv',index=False); print(len(D))
big=D[D['pop']>=1000]
print('countries/areas with >=1M people',len(big))
print(big.sort_values('s27')[['name','s54','s27','f27','b27','pop']].head(15).round(3).to_string())
print(big.sort_values('s27')[['name','s54','s27','f27','b27','pop']].tail(15).round(3).to_string())
us=float(D[D.code==840].s54.iloc[0]); print('US 1954',us,'countries whose 2027 babies beat it:',(D.s27>us).sum(),'of',len(D),'|big',(big.s27>us).sum(),'of',len(big))
best=D.sort_values('s54').tail(5)[['name','s54']]; print(best)
print('any country where 2027 is worse than 1954:',D[D.s27<=D.s54][['name','s54','s27']])
print('any where 2027 frozen is worse than 1954:',D[D.f27<=D.s54][['name','s54','f27']])
print('below half in 2027:',D[D.s27<.5][['name','s27','pop']].round(3).to_string())
print('gain, biggest',big.assign(g=big.s27-big.s54).sort_values('g').tail(12)[['name','s54','s27','g']].round(3).to_string())
print('gain, smallest',big.assign(g=big.s27-big.s54).sort_values('g').head(12)[['name','s54','s27','g']].round(3).to_string())
