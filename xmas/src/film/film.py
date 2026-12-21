"""White Christmas film. python3 film.py tall|wide still t1,t2,...  |  film.py tall|wide run f0 f1 out.mp4 | film.py tall|wide sim"""
import sys, json, math, subprocess, pickle, os
import numpy as np, cairocffi as cairo, cv2
from scipy.interpolate import PchipInterpolator
from scene import *
MODE=sys.argv[1]; TALL=MODE=='tall'; W,HH=(1080,1920) if TALL else (1920,1080); FPS=30; FOV=40 if TALL else 30
INK,MUTED,FAINT,RULE,GREEN,PINE,PAPER='13241b','5f7268','9aa9a1','dce5e0','007a55','0b3d2c','fbfcfa'
rgb=lambda s:tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
clamp=lambda x,a=0.,b=1.:max(a,min(b,x))
def ss(x,a,b): u=clamp((x-a)/(b-a)); return u*u*(3-2*u)
def out3(u): u=clamp(u); return 1-(1-u)**3
def back(u,c=1.25): u=clamp(u)-1; return 1+(c+1)*u**3+c*u*u
def win(t,a,b,i=.35,o=.28): return ss(t,a,a+i)*(1-ss(t,b-o,b))
# ---------- places ----------
V='/home/claude/work/xmas/v2/'; CT={(c[0],c[1]):c for c in json.load(open(V+'cities.json'))}
def alb(la,lo,p1=29.5,p2=45.5,rot=96,cx=-.6,cy=38.7,k=1300,tx=487.5,ty=305):
    r=math.radians; s=math.sin(r(p1)); n=(s+math.sin(r(p2)))/2; c=1+s*(2*n-s); r0=math.sqrt(c)/n
    def raw(l,p): q=math.sqrt(c-2*n*math.sin(p))/n; return q*math.sin(n*l),r0-q*math.cos(n*l)
    x0,y0=raw(r(cx),r(cy)); x,y=raw(r(lo+rot),r(la)); return tx+k*(x-x0),ty-k*(y-y0)
CT[('Riverside','CA')]=['Riverside','CA',0.,*alb(33.95,-117.40)]; CT[('Orlando','FL')]=['Orlando','FL',0.,*alb(28.54,-81.38)]; CT[('Vail','CO')]=['Vail','CO',91.,*alb(39.64,-106.37)]
assert abs(alb(39.77,-104.87)[0]-CT[('Denver','CO')][3])<1.2, alb(39.77,-104.87)
pct=lambda p:'0%' if p<=0 else '<1%' if p<1 else '>99%' if 99.5<=p<100 else f'{int(p+.5)}%'
P25=[('New York','NY'),('Los Angeles','CA'),('Chicago','IL'),('Dallas','TX'),('Houston','TX'),('Atlanta','GA'),('Washington','DC'),('Miami','FL'),('Philadelphia','PA'),('Phoenix','AZ'),('Boston','MA'),('Riverside','CA'),('San Francisco','CA'),('Detroit','MI'),('Seattle','WA'),('Minneapolis','MN'),('Tampa','FL'),('San Diego','CA'),('Denver','CO'),('Orlando','FL'),('Charlotte','NC'),('Baltimore','MD'),('St. Louis','MO'),('San Antonio','TX'),('Austin','TX')]
assert len(P25)==25 and sum(CT[k][2]>=50 for k in P25)==1 and sum(CT[k][2]<10 for k in P25)==18
ORDER=[k for k in CT if k[1] not in('AK','HI') and k not in(('Riverside','CA'),('Orlando','FL'),('Vail','CO'))]
WIDE1=[('Minneapolis','MN'),('Denver','CO'),('New York','NY'),('Dallas','TX'),('Seattle','WA'),('Los Angeles','CA'),('Miami','FL'),('Chicago','IL'),('Atlanta','GA'),('Salt Lake City','UT'),('Caribou','ME'),('Boston','MA'),('St. Louis','MO'),('Buffalo','NY'),('Houston','TX'),('Phoenix','AZ'),('Bismarck','ND'),('Duluth','MN'),('Washington','DC'),('San Francisco','CA'),('Billings','MT'),('Kansas City','MO'),('Spokane','WA')]
# ---------- timeline ----------
S=('Steamboat Springs','CO'); T,TM,B={},{},{}
C=lambda *k:(CT[k][3],CT[k][4],max(0,hat(CT[k][3],CT[k][4]))*ZS)
if TALL:
    DUR=29.0; T=dict(hook=(0,3.7),key=(3.7,7.0),tour=(7.0,17.4),line=(17.4,22.6),big=(22.6,25.4),cta=(25.4,29.0))
    HERO=[(7.7,10.2,S,'Steamboat Springs, Colo.','Nearly a sure thing'),(10.2,12.0,('Denver','CO'),'Denver','115 miles away and about 1,600 feet lower'),(12.0,14.0,('Minneapolis','MN'),'Minneapolis',''),(14.0,15.6,('Chicago','IL'),'Chicago',''),(15.6,17.6,('New York','NY'),'New York','')]
    # t, tx, ty, tz, R, az, ph, shift x, shift y
    KEY=[(0,487,318,0,2440,0,0,0,-.03),(.15,487,318,0,2440,0,.0,0,-.03),(2.5,487,306,10,2470,-.22,.70,0,-.03),(6.6,487,306,10,2420,.12,.72,0,-.03),
         (8.6,322,262,55,1130,-.20,.98,0,-.02),(10.0,326,264,50,1080,-.10,1.0,0,-.02),(11.1,346,268,30,1060,-.02,1.0,0,-.02),(11.9,352,264,30,1090,.03,.99,0,-.02),
         (13.1,545,190,40,1150,.10,.94,0,-.02),(13.9,556,192,40,1140,.06,.95,0,-.02),(14.9,640,218,30,1120,-.02,.96,0,-.02),(15.5,662,218,30,1130,-.06,.96,0,-.02),
         (16.7,846,214,25,1130,-.26,.96,0,-.02),(17.4,850,214,25,1200,-.24,.95,0,-.02),(19.4,487,306,10,2470,-.10,.74,0,-.02),(25.4,487,306,10,2420,.12,.70,0,-.02),(28.0,487,312,5,2430,-.04,.55,0,-.03),(29.0,487,318,0,2440,0,.0,0,-.03)]
