"""Original winter bells track, written for each cut so chords change with the scenes. python3 music.py tall|wide"""
import sys, numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
from scipy.io import wavfile
SR=48000; M=sys.argv[1]; TALL=M=='tall'; DUR=29.0 if TALL else 66.0; BARS=24 if TALL else 54; E=DUR/(BARS*6)   # 6/8, E = one eighth note
N=int(DUR*SR); TAIL=int(3*SR); L=np.zeros(N+TAIL); R=np.zeros(N+TAIL); WL=np.zeros(N+TAIL); WR=np.zeros(N+TAIL); rng=np.random.RandomState(4)
f=lambda m:440*2**((m-69)/12)
def put(sig,t,g,pan=0.,wet=.3):
    i=int(max(0,t)*SR); j=min(len(L),i+len(sig)); s=sig[:j-i]*g; a=(pan+1)*np.pi/4; L[i:j]+=s*np.cos(a); R[i:j]+=s*np.sin(a); WL[i:j]+=s*np.cos(a)*wet; WR[i:j]+=s*np.sin(a)*wet
_b={}
def bell(m,bright=1.):
    """struck metal bar: nearly a pure tone, with overtones that die away fast"""
    k=(m,round(bright,2))
    if k not in _b:
        t=np.arange(int(2.6*SR))/SR; f0=f(m); d=1.5*(72/m)**1.6; s=np.exp(-t/(d*.62))*np.sin(2*np.pi*f0*t)+.16*bright*np.exp(-t/(d*.25))*np.sin(2*np.pi*2.0*f0*t)
        for r,a,dd in ((2.756,.13,.13),(5.404,.06,.05)):
            if f0*r<15000: s+=a*bright*np.exp(-t/dd)*np.sin(2*np.pi*f0*r*t)
        n=int(.0025*SR); s[:n]*=np.linspace(0,1,n)**.6; e=int(.25*SR); s[-e:]*=np.linspace(1,0,e); _b[k]=s
    return _b[k]
def pad(notes,dur):
    n=int((dur+1.6)*SR); t=np.arange(n)/SR; o=np.zeros((2,n))
    for m in notes:
        for c,det in ((0,-.055),(1,.055),(0,.02),(1,-.02)):
            f0=f(m+det); ph=rng.rand()*6.28
            for h in range(1,7): o[c]+=np.sin(2*np.pi*f0*h*t+ph*h)/h**2.1*.5
    env=np.clip(t/.9,0,1)**1.5*np.clip((dur+1.6-t)/1.6,0,1)**1.5; trem=1+.05*np.sin(2*np.pi*.23*t+1); return o*env*trem/len(notes)
def bass(m,dur): t=np.arange(int(dur*SR))/SR; s=(np.sin(2*np.pi*f(m)*t)+.35*np.sin(4*np.pi*f(m)*t)*np.exp(-t/.5))*np.exp(-t/1.1); a=int(.012*SR); s[:a]*=np.linspace(0,1,a); e=int(.2*SR); s[-e:]*=np.linspace(1,0,e); return s
hp=butter(4,5200,'hp',fs=SR,output='sos'); 
def jingle():
    t=np.arange(int(.22*SR))/SR; s=sosfilt(hp,rng.randn(len(t)))*np.exp(-t/.035)*.5
    for fr in (6230,7410,8890,10350,12100): s+=.12*np.sin(2*np.pi*fr*(1+.004*rng.randn())*t+rng.rand()*6)*np.exp(-t/.06)
    a=int(.003*SR); s[:a]*=np.linspace(0,1,a); return s
D,Bm,G,A,Em,Ds,Fm=[50,57,62,66],[47,54,59,62],[43,50,59,62],[45,52,57,61],[40,52,55,59],[54,57,62,66],[42,54,57,61]
if TALL: CH=[D,D,Bm,Bm,G,G,A,A, D,Ds,G,G,Em,Em,A,A, Bm,Bm,G,G,D,Ds,G,A]
else:    CH=[D,D,Bm,Bm,G,G,A,A]+[D,Ds,G,G,Em,Em,A,A]+[Bm,Fm,G,Ds,Em,G,A,A]+[D,D,Bm,Bm,G,G,A,A][:4]+[G,A]+[Bm,Bm,G,G,D,Ds,Em,A]+[D,Ds,G,G,Bm,Bm,Em,A]+[G,A,D,D][0:4]+[G,D]; CH=(CH+[D]*60)[:BARS]
assert len(CH)==BARS
# slow top line over the arpeggio: chord tones and neighbours, one or two notes a bar
TOP={0:(78,74),1:(81,None),2:(78,74),3:(76,None),4:(74,71),5:(74,None),6:(73,76),7:(76,None)}
def nearest(m,ch):
    pcs={x%12 for x in ch}; return min((m+d for d in range(-6,7) if (m+d)%12 in pcs),key=lambda v:abs(v-m))
