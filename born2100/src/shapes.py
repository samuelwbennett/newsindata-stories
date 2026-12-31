"""World shapes keyed to the U.N.'s own country list: Natural Earth 1:10m with Crimea in Ukraine, Somaliland in Somalia,
Northern Cyprus in Cyprus, Kosovo and French overseas regions on their own rows, as in the U.N. data."""
import geopandas as gpd, pandas as pd, numpy as np
from shapely.geometry import box
def world():
    g=gpd.read_file('ne_10m_admin_0_countries.geojson')[['ADMIN','ISO_N3_EH','geometry']].copy()
    g['un']=pd.to_numeric(g.ISO_N3_EH,errors='coerce').fillna(-1).astype(int)
    fix={'Kosovo':412,'Somaliland':706,'Northern Cyprus':196,'Cyprus No Mans Area':196,'Dhekelia Sovereign Base Area':196,'Akrotiri Sovereign Base Area':196,'US Naval Base Guantanamo Bay':192,'Aland':246,'Siachen Glacier':356}
    for k,v in fix.items(): g.loc[g.ADMIN==k,'un']=v
    e=g.explode(index_parts=False).reset_index(drop=True); c=e.geometry.representative_point()
    e.loc[(e.un==643)&c.x.between(32,36.75)&c.y.between(44.2,46.4),'un']=804                  # Crimea
    for un,(x0,x1,y0,y1) in {254:(-56,-51,1,6),312:(-62.1,-60.9,15.7,16.7),474:(-61.4,-60.7,14.2,15),638:(55,56,-21.6,-20.7),175:(44.9,45.4,-13.1,-12.5)}.items():
        e.loc[(e.un==250)&c.x.between(x0,x1)&c.y.between(y0,y1),'un']=un
    e.loc[(e.un==528)&(c.x<-60),'un']=535
    e=e[e.ADMIN!='Antarctica']
    return e.dissolve(by='un',as_index=False)[['un','geometry']]
if __name__=='__main__':
    w=world(); print(len(w)); w.to_pickle('world.pkl')
    D=pd.read_csv('countries.csv'); j=w.merge(D,left_on='un',right_on='code',how='left'); print('no data:',j[j.code.isna()].un.tolist()); print('no shape:',D[~D.code.isin(w.un)][['code','name','pop']].values.tolist())