else:
    DUR=66.0; T=dict(hook=(0,5.2),key=(5.2,10.6),tour=(10.6,34.4),line=(34.4,42.2),big=(42.2,47.4),now=(47.4,53.4),world=(53.4,60.0),cta=(60.0,66.0))
    HERO=[(11.3,13.4,('Seattle','WA'),'Seattle',''),(13.4,15.4,('Truckee','CA'),'Truckee, Calif.','In the Sierra Nevada, near Lake Tahoe'),(15.4,18.2,S,'Steamboat Springs, Colo.','Nearly a sure thing'),(18.2,20.4,('Denver','CO'),'Denver','115 miles from Steamboat and about 1,600 feet lower'),(20.4,22.6,('Minneapolis','MN'),'Minneapolis',''),(22.6,24.4,('Chicago','IL'),'Chicago',''),(24.4,26.2,('Buffalo','NY'),'Buffalo, N.Y.',''),(26.2,28.0,('Boston','MA'),'Boston',''),(28.0,29.9,('New York','NY'),'New York','In Central Park'),(29.9,31.7,('Atlanta','GA'),'Atlanta',''),(31.7,34.2,('Dallas','TX'),'Dallas','It did have one in 2009, after 3 inches fell on Christmas Eve')]
    A=-.155; KEY=[(0,487,306,0,1470,0,0,0,A),(.2,487,306,0,1470,0,0,0,A),(3.2,487,300,10,1500,-.22,.80,0,A),(10.0,487,300,10,1460,.14,.80,0,A),
         (12.4,118,96,20,610,.40,.98,0,-.12),(13.3,122,104,24,605,.34,.99,0,-.12),(14.5,122,250,45,600,.10,1.0,0,-.12),(15.3,126,254,45,600,.05,1.0,0,-.12),(16.7,318,254,58,600,-.14,1.0,0,-.12),(18.1,322,256,55,590,-.06,1.01,0,-.12),(19.2,345,268,34,590,.0,1.0,0,-.12),(20.3,350,266,34,600,.03,.99,0,-.12),
         (21.5,542,182,45,620,.08,.95,0,-.12),(22.5,548,184,45,620,.05,.95,0,-.12),(23.5,636,218,30,610,-.02,.96,0,-.12),(24.3,650,214,30,610,-.05,.96,0,-.12),(25.3,772,190,35,600,-.12,.96,0,-.12),(26.1,784,190,35,600,-.15,.96,0,-.12),(27.1,890,178,30,600,-.24,.96,0,-.12),(27.9,888,184,28,600,-.22,.96,0,-.12),(28.9,858,214,18,600,-.16,.97,0,-.12),(29.8,850,222,16,610,-.12,.98,0,-.12),(31.0,745,372,8,720,-.05,1.06,0,-.16),(31.6,736,374,8,720,-.03,1.07,0,-.16),(32.9,520,418,6,720,.05,1.08,0,-.16),(34.2,514,416,6,740,.06,1.08,0,-.16),
         (36.8,487,300,10,1500,-.16,.80,0,A),(47.4,487,300,10,1460,.12,.78,0,A),(53.4,487,300,10,1470,-.10,.76,0,A),(60.0,487,300,10,1660,-.20,.78,0,-.10),(66.0,487,300,10,1620,.10,.76,0,-.10)]
