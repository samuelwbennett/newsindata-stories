from garden import *
import matplotlib.patheffects as pe
W=world_paths()
NM={'United States of America':'U.S.','Russian Federation':'Russia','Democratic Republic of the Congo':'DR Congo','United Republic of Tanzania':'Tanzania','United Kingdom':'U.K.','Viet Nam':'Vietnam','Iran (Islamic Republic of)':'Iran'}
FULL={v:k for k,v in NM.items()}
def place(p,d,c,px,L,u=1.):
    """L: (country, side, dx, dy, 'two' for two lines, 'lead' for a thin line to the flower); offsets in label heights"""
    for n,side,*o in L:
        dx=(o[0] if len(o)>0 else 0)*px; dy=(o[1] if len(o)>1 else 0)*px; opt=o[2:] ; r=d[d.name==FULL.get(n,n)].iloc[0]; x,y,R=r.X,r.Y,r.R; t=f"{n}{chr(10) if 'two' in opt else ' '}{round(100*r[c])}%"; g=px*.42; k=.56*px if 'two' in opt else 0
        ax_,ay,ha=dict(r=(x+R+g,y,'left'),l=(x-R-g,y,'right'),b=(x,y+R+px*.78+k,'center'),t=(x,y-R-px*.72-k,'center'))[side]; tx,ty=ax_+dx,ay+dy
        for q in p.text(tx,ty,t,px,INK,True,ha,lh=1.02): q.set_path_effects([pe.withStroke(linewidth=px*.16*72/DPI*2,foreground='white')])
        if 'lead' in opt:
            sx=opt[-1]*px if isinstance(opt[-1],(int,float)) else 0; a=np.arctan2(ty-y,tx+sx-x); s=(ty-(px*.55 if ty>y else -px*.55)) if side in 'bt' else ty; ex,ey=x+(R+px*.08)*np.cos(a),y+(R+px*.08)*np.sin(a); p.line(tx+sx if side in 'bt' else tx+(g*.4 if side=='l' else -g*.4),s,ex,ey,'#5f7268',max(2,px*.07),5)
A=[('U.S.','r'),('Canada','r'),('Mexico','l'),('Brazil','r'),('U.K.','l',-.35),('Russia','t'),('Egypt','l'),('Nigeria','b'),('South Africa','b'),('India','b',-1.7,.1,'two'),('China','t'),('Japan','r'),('Indonesia','b'),('Philippines','r'),('Pakistan','r',1.3,-1.2,'two','lead'),('Australia','b')]
B=[('U.S.','r'),('Canada','r'),('Mexico','l'),('Brazil','r'),('U.K.','l',-.35),('Russia','t'),('Egypt','l'),('Nigeria','b',-2.6,.42,'lead',1.9),('DR Congo','l',-1.2,1.35,'lead'),('Tanzania','r'),('South Africa','b'),('India','b',-1.7,-.05,'two'),('China','t'),('Japan','r'),('Indonesia','b'),('Philippines','r'),('Pakistan','r',1.2,-1.75,'two','lead'),('Australia','b')]
def key(p,cx,y,px,unit):
    """filled and hollow dot, side by side"""
    t1,t2=f"{unit} babies alive 73 years later",f"{unit} who are not"; r=px*.33; w1,w2=p.width(t1,px,True),p.width(t2,px,True); g=px*.35; tot=2*r+g+w1+px*1.5+2*r+g+w2; x=cx-tot/2
    from matplotlib.patches import Circle
    p.ax.add_patch(Circle((x+r,y),r,fc=GREEN,ec='none',zorder=6)); p.text(x+2*r+g,y,t1,px,INK,True); x+=2*r+g+w1+px*1.5
    p.ax.add_patch(Circle((x+r,y),r*.86,fc='white',ec='#8b9b92',lw=px*.12*72/DPI,zorder=6)); p.text(x+2*r+g,y,t2,px,INK,True)
def big(p,x,y,k,a,b,c): p.text(x,y,a,58*k,INK,True); p.text(x-8*k,y+126*k,b,186*k,GREEN,True); p.text(x,y+246*k,c,46*k,INK,True)
def reddit():
    p=Page(2160,2700); p.title("Three In Four Babies Born In 2027\nAre On Track To See The Year 2100",122,146); key(p,1080,372,42,'50,000')
    w,x0=2560,-240
    a=garden(p,Map(x0,w,1062),'n54','g54',9.2,W=W); b=garden(p,Map(x0,w,2212),'n27','g27',9.2,W=W); place(p,a,'s54',34,A); place(p,b,'s27',34,B)
    big(p,58,1168,1,'Born in 1954','50%','are alive to see 2027'); big(p,58,2318,1,'Born in 2027','75%','are on track to see 2100'); p.save(OUT+'born-reddit.png')

