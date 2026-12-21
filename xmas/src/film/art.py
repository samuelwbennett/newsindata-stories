"""YouTube thumbnail (1280x720) and Reel cover (1080x1920), drawn from the same 3D map."""
import sys; which=sys.argv[1]; sys.argv=['film.py','wide' if which=='thumb' else 'tall','x']
import film as F, overlay as O, cairocffi as cairo, numpy as np, cv2, math
from scene import *
setup(); F.use('odds',F.base_tex)
def surf(o): return cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,o.shape[1],o.shape[0],data=memoryview(o.reshape(-1)),stride=o.shape[1]*4))
def pin(c,cm,k,nm,fs,col=None,lift=22):
    q=F.CT[k]; z=max(0,hat(q[3],q[4]))*ZS; x,y,_=cm.scr(q[3],q[4],z+lift); gx,gy,_=cm.scr(q[3],q[4],z); O.pill(F,c,x,y,gy,nm,F.pct(q[2]),fs,1,0)
if which=='thumb':
    cm=Cam(1920,1080,tx=492,ty=300,tz=0,R=1120,az=-.10,ph=.98,fov=30,shift=(0,.17)); o,_=frame(cm,ss=2); o=np.ascontiguousarray(o); F.CUR[0]=o; F.W,F.HH=1920,1080; c=surf(o); F.snow(c,3.3,.8)
    g=cairo.LinearGradient(0,610,0,735); [g.add_color_stop_rgba(p,11/255,61/255,44/255,a) for p,a in((0,0),(.5,.62),(1,1))]; c.set_source(g); c.rectangle(0,610,1920,470); c.fill()
    pin(c,cm,('Steamboat Springs','CO'),'Steamboat',54,lift=20); pin(c,cm,('Minneapolis','MN'),'Minneapolis',54,lift=26); pin(c,cm,('New York','NY'),'New York',54,lift=16); pin(c,cm,('Dallas','TX'),'Dallas',54,lift=16)
    c.select_font_face('Anton'); 
    def big(s,y,size,col):
        c.set_font_size(size); w=c.text_extents(s)[4]; c.move_to(960-w/2,y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(size*.09); c.set_source_rgba(4/255,34/255,24/255,.9); c.stroke_preserve(); c.set_source_rgba(*F.rgb(col),1); c.fill(); return w
    print(big('WHAT ARE YOUR ODDS OF A',834,116,'cfe7dc'),big('WHITE CHRISTMAS?',1040,212,'ffffff')); F.brand(c,48,64,34,'l')
    im=cv2.resize(o[...,:3],(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite('white-christmas-thumb.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,94])
else:
    cm=Cam(1080,1920,tx=478,ty=322,tz=0,R=2060,az=-.16,ph=.86,fov=40,shift=(0,-.10)); o,_=frame(cm,ss=2); o=np.ascontiguousarray(o); F.CUR[0]=o; c=surf(o); F.snow(c,3.3,.9)
    F.block(c,540,372,['Your Odds Of A','White Christmas'],122,1,0,1.04); F.text(c,540,570,'Look up any town in 3D',50,F.MUTED,0,'c')
    for k,nm,lf in ((('Steamboat Springs','CO'),'Steamboat',22),(('Minneapolis','MN'),'Minneapolis',46),(('New York','NY'),'New York',8),(('Dallas','TX'),'Dallas',18)): pin(c,cm,k,nm,42,lift=lf)
    F.legend(c,540-250,1492,500,1); F.brand(c,540,150,34); c.set_source_rgba(*F.rgb(F.RULE),1); c.set_line_width(2); c.move_to(60,1596); c.line_to(1020,1596); c.stroke(); F.text(c,60,1640,O.SRC,24,F.MUTED,0,'l'); F.text(c,1020,1640,'thenewsindata.com',25,F.GREEN,1,'r')
    cv2.imwrite('white-christmas-reel-cover.jpg',o[...,:3],[cv2.IMWRITE_JPEG_QUALITY,95])