for b,ch in enumerate(CH):
    t=b*6*E; pc=sorted({x%12 for x in ch}); up=[x for x in range(69,93) if x%12 in pc]; root=ch[0]; lift=.55+.45*min(1,b/3); last=(b==BARS-1 and not TALL)
    i0=[i for i,x in enumerate(up) if x%12==root%12][0]; arp=[up[min(len(up)-1,i0+k)] for k in ((0,1,2,3,2,1) if b%2==0 else (0,2,3,4,3,2))]
    if not last:
        for k,m in enumerate(arp): put(bell(m,.8),t+k*E+rng.randn()*.004,(.17 if k==0 else .115+.02*(k==3))*lift*(1+.06*rng.randn()),-.35+.14*k,.42)
    else: [put(bell(m,.7),t+i*.09,.15,-.3+.2*i,.6) for i,m in enumerate((62,66,69,74,78,81))]
    a_,b_=TOP[b%8]
    if b>=2 and not last:
        put(bell(nearest(a_,ch),1.),t,.21*lift,-.08,.55)
        if b_ and b>=4: put(bell(nearest(b_,ch),.9),t+3*E,.15*lift,-.02,.55)
    p=pad([x if x>=50 else x+12 for x in ch],6*E); n=min(p.shape[1],len(L)-int(t*SR)); i=int(t*SR); g=.115*min(1,.35+b/5)
    L[i:i+n]+=p[0,:n]*g; R[i:i+n]+=p[1,:n]*g; WL[i:i+n]+=p[0,:n]*g*.35; WR[i:i+n]+=p[1,:n]*g*.35
    if b>=2: put(bass(root if root>=43 else root+12,6*E),t,.20,0,.05)
    if (4<=b<BARS-1):
        for k in range(6): put(jingle(),t+k*E+rng.randn()*.003,(.034 if k in(0,3) else .015),(.5 if k%2 else -.5),.3)
# a rush of cold air as the land rises, and as the glass sheet climbs
def air(t0,d,g):
    n=int(d*SR); x=rng.randn(n); t=np.linspace(0,1,n); lo=sosfilt(butter(2,900,'lp',fs=SR,output='sos'),x); hi=sosfilt(butter(2,[900,3800],'bp',fs=SR,output='sos'),x); s=(lo*(1-t)*.7+hi*t)*np.sin(np.pi*np.clip(t*1.02,0,1))**2; put(s,t0,g,-.2,.5); put(np.roll(s,331),t0,g,.2,.5)
air(.05,2.3 if TALL else 3.0,.060); air(*((18.7,2.2) if TALL else (36.0,2.8)),.040)
if TALL: air(27.5,1.6,.035)
# room
t=np.arange(int(2.6*SR))/SR; lp=butter(1,5200,'lp',fs=SR,output='sos')
def ir(seed): r=np.random.RandomState(seed); x=sosfilt(lp,r.randn(len(t)))*np.exp(-t/.52); x[:int(.012*SR)]*=.1; return x/np.sqrt((x**2).sum())
L+=fftconvolve(WL,ir(1))[:len(L)]*.9; R+=fftconvolve(WR,ir(2))[:len(R)]*.9
if TALL: L[:TAIL]+=L[N:]; R[:TAIL]+=R[N:]          # the tail wraps round, so the Reel loops cleanly
o=np.stack([L[:N],R[:N]],1)
if TALL: e=int(.012*SR); o[:e]*=np.linspace(0,1,e)[:,None]; o[-e:]*=np.linspace(1,0,e)[:,None]
if not TALL: fo=int(2.2*SR); o[-fo:]*=np.linspace(1,0,fo)[:,None]**1.3; fi=int(.05*SR); o[:fi]*=np.linspace(0,1,fi)[:,None]
o=sosfilt(butter(2,32,'hp',fs=SR,output='sos'),o,axis=0); o[:,0]*=np.sqrt((o[:,1]**2).mean()/(o[:,0]**2).mean()); o/=np.abs(o).max()
wavfile.write(f'/home/claude/work/xmas/film/m_{M}.wav',SR,(o*.98*32767).astype(np.int16)); print(M,'peak',np.abs(o).max().round(3),'rms',20*np.log10(np.sqrt((o**2).mean())).round(1),'L/R balance',(np.sqrt((o[:,0]**2).mean())/np.sqrt((o[:,1]**2).mean())).round(2))
