"""3D side of the white Christmas film: camera, light, frame()."""
import ctypes as C, numpy as np, math, cv2, os
D='/home/claude/work/xmas/film/'
L=C.CDLL(D+'libterrain.so'); fp=C.POINTER(C.c_float); u8=C.POINTER(C.c_uint8)
P=lambda a,t:a.ctypes.data_as(t)
BGC=(251,252,250)      # #FBFCFA
RAMP=[(0,'0b3d2c'),(.25,'1f6b4f'),(.5,'6fa58c'),(.75,'c9e0d5'),(1,'ffffff')]
hx=lambda s:np.array([int(s[i:i+2],16) for i in (0,2,4)],float)
def ramp(v):
    v=np.clip(np.asarray(v,float),0,1); x=[r[0] for r in RAMP]; c=np.array([hx(r[1]) for r in RAMP]); return np.stack([np.interp(v,x,c[:,k]) for k in range(3)],-1)
H=np.load(D+os.environ.get('HF','h.npy')); GH,GW=H.shape; MASK=np.load(D+'mask.npy'); LINES=np.load(D+'lines.npy').astype(np.float32)/255; TH,TW=MASK.shape; RG=np.load(D+'rings.npy'); _c={k:RG[RG[:,2]==k][:,:2].mean(0) for k in set(RG[:,2])}; RG=RG[[not((_c[k][0]<275 and _c[k][1]>430) or (_c[k][0]<385 and _c[k][1]>510)) for k in RG[:,2]]]
LANDC=(cv2.dilate(cv2.resize(MASK,(GW,GH),interpolation=cv2.INTER_AREA),np.ones((5,5),np.uint8))>8).astype(np.uint8)
ZS=1.05; BASE=-15.
class PM(C.Structure): _fields_=[(k,C.c_float) for k in 'ar ag ab sr sg sb fogr fogg fogb fog0 fog1 glz glr glg glb gla rimw lod'.split()]+[('cam',C.c_float*3),('wipe',C.c_float),('wipew',C.c_float)]
def tex(rgb,line=(148,172,160),lk=.62):
    """rgb: GH x GW x 3 float -> RGBA texture with state lines, alpha = land"""
    t=cv2.resize(rgb.astype(np.float32),(TW,TH),interpolation=cv2.INTER_CUBIC); a=(LINES*lk)[...,None]; t=t*(1-a)+np.array(line,np.float32)*a
    o=np.empty((TH,TW,4),np.uint8); m=MASK[...,None]/255.; o[...,:3]=np.clip(t*m,0,255); o[...,3]=MASK; return o
_keep={}
def settex(t): _keep['t']=np.ascontiguousarray(t); L.settex(P(_keep['t'],u8),TW,TH)
SUN=math.radians(222); SUNEL=math.radians(38); AO0=.42; SH0=.22
def setup(az=SUN): L.init(GW,GH,P(np.ascontiguousarray(H),fp),P(np.ascontiguousarray(LANDC),u8),C.c_float(az),16,7)
_lit={}
def lit(zs,el=SUNEL):
    k=(round(zs,3),round(el,3))
    if k not in _lit:
        if len(_lit)>2: _lit.clear()
        o=np.empty((GH,GW,3),np.float32); L.light(C.c_float(zs),C.c_float(el),P(o,fp)); sh=cv2.GaussianBlur(o[...,2],(0,0),2.2); ao=cv2.GaussianBlur(o[...,0],(0,0),1.)
        _lit[k]=np.ascontiguousarray(np.stack([AO0+(1-AO0)*ao,o[...,1]*(SH0+(1-SH0)*sh)],-1),np.float32)
    return _lit[k]
def look(eye,tg,up,fov,W,Hh,shift=(0,0)):
    """row-major view-projection; shift moves the picture in screen halves (x right, y up)"""
    e=np.array(eye,float); f=np.array(tg,float)-e; f/=np.linalg.norm(f); s=np.cross(f,up); s/=np.linalg.norm(s); u=np.cross(s,f)
    V=np.eye(4); V[0,:3]=s; V[1,:3]=u; V[2,:3]=-f; V[:3,3]=-V[:3,:3]@e; t=1/math.tan(math.radians(fov)/2); n,fr=10.,8000.
    Pm=np.array([[t*Hh/W,0,-shift[0],0],[0,t,-shift[1],0],[0,0,(fr+n)/(n-fr),2*fr*n/(n-fr)],[0,0,-1,0]]); return Pm@V