TT=("Born in 1954","50%","are alive to see 2027"),("Born in 2027","75%","are on track to see 2100")
def desk():
    p=Page(1240,1590); p.title("Three In Four Babies Born In 2027\nAre On Track To See The Year 2100",66,84); key(p,620,214,27,'50,000')
    w,x0=1500,-150; a=garden(p,Map(x0,w,624),'n54','g54',5.5,W=W); b=garden(p,Map(x0,w,1300),'n27','g27',5.5,W=W)
    A_=[('U.S.','r'),('Mexico','b'),('Brazil','r'),('U.K.','l',-.3),('Russia','t'),('Egypt','l'),('Nigeria','b'),('South Africa','b'),('India','b',-1.5,.1,'two'),('China','t'),('Japan','b',1.2,.3),('Indonesia','b')]
    B_=[('U.S.','r'),('Mexico','b'),('Brazil','r'),('U.K.','l',-.3),('Russia','t'),('Egypt','l'),('Nigeria','b',-2.6,.75,'lead',1.9),('South Africa','b'),('India','b',-1.5,0,'two'),('China','t'),('Japan','b',1.2,.3),('Indonesia','b')]
    place(p,a,'s54',27,A_); place(p,b,'s27',27,B_); big(p,30,704,.56,*TT[0]); big(p,30,1380,.56,*TT[1]); p.save(OUT+'born-lead.png')
def phone():
    from matplotlib.patches import Circle
    p=Page(1000,1790); p.title("Three In Four Babies\nBorn In 2027 Are On Track\nTo See The Year 2100",80,96)
    for y,f,t in ((332,1,'50,000 babies alive 73 years later'),(382,0,'50,000 who are not')): p.ax.add_patch(Circle((232,y),12 if f else 10.5,fc=GREEN if f else 'white',ec='none' if f else '#8b9b92',lw=4*72/DPI,zorder=6)); p.text(258,y,t,36,INK,True)
    w,x0=1210,-121; a=garden(p,Map(x0,w,858),'n54','g54',4.6,W=W); b=garden(p,Map(x0,w,1526),'n27','g27',4.6,W=W)
    A_=[('U.S.','r',-.2),('Brazil','l'),('Russia','t',-1,0),('Nigeria','b'),('India','b',-1.3,.1,'two'),('China','t',.2),('Indonesia','b')]
    B_=[('U.S.','r',-.2),('Brazil','l'),('Russia','t',-1,0),('Nigeria','b',-1.3,1.2,'lead',1.2),('India','b',-1.3,0,'two'),('China','t',.4),('Indonesia','b')]
    place(p,a,'s54',35,A_); place(p,b,'s27',35,B_)
    for y,n,t in ((490,'50%','of babies born in 1954\nare alive to see 2027'),(1160,'75%','of babies born in 2027\nare on track to see 2100')):
        wn=p.width(n,128,True); wt=max(p.width(q,44,True) for q in t.split('\n')); x=(1000-wn-24-wt)/2; p.text(x,y,n,128,GREEN,True); p.text(x+wn+24,y,t,44,INK,True)
    p.save(OUT+'born-lead-phone.png')
def home_phone():
    from matplotlib.patches import Circle
    p=Page(1000,1130); p.title("Three In Four Babies\nBorn In 2027 Are On Track\nTo See The Year 2100",80,96)
    for y,f,t in ((332,1,'50,000 babies alive 73 years later'),(382,0,'50,000 who are not')): p.ax.add_patch(Circle((232,y),12 if f else 10.5,fc=GREEN if f else 'white',ec='none' if f else '#8b9b92',lw=4*72/DPI,zorder=6)); p.text(258,y,t,36,INK,True)
    b=garden(p,Map(-121,1210,866),'n27','g27',4.6,W=W); place(p,b,'s27',35,[('U.S.','r',-.2),('Brazil','l'),('Russia','t',-1,0),('Nigeria','b',-1.3,1.2,'lead',1.2),('India','b',-1.3,0,'two'),('China','t',.4),('Indonesia','b')]); wn=p.width('75%',128,True)
    t='of babies born in 2027\nare on track to see 2100'; wt=max(p.width(q,44,True) for q in t.split('\n')); x=(1000-wn-24-wt)/2; p.text(x,496,'75%',128,GREEN,True); p.text(x+wn+24,496,t,44,INK,True); p.save(OUT+'born-home-phone.png')
def og():
    p=Page(2400,1350); p.title("Three In Four Babies Born In 2027 Are On Track To See The Year 2100",74,122); key(p,1200,196,44,'50,000')
    w,x0=2700,-190; b=garden(p,Map(x0,w,892),'n27','g27',9.9,W=W)
    place(p,b,'s27',42,[('U.S.','r'),('Mexico','l'),('Brazil','r'),('U.K.','l',-.35),('Russia','t'),('Egypt','l'),('Nigeria','b',-2.6,.62,'lead',1.9),('South Africa','b',0,-.1),('India','b',-1.7,-.05,'two'),('China','t'),('Japan','r'),('Indonesia','b'),('Philippines','r'),('Australia','b')]); big(p,70,944,1.06,*TT[1]); p.save(OUT+'born-og.png')
if __name__=='__main__':
    for f in (sys.argv[1:] or ['reddit','desk','phone','og','home_phone']): globals()[f]()