K=np.array(KEY,float); K[:,4]=np.log(K[:,4]); CAMF=PchipInterpolator(K[:,0],K[:,1:],axis=0); N=round(DUR*FPS)
def cam(t):
    q=CAMF(min(t,DUR)); return Cam(W,HH,tx=q[0],ty=q[1],tz=q[2],R=math.exp(q[3]),az=q[4],ph=max(0,q[5]),fov=FOV,shift=(q[6],q[7]))
XS=(np.arange(GW)+.5)/GW
def rise(t):
    """height multiplier across the map: a wave that lifts the land from the Pacific to the Atlantic, and lays it flat again at the end of the Reel"""
    d0,span,dur=(.12,.95,1.25) if TALL else (.35,1.25,1.5); u=np.clip((t-d0-span*XS)/dur,0,1)-1; m=1+2.1*u**3+1.1*u*u
    if TALL and t>27.9: v=np.clip((t-27.9-.25*XS)/.8,0,1); m=m*(1-v*v*(3-2*v))
    return m.astype(np.float32)
def sheet_at(t):
    a,b=T['line']; e=T['big'][1]; up=ss(t,a+1.5,a+3.3) if TALL else ss(t,a+1.9,a+4.3); dn=1-ss(t,e-.1,e+.6); 
    if up<=0 or dn<=0: return None
    return (3+47*up,(9,52,38),.86*dn*ss(up,0,.06),(150,226,190),.98*dn)
# ---------- sight lines ----------
def world(p): return np.stack([p[...,0],615-p[...,1],p[...,2]],-1)
def zmap(x,y,m,hs):
    i=np.clip((x*GW/975).astype(int),0,GW-1); j=np.clip((y*GH/615).astype(int),0,GH-1); return hs[j,i]*ZS*m[i],LANDC[j,i]>0
def occl(c,pts,m,hs):
    q=world(np.array(pts,float)); d=c.eye-q; d/=np.linalg.norm(d,axis=1,keepdims=True); s=np.arange(1,46)*7.; X=q[:,None,:]+d[:,None,:]*s[None,:,None]
    z,l=zmap(X[...,0],615-X[...,1],m,hs); ok=(X[...,0]>0)&(X[...,0]<975)&(X[...,1]>0)&(X[...,1]<615); return ((z>X[...,2]+1.5)&l&ok).any(1)
def pick(c,px,py,m,hs):
    Mi=np.linalg.inv(c.M); n=np.stack([np.array(px)/W*2-1,1-np.array(py)/HH*2,np.zeros(len(px)),np.ones(len(px))],-1)@Mi.T; p=n[:,:3]/n[:,3:]; d=p-c.eye; d/=np.linalg.norm(d,axis=1,keepdims=True)
    z=np.linspace(104,0,90); s=(z[None]-c.eye[2])/np.minimum(d[:,2:],-1e-3); X=c.eye[None,None]+d[:,None]*s[...,None]; h,l=zmap(X[...,0],615-X[...,1],m,hs); ok=(X[...,0]>0)&(X[...,0]<975)&(X[...,1]>0)&(X[...,1]<615)&l&(h>=X[...,2]-1)
    a=ok.argmax(1); return np.where(ok.any(1),h[np.arange(len(a)),a]/ZS,100.)
