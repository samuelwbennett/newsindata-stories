"""The referees film.  python3 film.py tall|wide still f1,f2,...  |  film.py tall|wide run f0 f1 out.mp4"""
import sys, pickle, math, subprocess, os, numpy as np, cv2
from lib import *
cv2.setNumThreads(1)
MODE=sys.argv[1]; TALL=MODE=='tall'; LAY,PL=pickle.load(open(f'/home/claude/work/refsfilm/plates_{MODE}.pkl','rb')); W,H=LAY['W'],LAY['H']; X0,Y0,RH,CW,YD=(LAY[k] for k in ('X0','Y0','RH','CW','YD')); TX0,TY0,TCW,TRH=(LAY[k] for k in ('TX0','TY0','TCW','TRH'))
clamp=lambda x,a=0.,b=1.:max(a,min(b,x))
def ss(x,a,b): u=clamp((x-a)/(b-a)); return u*u*(3-2*u)
def out3(u): u=clamp(u); return 1-(1-u)**3
def back(u,c=1.5): u=clamp(u)-1; return 1+(c+1)*u**3+c*u*u
# ---------- timeline in frames; 16 frames to a beat, 64 to a bar ----------
if TALL: T=dict(hook=0,race=96,go=128,stop=304,four=312,grid=448,teams=640,outl=704,none=816,end=928,N=1024)
else:    T=dict(hook=0,race=128,go=160,stop=384,four=392,grid=576,hold=832,dpi=1024,play=1216,teams=1536,outl=1600,read=1728,none=1920,end=2112,N=2304)
N=T['N']
# ---------- grass ----------
rng=np.random.default_rng(8); S_=2048
def noise():
    f=np.zeros((S_,S_),np.float32)
    for k,a in ((512,.30),(128,.30),(32,.42)): f+=a*cv2.resize(rng.standard_normal((S_//(S_//k) if 0 else k,k)).astype(np.float32),(S_,S_),interpolation=cv2.INTER_CUBIC)
    b=rng.standard_normal((S_,S_)).astype(np.float32); b=cv2.GaussianBlur(b,(0,0),sigmaX=.7,sigmaY=3.2); b/=b.std(); f+=.95*b; f=f/f.std(); return np.clip(128+f*10.5,70,190).astype(np.uint8)
NZ=noise(); NZ3=cv2.merge([NZ]*3); PAD=cv2.copyMakeBorder(NZ3,0,H,0,W,cv2.BORDER_WRAP)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); vg=1.03-.27*(((xx/W-.5)*1.25)**2+((yy/H-.46)*1.12)**2)**.9*1.55; VG=cv2.merge([np.clip(vg*170,0,255).astype(np.uint8)]*3)
LIGHT,DARK,ENDZ,CHALK=np.array([12,124,86]),np.array([2,104,71]),np.array([0,70,49]),np.array([246,250,247])
HASH=[.085,.585,.765,.945] if TALL else [.10,.30,.70,.90]
def turf(px,x0,hash_=1.,line=1.,zone=1.,rows=0.):
    """grass seen from above: px pixels per yard, the goal line at x0"""
    x=(np.arange(W)+.5-x0)/px; band=np.floor(x/10).astype(int)%2; u=(x/10)%1; e=np.clip(np.minimum(u,1-u)*10*px/2.5,0,1)[:,None]; base=np.where(band[:,None]==0,LIGHT,DARK).astype(np.float32); mid=(LIGHT+DARK)/2; base=mid+(base-mid)*e
    if zone>0: z=(x<0)[:,None]*zone; base=base*(1-z)+ENDZ*z
    im=np.repeat(base[None].clip(0,255).astype(np.uint8),H,0); im=np.ascontiguousarray(im)
    if rows>0:
        for i in range(0,16,2): y=int(Y0+i*RH); im[y:y+int(RH)]=(im[y:y+int(RH)]*(1-.10*rows)).astype(np.uint8)
    lw=max(2.2,px*.17)
    def bar(cx,w,y0=0,y1=H,a=1.):   # a chalk line with soft edges
        l,r=cx-w/2,cx+w/2; i0,i1=max(0,int(l)),min(W,int(r)+1)
        for i in range(i0,i1):
            c=min(i+1,r)-max(i,l); c=max(0,min(1,c))*a
            if c>0: im[y0:y1,i]=(im[y0:y1,i]*(1-c)+CHALK*c).astype(np.uint8)
    for k in range(int(math.floor(-x0/px/10)),int(math.ceil((W-x0)/px/10))+1):
        cx=x0+k*10*px
        if -20<cx<W+20 and k>=0: bar(cx,lw*(1.8 if k==0 else 1),a=line if k else max(line,.95))
    if hash_>0 and px>9:
        for n in range(int(math.floor(-x0/px)),int(math.ceil((W-x0)/px))+1):
            if n>0 and n%10:
                for h in HASH: y=int(H*h); q=int(px*.55); bar(x0+n*px,lw*.8,y-q,y+q,hash_*.9)
    k=px/30 if px<30 else 1.; ox=int((-x0)%S_); tex=PAD[0:H,ox%S_:ox%S_+W] if ox%S_+W<=PAD.shape[1] else PAD[0:H,:W]
    im=cv2.multiply(im,tex,scale=1/128); return cv2.multiply(im,VG,scale=1/165)
# ---------- flags ----------
def bank():
    p='/home/claude/work/refsfilm/flags.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    r=np.random.default_rng(21); B=[]; k=0
    while len(B)<14:
        k+=1; z=sim(100+k,z0=float(r.uniform(6.6,7.6)),v=(float(r.uniform(-2.2,2.2)),float(r.uniform(-2.2,2.2)),float(r.uniform(-3,-1))),rot=tuple(r.uniform(0,6.28,3)),spin=tuple(r.uniform(-6,6,3)),frames=230)
        if not np.isfinite(z).all(): continue
        end=z[-1]; c=end[:,:2].mean(0); ext=end[:,:2].max(0)-end[:,:2].min(0)
        if ext.min()<.42: continue      # too bunched up to read as a flag
        land=int(np.argmax(z[:,:,2].min(1)<.02)); z=z-np.r_[c,0].astype(np.float32); B.append((z,land)); 
    pickle.dump(B,open(p,'wb')); return B
BK=bank()
def shadow(im,p,X,Y,s,Hc=9.,k=.42,ang=0.):   # the cloth's shadow on the grass
    z=p[:,2].mean(); 
    if z>6: return
    n=int(round(len(p)**.5)); ca,sa=math.cos(ang),math.sin(ang); x=p[:,0]*ca-p[:,1]*sa+p[:,2]*.34; y=p[:,0]*sa+p[:,1]*ca-p[:,2]*.42; q=4; u=(W/2+X+x*s)/q; v=(H/2-Y-y*s)/q; g=np.stack([u,v],1).reshape(n,n,2); m=np.zeros((H//q+1,W//q+1),np.uint8); st=2
    a=g[:-st:st,:-st:st]; b=g[:-st:st,st::st]; c=g[st::st,st::st]; d=g[st::st,:-st:st]; m_=min(len(a),len(b),len(c),len(d)); quads=np.stack([a,b,c,d],2).reshape(-1,4,2)
    ok=(quads[...,0].max(1)>-50)&(quads[...,0].min(1)<W/q+50)&(quads[...,1].max(1)>-50)&(quads[...,1].min(1)<H/q+50); quads=(quads[ok]*16).astype(np.int32)
    for w_ in quads: cv2.fillConvexPoly(m,w_,255,cv2.LINE_AA,4)
    sg=1.0+z*s/300*3.2; m=cv2.GaussianBlur(m,(0,0),sg); a=k*(1-min(1,z/6.5)*.72); full=cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR); ys=np.where(m.max(1)>2)[0]; xs=np.where(m.max(0)>2)[0]
    if len(ys)==0: return
    y0,y1,x0,x1=max(0,ys[0]*q-4),min(H,ys[-1]*q+8),max(0,xs[0]*q-4),min(W,xs[-1]*q+8); f=full[y0:y1,x0:x1]; lut=(255*(1-a*np.arange(256)/255)).astype(np.uint8); im[y0:y1,x0:x1]=cv2.multiply(im[y0:y1,x0:x1],cv2.merge([cv2.LUT(f,lut)]*3),scale=1/255)
def poses(k,f,land):   # moments inside the frame while the shutter is open, for motion blur. f is the film frame, land the frame it touches down
    z,l=BK[k]; t=l+(f-land)*4
    if t<-2: return None
    if t>l+75: return z[[int(clamp(t,0,len(z)-1))]]
    n=10 if t<l+3 else 5; q=np.clip(t+np.linspace(0,2.2,n),0,len(z)-1.001); i=q.astype(int); a=(q-i)[:,None,None].astype(np.float32); return z[i]*(1-a)+z[i+1]*a
def throw(im,k,f,land,X,Y,s,ang=0.,sh=True,ss_=2):
    p=poses(k,f,land)
    if p is None: return
    if sh: shadow(im,p[-1],X,Y,s,ang=ang)
    flag(im,p,X,Y,s,9.,ang,1.,ss_)
# little flags for the rows, drawn once from the same cloth
def small(px):
    out=[]
    for k in range(14):
        z,_=BK[k]
        for a in (0.,2.1,4.2):
            R=8; q=np.zeros((px*R,px*R,3),np.uint8); q2=np.full_like(q,255); p=z[-1:]; ext=max(np.ptp(p[0,:,0]),np.ptp(p[0,:,1])); c=(p[0,:,:2].max(0)+p[0,:,:2].min(0))/2; pp=(p-np.r_[c,0]).astype(np.float32); s=px*R*.80/ext
            flag(q,pp,0,0,s,1e4,a,1.,1); flag(q2,pp,0,0,s,1e4,a,1.,1); al=255-(q2.astype(int)-q).max(2).clip(0,255); im=np.dstack([q,al.astype(np.uint8)]).astype(np.float32)
            sh=cv2.GaussianBlur(np.roll(al.astype(np.float32),(int(R*1.6),int(R*1.1)),(0,1)),(0,0),R*1.0)*.50; a_=im[...,3:]/255; o=np.zeros_like(im); o[...,:3]=im[...,:3]+np.array([0,34,24],np.float32)*(sh[...,None]/255)*(1-a_); o[...,3]=im[...,3]+sh*(1-a_[...,0]); hi=cv2.resize(o,(px*2,px*2),interpolation=cv2.INTER_AREA); lo=cv2.resize(o,(px,px),interpolation=cv2.INTER_AREA); out.append((np.ascontiguousarray(hi.clip(0,255).astype(np.uint8)),np.ascontiguousarray(lo.clip(0,255).astype(np.uint8))))
    return out
FP=34 if TALL else 39; SM=small(FP)
RACE=LAY['race']; span=T['stop']-T['go']; r2=np.random.default_rng(4); LAND=[]
for i,(who,rate,n) in enumerate(RACE):
    for k in range(n):
        t=T['go']+10+(k+.5)/rate*(span-12)+r2.uniform(-3.5,3.5)*(0 if k==n-1 else 1)
        if TALL: x=X0+(k//2+.5)*2*YD; y=Y0+i*RH+(RH*.27 if k%2==0 else RH*.73)
        else: x=X0+(k+.5)*YD; y=Y0+(i+.5)*RH
        LAND.append((min(t,T['stop']),i,x+r2.uniform(-1.6,1.6),y+r2.uniform(-1.5,1.5),int(r2.integers(len(SM))),r2.uniform(-.5,.5),r2.uniform(.7,1.3)*r2.choice([-1,1]),n if k==n-1 else 0))
LAND.sort(key=lambda q:q[0]); FL=13
_c={}
def base_race():   # grass, names and yard numbers for the race, drawn once
    if 'race' not in _c:
        im=turf(YD,X0,0.,.62,1.,1.); a,x,y=PL['yards']; over(im,a,x,y,.92); _c['race']=im
    return _c['race']
_l=dict(f=-1,i=0,im=None)
def landed(f):     # the race with every flag that is already down; built up as the film runs
    if _l['im'] is None or f<_l['f']: _l.update(im=base_race().copy(),i=0)
    while _l['i']<len(LAND) and LAND[_l['i']][0]<=f:
        q=LAND[_l['i']]; hi,lo=SM[q[4]]; blit(_l['im'],hi,q[2],q[3],.5,q[5]); _l['i']+=1
    _l['f']=f; return _l['im'].copy()
def label(im,k,dy=0,a=1.):
    q,x,y=PL[k]
    if a>0: over(im,q,x,round(y+dy),a)
HX=(-60,30.) if TALL else (-120,44.)   # goal line and pixels per yard in the opening shot
HOOK=[(9,8,40,-330,330,.4),(13,16,-330,-560,300,2.0),(1,24,345,-640,290,1.1),(3,32,335,85,250,.2),(10,40,-250,-160,270,3.0),(11,48,405,845,215,.9),(4,56,150,-830,280,5.0)] if TALL else [(9,8,40,-330,300,.4),(13,16,-640,-330,270,2.0),(1,24,650,-300,270,1.1),(3,32,-760,300,230,.2),(10,40,760,330,240,3.0),(11,48,-120,400,220,.9),(4,56,330,-440,250,5.0)]
def hook(f):
    """the opening: grass from above, flags thrown in from over the camera"""
    im=turf(HX[1],HX[0]); 
    for k,l,X,Y,s,a in HOOK:
        if f>=l-3: throw(im,k,f,l,X,Y,s,a)
    label(im,'hook')
    for k,l,X,Y,s,a in HOOK:
        if f<l-3: throw(im,k,f,l,X,Y,s,a)
    return im
def race(f):
    t0=T['race']
    if f<T['go']:   # pull back from the opening shot until ten yards is ten flags
        u=ss(f,t0,T['go']-6); px=math.exp(math.log(HX[1])*(1-u)+math.log(YD)*u); gx=HX[0]+(X0-HX[0])*u; im=turf(px,gx,1-ss(u,.0,.6),1-.38*u,1.,ss(u,.6,1)) if u<1 else base_race().copy()
        if u<1: label(im,'yards',0,.92*ss(u,.75,1))
        for k,l,X,Y,s,a in HOOK:   # the opening flags shrink with the grass and are gone before the count starts
            if u<.55: wx=(W/2+X-HX[0])/HX[1]*px+gx-W/2; c=(H*.5-H/2); throw(im,k,f,l,wx,Y*px/HX[1],s*px/HX[1]*(1-ss(u,.2,.55)),a)
        label(im,'hook',-90*ss(f,t0,t0+14),1-ss(f,t0,t0+12))
    else: im=landed(f)
    a=ss(f,t0+16,t0+30); q,x,y=PL['names_w']; over(im,q,round(x-40*(1-a)),y,a)
    if f>=T['go']-4:
        for t,i,x,y,k,an,sp,n in LAND:      # flags still in the air
            if t-FL<f<t: u=(f-t+FL)/FL; e=1-(1-u)**1.6; h=1-e; blit(im,SM[k][0],x+h*(150 if TALL else 210),y-h*(210 if TALL else 190),.5*(1+2.3*h),an+sp*h*3,min(1,u*4))
        cnt=[0]*16; edge=[None]*16
        for t,i,x,y,k,an,sp,n in LAND:
            if t<=f: cnt[i]+=1; edge[i]=max(edge[i] or 0,x)
        four=ss(f,T['four'],T['four']+14)
        for i,(who,rate,n) in enumerate(RACE):
            if cnt[i]: s=PL['num_y' if cnt[i]==n else 'num_w'][cnt[i]]; over(im,s,round(edge[i]+(24 if TALL else 30)+(26 if TALL else 24)-s.shape[1]/2+4),round(Y0+(i+.5)*RH-s.shape[0]/2))
    label(im,'racelab',0,ss(f,t0+18,t0+32))
    if f>=T['four']:   # strictest four against the most lenient four
        u=ss(f,T['four'],T['four']+14); y0,y1=int(Y0+4*RH),int(Y0+12*RH); im[y0:y1]=cv2.addWeighted(im[y0:y1],1-.90*u,np.full_like(im[y0:y1],0)+np.array([0,58,41],np.uint8),.90*u,0)
        for k,(b,t,c) in enumerate((('b59','t59',.27),('b28','t28',.73))):
            v=back((f-T['four']-8-k*32)/10); a=ss(f,T['four']+8+k*32,T['four']+14+k*32)
            if a>0:
                if TALL: bx,by,tx=328,y0+(y1-y0)*c,468
                else: bx,by,tx=(500 if k==0 else 1190),(y0+y1)/2,(640 if k==0 else 1330)
                blit(im,PL[b],bx,by,max(.05,.6+.4*v),0,a); q=PL[t]; over(im,q,round(tx+20*(1-a)),round(by-q.shape[0]/2),a)
        c=ss(f,T['four'],T['four']+10); label(im,'race',-24*c,1-c); label(im,'four',24*(1-c),ss(f,T['four']+4,T['four']+16))
    else: label(im,'race',30*(1-ss(f,t0+14,t0+28)),ss(f,t0+14,t0+28))
    return im
# ---------- chart scenes ----------
def paged(k): return PL[k].copy()
def spot(im,rects,a):   # everything outside the rectangles fades toward white
    m=np.zeros((H,W),np.uint8)
    for x,y,w,h in rects: cv2.rectangle(m,(int(x),int(y)),(int(x+w)-1,int(y+h)-1),255,-1)
    fade(im,m,(255,255,255),.80*a)
def ring(im,x,y,w,h,a,lw=6,r=10):
    if a<=0: return
    q=im.copy(); 
    for (p0,p1) in (((x+r,y),(x+w-r,y)),((x+r,y+h),(x+w-r,y+h)),((x,y+r),(x,y+h-r)),((x+w,y+r),(x+w,y+h-r))): cv2.line(q,tuple(int(v*16) for v in p0),tuple(int(v*16) for v in p1),(19,36,27),lw,cv2.LINE_AA,4)
    for cx,cy,an in ((x+r,y+r,180),(x+w-r,y+r,270),(x+w-r,y+h-r,0),(x+r,y+h-r,90)): cv2.ellipse(q,(int(cx*16),int(cy*16)),(r*16,r*16),an,0,90,(19,36,27),lw,cv2.LINE_AA,4)
    im[:]=cv2.addWeighted(im,1-a,q,a,0) if a<1 else q
def swap(im,f,ks):   # ks: [(title, frame it arrives)], each one sliding up as the last leaves
    for i,(k,t) in enumerate(ks):
        nx=ks[i+1][1] if i+1<len(ks) else 1e9; a=(1. if i==0 else ss(f,t+4,t+16))*(1-ss(f,nx,nx+9)); dy=(0 if i==0 else 22*(1-ss(f,t+2,t+16)))-22*ss(f,nx,nx+9)
        if a>0: label(im,k,dy,a)
def grid(f):
    im=paged('grid')
    if not TALL and f>=T['hold']:      # one column at a time, with every ref's number still in view
        a1=ss(f,T['hold'],T['hold']+12)*(1-ss(f,T['dpi'],T['dpi']+12)); a2=ss(f,T['dpi'],T['dpi']+12); b=Y0+16*RH
        for c,a in ((5,a1),(10,a2)):
            if a>0: x=X0+c*CW; spot(im,[(x,Y0-74,CW,16*RH+78),(0,Y0,X0,16*RH),(0,b+14,W,H-b-14)],a); ring(im,x,Y0-2,CW,16*RH+4,a,6,12)
        swap(im,f,[('t_grid',0),('t_hold',T['hold']),('t_dpi',T['dpi'])]); return im
    label(im,'t_grid'); return im
def play(f):
    im=paged('play'); py0,py1=LAY['PY0'],LAY['PY1']; go=T['play']+44
    for i,(x,w,q) in enumerate(LAY['bars']):
        u=clamp((f-go-i*2)/46); u=1-(1-u)**3; v=100-(100-q)*u; y=py0-v/100*(py0-py1); xa,xb=round(x),round(x+w); yt=int(y); fr=1-(y-yt); im[yt+1:int(py0),xa:xb]=(255,210,31); im[yt,xa:xb]=(im[yt,xa:xb]*(1-fr)+np.array([255,210,31])*fr).astype(np.uint8); s=PL['pct'][int(math.floor(v+.5))]; over(im,s,round(x+w/2-s.shape[1]/2),round(y+34-s.shape[0]/2))
    a,x,y=PL['playax']; over(im,a,x,y); label(im,'t_play'); return im
def teams(f):
    im=paged('teams'); go=T['outl']
    for k,(a,cx,cy,r,t,v) in enumerate(PL['cells']):
        u=(f-go-k*4)/9
        if u>0: blit(im,a,cx,cy,1+.9*(1-out3(u)),0,min(1,u*3)) if u<1 else over(im,a,round(cx-a.shape[1]/2),round(cy-a.shape[0]/2))
    ks=[('t_teams',0),('t_none',T['none'])] if TALL else [('t_teams',0),('t_read',T['read']),('t_none',T['none'])]
    swap(im,f,ks); return im
END=[(9,22,-300,-420,300,.4),(13,30,330,-520,290,2.0),(1,38,-330,560,270,1.1),(3,14,300,620,280,.2)] if TALL else [(9,28,-700,-330,270,.4),(13,40,680,-340,260,2.0),(1,48,-690,320,240,1.1),(3,20,700,330,250,.2)]
def end(f):
    im=turf(HX[1],HX[0]); t=f-T['end']
    for k,l,X,Y,s,a in END: throw(im,k,t,l+6,X,Y,s,a)
    label(im,'end'); label(im,'url'); return im
SC=[('hook',hook),('race',race),('grid',grid)]+([] if TALL else [('play',play)])+[('teams',teams),('end',end)]
# ---------- the stadium card stunt between scenes ----------
def deck(xs,ys): return [(xs[i],ys[j],xs[i+1]-xs[i],ys[j+1]-ys[j],i,j) for i in range(len(xs)-1) for j in range(len(ys)-1)]
rd=lambda v:[int(round(x)) for x in v]
G1=deck(rd([0]+[X0+k*CW for k in range(12)]+[W]),rd([0]+[Y0+k*RH for k in range(17)]+[H]))
nx,ny=(16,32) if TALL else (32,16); G2=deck(rd([0]+[TX0+k*TCW for k in range(nx)]+[W]),rd([0]+[TY0+k*TRH for k in range(ny+1)]+[H]))
if not TALL: b=LAY['bars']; G3=deck(rd([0]+[q[0]-4 for q in b]+[W]),rd([0,LAY['PY1']]+[LAY['PY1']+(LAY['PY0']-LAY['PY1'])*k/8 for k in range(1,9)]+[H]))
G4=deck(rd(np.linspace(0,W,10 if TALL else 17)),rd(np.linspace(0,H,17 if TALL else 10)))
FLIP={'grid':(G1,lambda c,r:c*4+(r%2)*1.5,14,48+20),'teams':(G2,(lambda c,r:c*2+r*.8),12,64),'end':(G4,lambda c,r:(c+r)*.85,12,34)}
if not TALL: FLIP['play']=(G3,lambda c,r:c*1.9+(r%2)*1.5,13,56)
jit=np.random.default_rng(2)
def scene(f):
    cur=[k for k,_ in SC if f>=T[k]][-1]; fn=dict(SC); g=dict(SC)[cur]
    if cur in FLIP and f<T[cur]+FLIP[cur][3]:
        d,st,dur,_=FLIP[cur]; prev=[k for k,_ in SC][[k for k,_ in SC].index(cur)-1]; t=f-T[cur]; ph=np.array([ss(t,st(c,r),st(c,r)+dur) for *_,c,r in d],np.float32)
        if ph.min()<1:
            A=fn[prev](min(f,T[cur]-1)); B=g(f); im=np.empty_like(A); cards(im,A,B,[q[:4] for q in d],ph,(226,233,229)); return im
    return g(f)
if __name__=='__main__':
    if sys.argv[2]=='still':
        for f in (int(x) for x in sys.argv[3].split(',')): cv2.imwrite(f'/home/claude/work/refsfilm/s_{MODE}_{f:04d}.jpg',scene(f)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,92])
    else:
        a,b,o=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; tmp=o.replace('.mp4','.part.mp4')
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','30','-x264-params','threads=1',tmp],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(scene(f).tobytes())
        p.stdin.close(); assert p.wait()==0; os.replace(tmp,o)