def orbit(tx,ty,tz,R,az,ph):
    """target in map units (y down), azimuth (0 = looking north), ph = tilt from straight down"""
    t=np.array([tx,615-ty,tz]); sp,cp=math.sin(ph),math.cos(ph); e=t+R*np.array([math.sin(az)*sp,-math.cos(az)*sp,cp]); up=(0,0,1) if ph>.03 else (-math.sin(az),math.cos(az),0); return e,t,up
SH=cv2.GaussianBlur(cv2.resize(cv2.copyMakeBorder(MASK,240,240,240,240,cv2.BORDER_CONSTANT,value=0),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),9)
class Cam:
    def __init__(s,W,Hh,tx=487,ty=300,tz=0,R=1500,az=0,ph=.8,fov=27,shift=(0,0)):
        s.W,s.H=W,Hh; s.eye,t,up=orbit(tx,ty,tz,R,az,ph); s.M=look(s.eye,t,up,fov,W,Hh,shift); s.R=R; s.fov=fov
    def scr(s,x,y,z):
        o=s.M@np.array([x,615-y,z,1.]); return ((o[0]/o[3]*.5+.5)*s.W,(.5-o[1]/o[3]*.5)*s.H,o[3])
def _h(a): _keep['h']=np.ascontiguousarray(a,np.float32); return _keep['h']
def frame(cam,zs=1.,ss=2,sheet=None,shadow=.30,amb=(.62,.66,.655),sun=(.60,.585,.56),fog=None,lod=None,ltz=None,ht=None):
    W,Hh=cam.W*ss,cam.H*ss; bg=np.empty((Hh,W,3),np.uint8); bg[:]=BGC[::-1]
    # soft shadow of the slab on the table under it
    if shadow:
        zt=BASE-26; q=[(-60,-60),(1035,-60),(1035,675),(-60,675)]; src=np.float32([[0,0],[SH.shape[1],0],[SH.shape[1],SH.shape[0]],[0,SH.shape[0]]]); off=(16,14)
        d=[cam.scr(x+off[0],y+off[1],zt) for x,y in q]
        if min(k[2] for k in d)>50:
            dq=np.float32([[k[0]/4*ss,k[1]/4*ss] for k in d]); M=cv2.getPerspectiveTransform(src,dq); s=cv2.warpPerspective(SH,M,(W//4,Hh//4),flags=cv2.INTER_LINEAR); s=cv2.resize(s,(W,Hh),interpolation=cv2.INTER_LINEAR)
            sc=cv2.merge([s,s,s]); ink=np.empty_like(bg); ink[:]=(92,112,100); 
            a=cv2.convertScaleAbs(sc,alpha=shadow); bg=cv2.subtract(bg,cv2.multiply(a,cv2.subtract(bg,ink),scale=1/255.))
    pm=PM(); pm.ar,pm.ag,pm.ab=amb; pm.sr,pm.sg,pm.sb=sun; pm.fogr,pm.fogg,pm.fogb=BGC; pm.fog0,pm.fog1=fog or (1e6,2e6)
    pxu=cam.H*ss/(2*math.tan(math.radians(cam.fov)/2))/cam.R; pm.lod=max(0,math.log2(max(1e-3,(TW/975)/pxu))+.1) if lod is None else lod
    zb=np.empty((Hh,W),np.float32); m=np.ascontiguousarray(cam.M,np.float32); l=(lit(max(zs,1e-3)) if ltz is None else np.ascontiguousarray(ltz,np.float32)); rg=np.ascontiguousarray(RG)
    L.render(W,Hh,P(bg,u8),P(zb,fp),P(m,fp),P(l,fp),C.c_float(zs*ZS),P(rg,fp),len(rg),C.c_float(BASE),C.byref(pm),P(_h(ht),fp) if ht is not None else None)
    if sheet:
        z,col,al,rim,ra=sheet; L.sheet(P(m,fp),C.c_float(zs*ZS),C.c_float(z*ZS),(C.c_float*3)(*col),C.c_float(al),(C.c_float*3)(*rim),C.c_float(ra))
    o=np.empty((cam.H,cam.W,4),np.uint8); L.down(P(bg,u8),W,Hh,ss,P(o,u8)); return o,zb
def hat(x,y): return float(H[min(GH-1,max(0,int(y*GH/615))),min(GW-1,max(0,int(x*GW/975)))])
