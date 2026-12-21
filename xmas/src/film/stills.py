"""Static 3D maps with the film renderer: python3 stills.py reddit|hero|og"""
import sys, math; kind=sys.argv[1]; sys.argv=['film.py','tall','x']
import film as F, overlay as O, cairocffi as cairo, numpy as np, cv2
from scene import *
setup(); F.use('odds',F.base_tex)
SPEC=dict(reddit=dict(W=1080,H=1350,s=2,cam=dict(tx=497,ty=318,tz=0,R=1395,az=-.10,ph=.63,fov=48,shift=(0,-.045)),fs=22,pin=10,top=250,bot=1120),
          hero=dict(W=1440,H=1030,s=1,cam=dict(tx=492,ty=304,tz=0,R=1235,az=-.12,ph=.74,fov=36,shift=(0,.05)),fs=24,pin=12,top=30,bot=940),
          og=dict(W=1200,H=630,s=2,cam=dict(tx=487,ty=300,tz=0,R=1010,az=-.13,ph=.84,fov=36,shift=(0,-.14)),fs=17.5,pin=9,top=112,bot=622))[kind]
W,H_,s=SPEC['W'],SPEC['H'],SPEC['s']; F.W,F.HH=W,H_
o,_=frame(Cam(W*s,H_*s,**SPEC['cam']),ss=2); o=np.ascontiguousarray(o); c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,W*s,H_*s,data=memoryview(o.reshape(-1)),stride=W*s*4)); c.scale(s,s); cm=Cam(W,H_,**SPEC['cam'])
def place(fs,pin):
    m=np.ones(GW,np.float32); ks=F.ORDER; P_=[(F.CT[k][3],F.CT[k][4],max(0,hat(F.CT[k][3],F.CT[k][4]))*ZS+pin) for k in ks]; hid=F.occl(cm,P_,m,H); r=fs*.27; boxes=[]; dots=[]; out=[]
    over=lambda a,b:a[0]<b[2] and a[2]>b[0] and a[1]<b[3] and a[3]>b[1]
    for k,p,h in zip(ks,P_,hid):
        x,y,_=cm.scr(*p); gy=cm.scr(p[0],p[1],p[2]-pin)[1]; me=(x-r-1,y-r-1,x+r+1,y+r+1)
        if h or not(6<x<W-6 and SPEC['top']-20<y<SPEC['bot']) or any(over(me,b) for b in boxes) or any(math.hypot(d[0]-x,d[1]-y)<fs*.8 for d in dots): continue
        wd=F.tw(F.CT[k][0]+' ',fs)+F.tw(F.pct(F.CT[k][2]),fs,1); g=r+fs*.24; best=None
        for X,Y,cost in ((x-wd/2,y-g-fs*.92,0),(x+g,y-fs*.5,.3),(x-g-wd,y-fs*.5,.5),(x+2,y-g-fs*.86,.8),(x-2-wd,y-g-fs*.86,.9),(x-wd/2,y+g-fs*.05,1.4)):
            b=(X-3,Y-1,X+wd+3,Y+fs*1.06)
            if b[0]<6 or b[2]>W-6 or b[1]<SPEC['top']-40 or b[3]>SPEC['bot']+30 or any(over(b,q) for q in boxes) or any(over(b,(d[0]-r-1,d[1]-r-1,d[0]+r+1,d[1]+r+1)) for d in dots): continue
            v=F.pick(cm,[X+3,X+wd*.25,X+wd/2,X+wd*.75,X+wd-3]*2,[Y+fs*.25]*5+[Y+fs*.8]*5,m,H); cost+=1.6*(v.max()>=57 and v.min()<38)+.02*(v.max()-v.min())
            if best is None or cost<best[0]: best=(cost,X,Y,b,bool(np.median(v)<50 and v.max()<100) or v.mean()<40)
        if best is None: continue
        dots.append((x,y)); boxes.append(best[3]); out.append((k,x,y,gy,best[1],best[2],fs,1.,1.,best[4],False))
    return out
def draw(fr,fs):
    r=fs*.27
    for k,x,y,gy,*_ in fr: c.set_line_width(1.5); c.set_source_rgba(*F.rgb(F.INK),.65); c.move_to(x,y); c.line_to(x,gy); c.stroke(); F.dot(c,x,y,1,r,'ffffff',F.INK,1.9)
    for k,x,y,gy,X,Y,_,a,da,dk,he in fr:
        q=F.CT[k]; col,ha=('ffffff',(F.PINE,.80)) if dk else (F.INK,('ffffff',.92)); w0=F.text(c,X,Y+fs*.86,q[0]+' ',fs,col,0,'l',1,ha,fs*.22); F.text(c,X+w0,Y+fs*.86,F.pct(q[2]),fs,col,1,'l',1,ha,fs*.22)
fr=place(SPEC['fs'],SPEC['pin']); draw(fr,SPEC['fs']); print(kind,len(fr),'cities')
def leg(x,y,w,f,h):
    g=cairo.LinearGradient(x,0,x+w,0); [g.add_color_stop_rgba(p,*F.rgb(q),1) for p,q in RAMP]; c.new_path(); c.rectangle(x,y,w,h); c.set_source(g); c.fill_preserve(); c.set_line_width(1.6); c.set_source_rgba(*F.rgb(F.INK),1); c.stroke()
    for v in (0,25,50,75,100): X=x+w*v/100; c.move_to(X,y+h); c.line_to(X,y+h+6); c.stroke(); F.text(c,X,y+h+8+f*.86,f'{v}%',f,F.INK,1,'c')
if kind=='reddit':
    F.text(c,540,98,'Your Odds Of A White Christmas',67,F.INK,1); F.block(c,540,152,['Chance of at least 1 inch of snow on the ground on Dec. 25,','from 1991–2020 weather records. Height and color show the odds.'],32,1,0,1.2,F.MUTED,b=0)
    leg(290,1168,500,25,24); F.text(c,540,1276,'In 70% of the lower 48, a white Christmas is less likely than not.',33,F.INK); F.text(c,40,1326,'Source: NOAA, 1991–2020 U.S. Climate Normals',21,F.MUTED,0,'l'); F.text(c,1040,1326,'thenewsindata.com',22,F.GREEN,1,'r'); cv2.imwrite('xmas-reddit-3d.png',o[...,:3])
elif kind=='hero': leg(470,955,500,23,22); cv2.imwrite('xmas-tall.jpg',o[...,:3],[cv2.IMWRITE_JPEG_QUALITY,90])
else: F.text(c,600,66,'Your Odds Of A White Christmas',60,F.INK,1); F.text(c,600,100,'Chance of at least 1 inch of snow on the ground on Dec. 25',25,F.MUTED); F.brand(c,24,604,17,'l'); im=cv2.resize(o[...,:3],(1200,630),interpolation=cv2.INTER_AREA); cv2.imwrite('white-christmas-3d-og.png',im)
