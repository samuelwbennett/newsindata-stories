import pyreadr, pandas as pd, numpy as np, os
D='./wpp2024/data/'
def rd(n):
    r=pyreadr.read_r(D+n+'.rda'); return r[list(r.keys())[0]]
if __name__=='__main__':
    m=rd('mx1dt'); print(m.shape); print(m.head()); print(m.dtypes); print(m.year.min(),m.year.max(),m.age.min(),m.age.max(),m.country_code.nunique())
    m.to_parquet('mx.parquet') if False else m.to_pickle('mx.pkl')
    for n in ['misc1dt','miscproj1dt','e01dt','e0proj1dt','UNlocations']:
        try:
            x=rd(n); print(n,x.shape); print(x.head(3)); x.to_pickle(n+'.pkl')
        except Exception as e: print(n,e)