def rim(c,cm,t):
    """bright edge of the 50% sheet where it runs along the coast"""
    sh=sheet_at(t)
    if not sh: return
    z=sh[0]*ZS; m=rise(t); p=np.c_[RG[:,0],RG[:,1],np.full(len(RG),z)]; h,_=zmap(RG[:,0],RG[:,1],m,H); o=occl(cm,p,m,H)|(h>z); q=np.c_[p[:,0],615-p[:,1],p[:,2],np.ones(len(p))]@cm.M.T; x=(q[:,0]/q[:,3]*.5+.5)*W; y=(.5-q[:,1]/q[:,3]*.5)*HH
    c.new_path(); c.set_line_width(2.2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(150/255,226/255,190/255,.75*sh[4])
    for i in range(len(p)-1):
        if RG[i,2]==RG[i+1,2] and not o[i] and not o[i+1]: c.move_to(x[i],y[i]); c.line_to(x[i+1],y[i+1])
    c.stroke()
# ---------- names ----------
_sf=cairo.ImageSurface(cairo.FORMAT_RGB24,8,8); _mc=cairo.Context(_sf); FONT='Liberation Serif'
def tw(s,size,b=0,i=0): _mc.select_font_face(FONT,1 if i else 0,1 if b else 0); _mc.set_font_size(size); return _mc.text_extents(s)[4]
def hero_at(t):
    for h in HERO:
        if h[0]<=t<h[1]: return h
def names(t):
    """(cities in order of priority, font size, pin height)"""
    a,b=T['tour']
    if t<(1.7 if TALL else 2.4): return [],30,14
    if t<a+.35: return WIDE1,(30 if TALL else 27),(13 if TALL else 12)
    if t<b+.1: return ORDER,(34 if TALL else 31),(9 if TALL else 7)
    if t<T['line'][0]+(1.7 if TALL else 2.2): return [],30,12
    if t<T['line'][1]: return [],28,12
    if TALL and t>=T['cta'][0]: return [],30,12
    return [],28,12
def simulate():
    """decide, once for the whole film, which names show, where, and in what colour, so nothing flickers"""
    st={}; out=[]; hs=H
    for f in range(N):
        t=f/FPS; L_,fs,pin=names(t); he=hero_at(t); hk=he[2] if he else None; m=rise(t); fr=[]
        act=set(L_)|({hk} if hk else set())
        for k in list(st):
            if k not in act: st[k]['want']=False
        if act or st:
            c=cam(t); ks=[k for k in ([hk] if hk else [])+[k for k in L_ if k!=hk]+[k for k in st if k not in act]]
            pts=[]; 
            for k in ks: q=CT[k]; z=hat(q[3],q[4])*ZS*float(np.interp(q[3]/975,XS,m))+pin*(1.6 if k==hk else 1); pts.append((q[3],q[4],z))
            hid=occl(c,pts,m,hs) if pts else []; pr=[c.scr(*p) for p in pts]; g=[c.scr(p[0],p[1],p[2]-pin*(1.6 if k==hk else 1)) for p,k in zip(pts,ks)]
            idx=sorted(range(len(ks)),key=lambda i:(ks[i]!=hk,not(st.get(ks[i],{}).get('on')),i)); boxes=[]; dots=[]
            top,bot=(640,1545) if TALL else (250,1010)
            for i in idx:
                k=ks[i]; x,y,_=pr[i]; s=st.setdefault(k,dict(on=False,a=0.,side=0,dark=None,cool=0,want=True,da=0.,fs=fs)); hero=k==hk; ffs=fs*(1.22 if hero else 1); q=CT[k]
                if k in act: s['fs']=ffs
                nm=q[0]; wd=tw(nm,ffs)+tw(' ',ffs)+tw(pct(q[2]),ffs,1); vis=(k in act) and not hid[i] and 14<x<W-14 and top<y<bot; r=7
                if vis and not hero and any(b[0]<x+r and b[2]>x-r and b[1]<y+r and b[3]>y-r for b in boxes): vis=False
                if vis and not hero and any(math.hypot(d[0]-x,d[1]-y)<20 for d in dots): vis=False
                ok=None
                if hero:
                    vis=False; pw=wd+ffs*.95; b=(x-pw/2-8,y-ffs*2.35,x+pw/2+8,y+10); boxes.append(b); dots.append((x,y,k)); s['cool']=6
                if vis:
                    gap=13; cand=[(x-wd/2,y-gap-ffs*.95),(x+gap,y-ffs*.5),(x-gap-wd,y-ffs*.5),(x+3,y-gap-ffs*.95),(x-3-wd,y-gap-ffs*.95)]
                    order=[s['side']] if s['on'] else ([0] if hero else range(5))
                    for sd in order:
                        X,Y=cand[sd]; pad=5 if s['on'] else 12; b=(X-pad,Y-pad*.6,X+wd+pad,Y+ffs*1.1+pad*.6)
                        if b[0]<8 or b[2]>W-8 or b[1]<top-90 or b[3]>bot+40: continue
                        if not hero and any(b[0]<o[2] and b[2]>o[0] and b[1]<o[3] and b[3]>o[1] for o in boxes): continue
                        if not hero and any(b[0]<d[0]+8 and b[2]>d[0]-8 and b[1]<d[1]+8 and b[3]>d[1]-8 for d in dots if d[2]!=k): continue
                        ok=(sd,X,Y,b); break
                    if s['cool']>0: s['cool']-=1; ok=ok if s['on'] else None
                if ok:
                    s['side']=ok[0]; s['on']=True; s['xy']=(ok[1],ok[2]); boxes.append(ok[3])
                    hi=pick(c,[ok[1]+4,ok[1]+wd/2,ok[1]+wd-4],[ok[2]+ffs*.5]*3,m,hs).max(); s['dark']=hi<50 if s['dark'] is None else (hi<57 if s['dark'] else hi<43)
                else:
                    if s['on']: s['cool']=12
                    s['on']=False
                if vis: dots.append((x,y,k))
                s['a']=clamp(s['a']+(.14 if s['on'] else -.2)); s['da']=clamp(s['da']+(.14 if vis else -.2))
                if s['a']>0 or s['da']>0:
                    if s['on']: s['off']=(s['xy'][0]-x,s['xy'][1]-y)
                    o=s.get('off',(0,0)); fr.append((k,x,y,g[i][1],x+o[0],y+o[1],s['fs'],s['a'] if 'off' in s else 0,s['da'],bool(s['dark']),hero))
                elif k not in act: del st[k]
        out.append(fr)
    # a name that can't stay up long enough to read never shows; its dot may
    for col,need,full in ((7,24,.99),(8,14,.99)):
        runs={}
        for i,fr in enumerate(out):
            for j,q in enumerate(fr):
                if q[col]>0:
                    r=runs.setdefault(q[0],[])
                    if r and r[-1][-1][0]==i-1: r[-1].append((i,j))
                    else: r.append([(i,j)])
        for k,rs in runs.items():
            for r in rs:
                if sum(out[i][j][col]>=full for i,j in r)<need:
                    for i,j in r: q=list(out[i][j]); q[col]=0.; out[i][j]=tuple(q)
    return out
# ---------- drawing ----------
def text(c,x,y,s,size,col=INK,b=0,al='c',a=1.,halo=None,hw=5,i=0,sp=0):
    c.select_font_face(FONT,1 if i else 0,1 if b else 0); c.set_font_size(size); w=c.text_extents(s)[4]; x0=x-w/2 if al=='c' else x-w if al=='r' else x
    if a<=0: return w
    c.move_to(x0,y)
    if halo: c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(hw); c.set_source_rgba(*rgb(halo[0]),halo[1]*a); c.stroke_preserve(); c.set_source_rgba(*rgb(col),a); c.fill()
    else: c.set_source_rgba(*rgb(col),a); c.show_text(s); c.new_path()
    return w
def rrect(c,x,y,w,h,r): c.new_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def shadow(c,x,y,w,h,r,a=.18,s=16):
    for k in range(5): rrect(c,x-k*s/5,y-k*s/5+s*.35,w+2*k*s/5,h+2*k*s/5,r+k*s/5); c.set_source_rgba(.04,.16,.11,a*.2); c.fill()
def dot(c,x,y,a,r=6.2,fill='ffffff',ec=INK,lw=2.6): c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgba(*rgb(fill),a); c.fill_preserve(); c.set_line_width(lw); c.set_source_rgba(*rgb(ec),a); c.stroke()
def draw_names(c,fr,t):
    for k,x,y,gy,X,Y,fs,a,da,dk,hero in fr:
        if da>0: c.set_line_width(2.2); c.set_source_rgba(*rgb(INK),.6*da); c.move_to(x,y); c.line_to(x,gy); c.stroke()
        q=CT[k]
        dot(c,x,y,da)
        if a>0:
            col,ha=('ffffff',(PINE,.72)) if dk else (INK,('ffffff',.86)); w0=text(c,X,Y+fs*.86,q[0]+' ',fs,col,0,'l',a,ha,fs*.2); text(c,X+w0,Y+fs*.86,pct(q[2]),fs,col,1,'l',a,ha,fs*.2)
RS=np.random.RandomState(7); NF=190 if TALL else 210; FL=np.c_[RS.rand(NF)*W,RS.rand(NF)*HH,RS.rand(NF)**2.2,RS.rand(NF)*6.28,RS.rand(NF)]
CUR=[None]
def snow(c,t,k):
    """soft flakes, white over land and pale green-gray over paper, kept smaller and softer than the city dots"""
    o=CUR[0]
    if k<=0: return
    for x0,y0,z,p,q in FL:
        if q>k: continue
        r=2.2+z*6.5; v=70+z*190; x=(x0+t*(14+z*30)+math.sin(t*(.7+q*.8)+p)*(10+z*22))%(W+40)-20; y=(y0+t*v)%(HH+40)-20
        lit_=int(o[min(HH-1,max(0,int(y))),min(W-1,max(0,int(x))),1])>232; col,a=((.70,.79,.75),.50) if lit_ else ((1,1,1),.80-.30*z)
        g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(.35,*col,a*.8); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.new_path(); c.arc(x,y,r,0,7); c.fill()
def mist(c,y0,y1,a=1.):
    g=cairo.LinearGradient(0,y0,0,y1); n=8
    for i in range(n+1): u=i/n; g.add_color_stop_rgba(u,*rgb(PAPER),a*(1-u*u*(3-2*u)))
    c.set_source(g); c.rectangle(0,min(y0,y1),W,abs(y1-y0)); c.fill(); c.set_source_rgba(*rgb(PAPER),a)
    if y0<y1: c.rectangle(0,0,W,y0)
    else: c.rectangle(0,y0,W,HH-y0)
    c.fill()
def legend(c,x,y,w,a):
    if a<=0: return
    g=cairo.LinearGradient(x,0,x+w,0); [g.add_color_stop_rgba(p,*rgb(h),a) for p,h in RAMP]; h=20 if TALL else 16; rrect(c,x,y,w,h,h/2); c.set_source(g); c.fill_preserve(); c.set_line_width(1.6); c.set_source_rgba(*rgb(FAINT),a); c.stroke()
    f=28 if TALL else 24; text(c,x-14,y+h*.5+f*.34,'0%',f,INK,1,'r',a); text(c,x+w+14,y+h*.5+f*.34,'100%',f,INK,1,'l',a)
def brand(c,x,y,sz,al='c',a=1.):
    w=tw('The News in Data',sz,1); px,h=sz*.6,sz*1.67; x0=x-w/2-px if al=='c' else x; c.new_path(); c.rectangle(x0,y-h/2,w+2*px,h); c.set_source_rgba(*rgb(GREEN),a); c.fill(); text(c,x0+px,y+sz*.33,'The News in Data',sz,'ffffff',1,'l',a)
def block(c,x,y,lines,sz,a,dy=0,lead=1.12,col=INK,al='c',b=1):
    for i,l in enumerate(lines): text(c,x,y+dy+i*sz*lead,l,sz,col,b,al,a)
def searchbox(c,x,y,w,h,t,a,q='Vail, CO'):
    """the site's search box, typing a town"""
    shadow(c,x,y,w,h,h/2,.22*a,22); rrect(c,x,y,w,h,h/2); c.set_source_rgba(1,1,1,a); c.fill_preserve(); c.set_line_width(3); c.set_source_rgba(*rgb(INK),a); c.stroke()
    f=h*.44; n=int(clamp(t/.75)*len(q)+.001); s=q[:n]
    if n: tx=text(c,x+h*.5,y+h*.645,s,f,INK,0,'l',a)
    else: text(c,x+h*.5,y+h*.645,'Find your town or ZIP code',f,FAINT,0,'l',a); tx=0
    if (t*2)%1<.55 or 0<t<.8: c.rectangle(x+h*.5+tx+3,y+h*.24,3,h*.52); c.set_source_rgba(*rgb(GREEN),a); c.fill()
    r=h*.36; cx,cy=x+w-h*.5,y+h*.5; c.new_path(); c.arc(cx,cy,r,0,7); c.set_source_rgba(*rgb(GREEN),a); c.fill(); c.set_line_width(4.5); c.set_source_rgba(1,1,1,a); c.arc(cx-r*.12,cy-r*.12,r*.34,0,7); c.stroke(); c.move_to(cx+r*.14,cy+r*.14); c.line_to(cx+r*.46,cy+r*.46); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
from overlay import overlay
_tx={}
def base_tex():
    if 'a' not in _tx: _tx['a']=tex(ramp(H/100))
    return _tx['a']
_cur=[None]
def use(key,fn):
    if _cur[0]!=key: settex(fn()); _cur[0]=key
FLAT=None
def terrain(t):
    global FLAT
    c=cam(t); m=rise(t); l1=lit(1.); u=0.
    if FLAT is None: FLAT=np.empty_like(l1); FLAT[...,0]=1; FLAT[...,1]=math.sin(SUNEL)
    if 'now' in T:
        a,b=T['now']; u=ss(t,a-.2,a+1.1)*(1-ss(t,T['world'][0]+1,T['world'][0]+2))
    if u>0:
        q=round(u,2); hs=(1-q)*H+q*np.load(D+'hs.npy'); ls=np.load(D+'lit_now.npy'); l=(1-q)*l1+q*ls
        def mk():
            cov=np.clip(np.load(D+'cov.npy'),0,1)[...,None]; nowc=hx('0b3d2c')*(1-cov)+hx('ffffff')*cov; return tex(ramp(H/100)*(1-q)+nowc*q)
        use('n%.2f'%q,mk); return frame(c,ht=hs,ltz=l.astype(np.float32),sheet=sheet_at(t))
    use('odds',base_tex); 
    if m.min()>=.9999 and m.max()<=1.0001: return frame(c,sheet=sheet_at(t))
    k=np.clip(m,0,1)[None,:,None]; return frame(c,ht=H*m[None,:],ltz=(FLAT*(1-k)+l1*k).astype(np.float32),sheet=sheet_at(t))
_w=[0]
def drawframe(t,SIM):
    wa=0.
    if 'world' in T: a,b=T['world']; wa=ss(t,a-.1,a+.5)*(1-ss(t,b-.5,b+.1))
    if wa>=1: o=np.empty((HH,W,4),np.uint8); o[:]=(250,252,251,255); cm=None
    else: o,_=terrain(t); cm=cam(t)
    o=np.ascontiguousarray(o); CUR[0]=o; s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,HH,data=memoryview(o.reshape(-1)),stride=W*4); c=cairo.Context(s)
    overlay(sys.modules[__name__],c,t,cm,SIM[min(N-1,round(t*FPS))],wa); s.flush(); return o
if __name__=='__main__':
    sys.modules['film']=sys.modules['__main__']; act=sys.argv[2]; sp=D+f'sim_{MODE}.pkl'
    if act=='sim':
        import time; t0=time.time(); r=simulate(); pickle.dump(r,open(sp,'wb')); print('sim',N,'frames',round(time.time()-t0,1),'s; most names at once',max(sum(q[7]>.5 for q in f) for f in r)); sys.exit()
    SIM=pickle.load(open(sp,'rb')); setup()
    if act=='still':
        for t in map(float,sys.argv[3].split(',')): cv2.imwrite(D+f's_{MODE}_{t:05.2f}.png',drawframe(t,SIM)[...,:3])
    else:
        f0,f1,out=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; tmp=out[:-4]+'.part.mp4'
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{HH}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','fast','-threads','2','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE)
        for f in range(f0,f1): p.stdin.write(drawframe(f/FPS,SIM).tobytes())
        p.stdin.close(); assert p.wait()==0; os.replace(tmp,out); print(out,f1-f0,'frames')
