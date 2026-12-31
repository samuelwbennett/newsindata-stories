"""The world's babies as flowers: one dot is 50,000 babies. Filled dots are the babies alive 73 years later, hollow dots the ones who are not."""
import sys, numpy as np, pandas as pd, geopandas as gpd, pyproj
from kit import *
from matplotlib.collections import EllipseCollection, PathCollection, PolyCollection
from matplotlib.patches import PathPatch
from matplotlib.path import Path
OUT='./out/'
D=pd.read_csv('dots.csv').merge(pd.read_csv('anchor.csv')[['un','lon','lat']],left_on='code',right_on='un',how='left')
LON0=11; crs=pyproj.CRS.from_proj4(f"+proj=robin +lon_0={LON0} +datum=WGS84 +units=m"); T=pyproj.Transformer.from_crs(4326,crs,always_xy=True)
def world_paths(tol=.12):
    from shapely.geometry import box, Polygon
    from shapely.ops import transform, unary_union
    w=gpd.GeoDataFrame(pd.read_pickle('world.pkl'),geometry='geometry',crs=4326)
    cut=LON0-180; a,b=box(cut+1e-6,-60,180,85),box(-180,-60,cut-1e-6,85); out={}
    for un,g in zip(w.un,w.geometry):
        g=g.simplify(tol*.5) if un not in () else g; g=g.buffer(0); polys=[]
        for h in (g.intersection(a),g.intersection(b)):
            if h.is_empty: continue
            for q in getattr(h,'geoms',[h]):
                if q.geom_type!='Polygon' or q.area<.02: continue
                q=q.segmentize(2.)
                def P(r):
                    x,y=np.asarray(r.coords).T[:2]; X,Y=T.transform(x,y); return np.column_stack([X,Y])
                polys.append([P(q.exterior)]+[P(i) for i in q.interiors])
        if polys: out[un]=polys
    return out
class Map:
    """Robinson map placed on a pixel page: x0, width, and the pixel row of the equator"""
    def __init__(s,x0,width,yeq): s.k=width/(2*T.transform(LON0+179.99,0)[0]); s.cx=x0+width/2; s.yeq=yeq
    def xy(s,lon,lat): X,Y=T.transform(lon,lat); return s.cx+np.asarray(X)*s.k, s.yeq-np.asarray(Y)*s.k
    def px(s,P): return np.column_stack([s.cx+P[:,0]*s.k, s.yeq-P[:,1]*s.k])
def path_of(m,polys):
    V=[];C=[]
    for rings in polys:
        for r in rings:
            q=m.px(r); V+=q.tolist(); C+=[Path.MOVETO]+[Path.LINETO]*(len(q)-2)+[Path.CLOSEPOLY]
    return Path(V,C)
def relax(x,y,R,it=1500,spring=.012,lab=None):
    X=x.copy();Y=y.copy()
    for t in range(it):
        dx=X[:,None]-X[None];dy=Y[:,None]-Y[None];d=np.hypot(dx,dy)+1e-9;need=R[:,None]+R[None]-d;np.fill_diagonal(need,0);need=np.clip(need,0,None)
        w=(R[None]**2/(R[:,None]**2+R[None]**2))                      # the smaller flower gives way
        X+=(dx/d*need*w).sum(1)*.35+(x-X)*spring; Y+=(dy/d*need*w).sum(1)*.35+(y-Y)*spring
    return X,Y
GA=np.pi*(3-5**.5); CORE,RIM='#00573c','#22a273'
def flower(n,c): k=np.arange(n); r=c*np.sqrt(k+(.5 if n>1 else 0)); return r*np.cos(k*GA),r*np.sin(k*GA)
def garden(p,m,ncol,gcol,pitch,gap=4,land='#eef2ef',edge='#ffffff',alive=GREEN,gone='#94a49b',W=None,spring=.012):
    ax=p.ax; W=W or world_paths()
    for un,polys in W.items(): ax.add_patch(PathPatch(path_of(m,polys),fc=land,ec=edge,lw=1.1*72/DPI,zorder=1))
    d=D[D[ncol]>0].sort_values(ncol,ascending=False).reset_index(drop=True); c=.545*pitch; dot=.80*pitch
    x,y=m.xy(d.lon.to_numpy(),d.lat.to_numpy()); R=c*np.sqrt(d[ncol].to_numpy())+dot*.42+gap/2
    X,Y=relax(x,y,R,spring=spring); XA=[];XG=[];CA=[]
    for i,r in d.iterrows():
        u,v=flower(int(r[ncol]),c); g=int(r[gcol]); P=np.column_stack([X[i]+u,Y[i]+v]); XA.append(P[:g]); XG.append(P[g:]); CA+=[mix(CORE,RIM,(k/max(60,int(r[ncol])))**.5) for k in range(g)]
    XA=np.vstack(XA);XG=np.vstack(XG)
    ax.add_collection(EllipseCollection(np.full(len(XA),dot),np.full(len(XA),dot),np.zeros(len(XA)),units='xy',offsets=XA,transOffset=ax.transData,fc=CA,ec='none',zorder=4))
    lw=max(1.,pitch*.17); dd=dot-lw
    ax.add_collection(EllipseCollection(np.full(len(XG),dd),np.full(len(XG),dd),np.zeros(len(XG)),units='xy',offsets=XG,transOffset=ax.transData,fc='white',ec=gone,lw=lw*72/DPI,zorder=4))
    d['X']=X;d['Y']=Y;d['R']=R-gap/2; print(ncol,'dots',len(XA)+len(XG),'alive',len(XA),'largest shift',round(np.hypot(X-x,Y-y).max(),1),d.assign(s=np.hypot(X-x,Y-y)).sort_values('s').tail(5)[['name','s']].round(1).values.tolist()); return d

def label(p,d,name,text,side,px,dx=0,dy=0,color=INK):
    r=d[d.name==name].iloc[0]; g=px*.28; x,y,R=r.X,r.Y,r.R; n=text.count("\n")
    if side=='r': p.text(x+R+g+dx,y+dy,text,px,color,True,'left')
    elif side=='l': p.text(x-R-g+dx,y+dy,text,px,color,True,'right')
    elif side=='b': p.text(x+dx,y+R+px*.72+dy+n*px*.56,text,px,color,True,'center')
    else: p.text(x+dx,y-R-px*.72+dy-n*px*.56,text,px,color,True,'center')
