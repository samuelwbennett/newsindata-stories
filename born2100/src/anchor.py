import pandas as pd, geopandas as gpd, numpy as np
w=pd.read_pickle('world.pkl'); w=gpd.GeoDataFrame(w,geometry='geometry',crs=4326)
c=pd.read_csv('cities.csv',keep_default_na=False); c['pop']=c['pop'].astype(float); c['lon']=c.lon.astype(float); c['lat']=c.lat.astype(float)
p=gpd.GeoDataFrame(c,geometry=gpd.points_from_xy(c.lon,c.lat),crs=4326)
s=w.copy(); s['geometry']=s.geometry.simplify(.02)
j=gpd.sjoin_nearest(p.to_crs(3857),s.to_crs(3857),max_distance=60000).drop_duplicates(subset=['lon','lat','pop'])
print(len(p),len(j)); j=pd.DataFrame(j.drop(columns='geometry'))
rows=[]
for un,g in j.groupby('un'):
    W=g['pop'].to_numpy()**.9; lon=g.lon.to_numpy(); lat=g.lat.to_numpy(); x=np.average(np.cos(np.radians(lon)),weights=W); y=np.average(np.sin(np.radians(lon)),weights=W); rows.append((un,np.degrees(np.arctan2(y,x)),np.average(lat,weights=W),len(g),g['pop'].sum()))
A=pd.DataFrame(rows,columns=['un','lon','lat','places','pop']); A.to_csv('anchor.csv',index=False)
D=pd.read_csv('dots.csv').merge(A,left_on='code',right_on='un',how='left'); print('no anchor',D[D.lon.isna()][['name','n27']].values.tolist()); print(D.sort_values('n27',ascending=False).head(30)[['name','lon','lat','places']].round(1).to_string())
