"""Every country's share of 2027 babies on track to see 2100, with the number printed on it."""
from garden import *
from shapely.geometry import Polygon
from shapely.ops import polylabel
from matplotlib.patches import Rectangle
import matplotlib.patheffects as pe
STEP=[(0,50,'#cdd4d0','Under 50'),(50,60,'#cfe5da','50 to 59'),(60,70,'#a2d3bb','60 to 69'),(70,80,'#63b893','70 to 79'),(80,90,'#1f8c64','80 to 89'),(90,101,'#00533a','90 or more')]
V=pd.read_csv('countries.csv').set_index('code').s27
def shade(v): n=round(100*v); return next(c for a,b,c,_ in STEP if a<=n<b)
def draw(p,m,W,lo,hi,rmin,force=(),skip=()):
    out=[]
    for un,polys in W.items():
        v=V.get(un); p.ax.add_patch(PathPatch(path_of(m,polys),fc=shade(v) if v==v and v is not None else '#eef0ef',ec='white',lw=max(1.,m.k*2e-7)*72/DPI*1.3,zorder=2))
        if v is None or v!=v or un in skip: continue
        big=max(polys,key=lambda r: Polygon(m.px(r[0])).area); g=Polygon(m.px(big[0]),[m.px(h) for h in big[1:]]).buffer(0)
        if g.geom_type!='Polygon': g=max(g.geoms,key=lambda q:q.area)
        if g.area<30: continue
        c=polylabel(g,1.); r=c.distance(g.exterior)
        if r<rmin and un not in force: continue
        px=min(hi,max(lo,r*1.05)); n=round(100*v); q=p.text(c.x,c.y+px*.03,str(n),px,'white' if n>=80 else INK,True,'center')[0]; out.append(un)
    return out
def key(p,x,y,w,h,px,gap,head,hx=None):
    p.text(x+(len(STEP)*w+(len(STEP)-1)*gap)/2,y-px*1.0,head,px,INK,True,'center')
    for i,(a,b,c,t) in enumerate(STEP): p.box(x+i*(w+gap),y,w,h,c); p.text(x+i*(w+gap)+w/2,y+h+px*.82,t,px,INK,True,'center')
T1="Percent Of Babies Born In 2027 On Track To See The Year 2100"
def porn():
    p=Page(3200,1960); p.title(T1,110,160); W=world_paths(.03); m=Map(-268,3640,1190); L=draw(p,m,W,19,58,8.2); print(len(L),'numbers'); key(p,880,1826,232,38,36,10,''); p.save(OUT+'map-reddit.png')
def desk():
    p=Page(1240,900); p.title("Percent Of Babies Born In 2027\nOn Track To See The Year 2100",60,78); W=world_paths(.08); m=Map(-104,1410,520); print(len(draw(p,m,W,19,30,9.5)),'numbers'); key(p,130,826,158,22,23,6,''); p.save(OUT+'map-2100.png')
def phone():
    p=Page(1000,1010); p.title("Percent Of Babies Born\nIn 2027 On Track To See\nThe Year 2100",76,92); W=world_paths(.1); m=Map(-86,1140,620); print(len(draw(p,m,W,27,38,14.5)),'numbers')
    x,w,h=60,280,30
    for i,(a,b,c,t) in enumerate(STEP): X=x+(i%3)*(w+24); Y=868+(i//3)*66; p.box(X,Y,70,h,c); p.text(X+82,Y+h/2,t,34,INK,True)
    p.save(OUT+'map-2100-phone.png')
def og():
    p=Page(2400,1350); p.title("Percent Of Babies Born In 2027 On Track To See The Year 2100",80,126); W=world_paths(.05); m=Map(-150,2620,810); print(len(draw(p,m,W,20,46,9)),'numbers'); key(p,560,1232,206,34,34,10,''); p.save(OUT+'map-og.png')
if __name__=='__main__':
    for f in (sys.argv[1:] or ['porn','desk','phone','og']): globals()[f]()
