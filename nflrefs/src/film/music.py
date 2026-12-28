"""Original drumline and marimba track, written to the picture.  python3 music.py tall|wide"""
import sys, re, numpy as np
from scipy.signal import fftconvolve, butter, sosfilt, stft, istft
from scipy.io import wavfile
M=sys.argv[1]; TALL=M=='tall'; SR=48000
src=open('film.py').read(); T=eval(re.findall(r'if TALL: T=(dict\(.*?\))\n',src)[0] if TALL else re.findall(r'else:    T=(dict\(.*?\))\n',src)[0]); N=T['N']; DUR=N/30; n_=int(round(DUR*SR)); TAIL=4*SR
L,R,WL,WR=(np.zeros(n_+TAIL) for _ in range(4)); rng=np.random.RandomState(11); f_=lambda m:440*2**((m-69)/12)
def put(s,t,g,pan=0.,wet=.25):
    i=int(round(max(0,t)*SR)); j=min(len(L),i+len(s)); s=s[:j-i]*g; a=(pan+1)*np.pi/4; l,r=s*np.cos(a),s*np.sin(a); L[i:j]+=l; R[i:j]+=r; WL[i:j]+=l*wet; WR[i:j]+=r*wet
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'bp',fs=SR,output='sos'),x)
def hp(x,lo,o=2): return sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x)
def lp(x,hi,o=2): return sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x)
def tone(f0,t,glide=0.,tau=.01): return np.sin(2*np.pi*f0*(t+glide*tau*(1-np.exp(-t/tau)))+rng.rand()*.6)
norm=lambda x:x/np.abs(x).max()
# ---------- instruments, each built from its own ringing modes ----------
def snare(v):
    t=np.arange(int(.26*SR))/SR; f0=342*(1+.018*rng.randn()); b=sum(a*np.exp(-t/d)*tone(f0*k,t,.10,.006) for k,a,d in ((1,1,.042),(1.59,.62,.034),(2.14,.46,.028),(2.65,.30,.022),(3.16,.2,.017),(4.1,.14,.012)))
    w=bp(rng.randn(len(t)),1700,9800)*(np.exp(-t/(.030+.040*v))*.75+np.exp(-t/.012)*.6); c=hp(rng.randn(len(t)),3800)*np.exp(-t/.0016); return norm(b*.42+w*(.34+.30*v)+c*.34)*v
def snares(v): # six players, never exactly together
    o=np.zeros((2,int(.32*SR)))
    for k in range(6): s=SN[int(np.clip(round(v*4)-1,0,3))][rng.randint(5)]; d=int(abs(.0035+.0032*rng.randn())*SR); p=(-.62+.25*k+1)*np.pi/4; m=min(len(s),o.shape[1]-d); o[0,d:d+m]+=s[:m]*np.cos(p); o[1,d:d+m]+=s[:m]*np.sin(p)
    return o/4.2
def pair(o,t,g,wet=.22):
    i=int(round(max(0,t)*SR)); j=min(len(L),i+o.shape[1]); L[i:j]+=o[0,:j-i]*g; R[i:j]+=o[1,:j-i]*g; WL[i:j]+=o[0,:j-i]*g*wet; WR[i:j]+=o[1,:j-i]*g*wet
def bassdrum(k):
    t=np.arange(int(.55*SR))/SR; f0=(56,67,80,96,116)[k]; d=.17-.018*k; b=np.exp(-t/d)*tone(f0,t,.55,.016)+.42*np.exp(-t/(d*.55))*tone(f0*1.59,t,.4,.012)+.20*np.exp(-t/(d*.35))*tone(f0*2.3,t,.3,.01); c=bp(rng.randn(len(t)),700,3200)*np.exp(-t/.006); return norm(b+c*.34)
def tenor(k):
    t=np.arange(int(.42*SR))/SR; f0=(146,174,207,246,311,392)[k]; b=np.exp(-t/.105)*tone(f0,t,.14,.010)+.55*np.exp(-t/.070)*tone(f0*1.59,t,.12,.01)+.32*np.exp(-t/.045)*tone(f0*2.14,t,.1,.008)+.2*np.exp(-t/.03)*tone(f0*2.92,t); c=bp(rng.randn(len(t)),2200,7500)*np.exp(-t/.0035); return norm(b+c*.45)
def cymbal(d=2.6,dark=0.):
    m=int((d+.4)*SR); f,tt,Z=stft(rng.randn(m),SR,nperseg=1024,noverlap=768); tau=np.interp(f,[0,400,1500,5000,10000,16000,24000],[.25,.5,.95,.80,.50,.26,.15])*d/2.4; tilt=np.interp(f,[0,300,900,2600,6000,11000,17000,24000],[0,.05,.34,.85,1.,.62-.3*dark,.22,.02]); e=np.exp(-tt[None]/tau[:,None]); _,x=istft(Z*e*tilt[:,None],SR,nperseg=1024,noverlap=768); x=x[:m]; t=np.arange(len(x))/SR
    for fr in (412,587,743,911,1187,1523,1874,2390,2811,3377): x=x+.028*np.exp(-t/(.55*d/2.4))*np.sin(2*np.pi*fr*(1+.004*rng.randn())*t+rng.rand()*6)
    a=int(.0012*SR); x[:a]*=np.linspace(0,1,a); return norm(x)
def swell(d): x=cymbal(1.2,.4); m=int(d*SR); q=np.tile(x[:int(.35*SR)],int(np.ceil(d/.30))+2); z=hp(rng.randn(m),2500)*.5+bp(rng.randn(m),900,5200)*.6; u=np.linspace(0,1,m); return norm(z)*u**2.6
def hat(): t=np.arange(int(.07*SR))/SR; return norm(hp(rng.randn(len(t)),6500)*np.exp(-t/.013))
def rim(): t=np.arange(int(.2*SR))/SR; return norm(np.exp(-t/.030)*tone(812,t)*.7+np.exp(-t/.020)*tone(1710,t)*.5+bp(rng.randn(len(t)),2400,9000)*np.exp(-t/.022)*.9)
def marimba(m):
    f0=f_(m); d=.36*(262/f0)**.55; t=np.arange(int(min(1.6,d*6)*SR))/SR; s=np.exp(-t/d)*np.sin(2*np.pi*f0*t)+.20*np.exp(-t/(d*.22))*np.sin(2*np.pi*f0*3.93*t)+.05*np.exp(-t/(d*.09))*np.sin(2*np.pi*f0*9.3*t); c=lp(rng.randn(len(t)),1800)*np.exp(-t/.004)*.10; s+=c; a=int(.0012*SR); s[:a]*=np.linspace(0,1,a); e=int(.05*SR); s[-e:]*=np.linspace(1,0,e); return s
def vibes(m): f0=f_(m); t=np.arange(int(3.2*SR))/SR; s=np.exp(-t/1.15)*np.sin(2*np.pi*f0*t)+.13*np.exp(-t/.40)*np.sin(2*np.pi*f0*4*t); a=int(.003*SR); s[:a]*=np.linspace(0,1,a); e=int(.4*SR); s[-e:]*=np.linspace(1,0,e); return s
def low(m,d): t=np.arange(int(d*SR))/SR; s=(np.sin(2*np.pi*f_(m)*t)+.42*np.sin(4*np.pi*f_(m)*t)+.16*np.sin(6*np.pi*f_(m)*t)); a,e=int(.02*SR),int(.12*SR); env=np.exp(-t/(d*.9)); s=s*env; s[:a]*=np.linspace(0,1,a); s[-e:]*=np.linspace(1,0,e); return s
def whistle(d):   # a pea whistle: two close tones that flutter as the pea spins
    t=np.arange(int(d*SR))/SR; w=31+4*np.sin(2*np.pi*2.1*t); ph=2*np.pi*np.cumsum(w)/SR; am=.62+.38*np.sin(ph); fm=2870+95*np.sin(ph+.9); p=2*np.pi*np.cumsum(fm)/SR; s=(np.sin(p)+.55*np.sin(p*1.071+.4)+.10*np.sin(2*p))*am+bp(rng.randn(len(t)),2300,4200)*.35; a,e=int(.012*SR),int(.045*SR); s[:a]*=np.linspace(0,1,a); s[-e:]*=np.linspace(1,0,e); return norm(s)
def swish(d=.34): m=int(d*SR); u=np.linspace(0,1,m); x=lp(rng.randn(m),1400)*(1-u)+bp(rng.randn(m),700,3600)*u; return norm(x*np.sin(np.pi*np.clip(u*1.05,0,1))**2)
def thud(): t=np.arange(int(.16*SR))/SR; return norm(lp(rng.randn(len(t)),900)*np.exp(-t/.020)+np.exp(-t/.035)*tone(92,t,.5,.01)*.8)
SN=[[snare(v) for _ in range(5)] for v in (.25,.5,.75,1.)]; BD=[bassdrum(k) for k in range(5)]; TN=[tenor(k) for k in range(6)]; CR=[cymbal(2.8),cymbal(2.2,.5)]; CS=[cymbal(2.8),cymbal(2.2,.5)]; HT=[hat() for _ in range(5)]; RM=rim(); _m={}
fr=lambda f:f/30
def SNR(f,v,g=.50): pair(snares(v),fr(f)+.0008*rng.randn(),g*2.3)
def BAS(f,k,g=.62): put(BD[k],fr(f)+.0015*rng.randn(),g*.78,(-.5,-.25,0,.25,.5)[k],.16)
def BOOM(f,g=.55): [put(BD[k],fr(f)+.002*rng.randn(),g*.74*(.95-.08*k),(-.4,-.2,0,.2,.4)[k],.24) for k in range(5)]
def TEN(f,k,g=.30): put(TN[k],fr(f)+.0012*rng.randn(),g*1.15,.30-.12*k,.24)
def CRA(f,g=.26,k=0):
    g*=1.75; put(CR[k],fr(f),g,-.45,.35); put(CS[k],fr(f)+.003,g*.95,.45,.35)
def MAR(f,m,g=.17):
    if m not in _m: _m[m]=marimba(m)
    put(_m[m],fr(f)+.0015*rng.randn(),.66*g*(1+.08*rng.randn()),np.clip((m-69)/26,-.6,.6),.30)
CH=dict(Dm=(38,(62,65,69)),Bb=(34,(62,65,70)),F=(41,(60,65,69)),C=(36,(60,64,67)),Gm=(43,(62,67,70)),A=(33,(61,64,69)))
prog=(['Dm','Bb','F','C']*4) if TALL else (['Dm','Bb','F','C']*2+['Dm','Dm','Bb','Gm','F','C']+['Dm','Bb','F','C','Gm','A']*1+['Dm','Bb','F','C']*2+['Gm','Bb','F','C']+['Gm','A','Dm','Dm'])
prog=(prog+['Dm']*60)[:N//64]
SA=[1,.3,.3,.8,.3,.3,.9,.3,.3,.8,.3,.3,1,.3,.65,.3]; SB=[1,.28,.28,.28,.9,.28,.28,.28,1,.28,.85,.28,.85,.28,.28,.9]; SC=[.9,0,0,.3,0,0,.8,0,.3,0,.85,0,0,.3,.7,.3]
def level(f):   # how busy the drums are: 0 none, 1 light, 2 groove, 3 full
    if f<T['go']: return 0
    if f<T['stop']: return 3
    if f<T['grid']: return 1
    if TALL: return 2 if f<T['teams'] else 3 if f<T['none'] else 1 if f<T['end'] else 2
    return 2 if f<T['hold'] else 1 if f<T['dpi'] else 2 if f<T['play'] else 3 if f<T['play']+160 else 2 if f<T['teams'] else 3 if f<T['read'] else 1 if f<T['none'] else 2 if f<T['end'] else 0
for b in range(N//64):
    root,tri=CH[prog[b]]; F0=b*64; up=[tri[0],tri[1],tri[2],tri[0]+12,tri[1]+12,tri[2]+12]
    for s in range(16):
        f=F0+s*4; lv=level(f)
        if T['race']<=f<T['end']+(64 if TALL else 128) and not T['stop']<=f<T['stop']+16:    # marimbas run through everything after the opening
            pat=(0,3,2,4,1,3,2,5,0,3,2,4,1,4,3,2) if b%2==0 else (0,2,3,4,3,2,4,5,3,2,1,3,2,4,3,1); g=.150 if lv>=2 else .175; MAR(f,up[pat[s]]+(0 if lv!=3 else 0),g*(1.18 if s%4==0 else .86))
            if s in (0,8): MAR(f,root+24 if root+24<62 else root+12,.23)
        if lv==0: continue
        if lv==3:
            pt=SA if b%2==0 else SB; SNR(f,pt[s])
            if s in (6,14) or (b%4==3 and s>=12): SNR(f+2,.42)
            if s in (0,6,10): BOOM(f,.40 if s else .52)
            if s in (12,13,14,15): BAS(f,(4,3,2,1)[s-12],.50)
            if s in (3,4,8) and b%2: BAS(f,(2,3,1)[(3,4,8).index(s)],.42)
            if b%2 and s>=8: TEN(f,(5,4,3,2,4,3,1,0)[s-8],.24)
        elif lv==2:
            if SC[s]: SNR(f,SC[s],.40)
            if s in (0,10): BOOM(f,.44 if s==0 else .32)
            if s in (6,7,14,15): BAS(f,(3,2,2,1)[(6,7,14,15).index(s)],.40)
            if s%2==0: put(HT[rng.randint(5)],fr(f),.11 if s%4 else .16,.4,.1)
        else:
            if s in (0,): BOOM(f,.36)
            if s in (8,11,14): SNR(f,(.6,.35,.45)[(8,11,14).index(s)],.26)
            if s%4==2: put(HT[rng.randint(5)],fr(f),.12,.4,.1)
    if T['race']<=F0+32: put(low(root if root>=34 else root+12,2.05),fr(max(F0,T['race'])),.066,0,.05)
    if F0>=T['go'] and F0<T['end']+64: [put(vibes(m+12),fr(F0)+.012*i,.027,-.25+.25*i,.5) for i,m in enumerate(tri)]
# ---------- the opening: a whistle, then a hit as each flag lands ----------
put(whistle(.40),.0,.15,.05,.45)
hits=[8,16,24,32,40,48,56]
for i,f in enumerate(hits): put(swish(.30),fr(f)-.27,.10+.006*i,(-.5,.5)[i%2],.2); put(thud(),fr(f),.40,(0,-.5,.5)[i%3],.2); SNR(f,.6+.06*i,.50); BAS(f,(2,1,3,0,4,2,1)[i],.80)
BOOM(0,.50); BOOM(64,.55); pre=T['race']-64
for k in range(0,pre,4):
    f=64+k; TEN(f,(0,1,2,3,4,5,4,3,2,3,4,5,5,4,5,5)[(k//4)%16],.27); SNR(f,.35+.6*k/max(1,pre),.38)
CRA(T['race'],.27); BOOM(T['race'],.60); sw=swell(fr(T['go']-T['race'])); put(sw,fr(T['race']),.060,0,.3)
for k in range(0,T['go']-T['race'],8): BAS(T['race']+k,(0,1,2,3)[(k//8)%4],.42)
CRA(T['go'],.20,1)
span=T['stop']-T['go']
for k in range(0,span,2): SNR(T['go']+k,.18+.34*(k/span)**1.6,.16+.16*(k/span))      # a roll that builds while the flags pile up
q=T['stop']; BOOM(q,.66); CRA(q,.24); SNR(q,1.,.60)
for f in (T['four']+8,T['four']+40): BOOM(f,.72); put(RM,fr(f),.30,0,.4); CRA(f,.17,1)
# ---------- cards turning, one soft tick to a column, moving across the room ----------
def turn(f0,cols,step,g=.10):
    for c in range(cols): t=np.arange(int(.05*SR))/SR; x=bp(rng.randn(len(t)),1500,6500)*np.exp(-t/.008); put(norm(x),fr(f0+c*step+5),g,-.7+1.4*c/max(1,cols-1),.2)
CRA(T['grid'],.27); BOOM(T['grid'],.60); turn(T['grid'],13,4)
for c in range(12): TEN(T['grid']+4+c*4,(5,4,3,2,1,0)[c%6],.22)
CRA(T['teams'],.27); BOOM(T['teams'],.60); turn(T['teams'],17 if TALL else 33,2,.085)
for k in range(11): put(RM,fr(T['outl']+k*4+3),.24,-.5+.1*k,.35); SNR(T['outl']+k*4+3,.95,.44)
CRA(T['outl']+48,.20,1); BOOM(T['none'],.52); CRA(T['none'],.13,1)
if not TALL:
    for k in ('hold','dpi','read'): BOOM(T[k],.50); CRA(T[k],.12,1)
    CRA(T['play'],.27); BOOM(T['play'],.6); turn(T['play'],22,1.9,.085); d=T['play']+44
    for i in range(20): TEN(d+2*i+16,max(0,5-i//4),.17)
    BOOM(d+88,.60); CRA(d+88,.18,1)
e=T['end']; CRA(e,.30); BOOM(e,.64); turn(e,12,2,.08)
for i,l in enumerate((20,28,36,44) if TALL else (26,34,46,54)): put(swish(.30),fr(e+l)-.27,.05,(-.5,.5)[i%2],.2); put(thud(),fr(e+l),.22,(-.4,.4)[i%2],.2)
if TALL:                                                       # the last bar rolls into the whistle, so the Reel loops
    for k in range(0,32,2): SNR(N-32+k,.25+.6*k/32,.22+.18*k/32)
    for k in range(4): BAS(N-16+4*k,3-k,.50)
else:
    for f in (e+64,e+80,e+96): BOOM(f,.62); SNR(f,1.,.55)
    CRA(e+96,.34); put(RM,fr(e+96),.30,0,.5); [put(vibes(m),fr(e+96)+.01*i,.09,-.4+.2*i,.6) for i,m in enumerate((50,57,62,65,69,74))]; put(low(38,3.2),fr(e+96),.16,0,.1)
# ---------- an open-air room, then a gentle limiter ----------
t=np.arange(int(1.9*SR))/SR
def ir(seed): r=np.random.RandomState(seed); x=lp(r.randn(len(t)),5200,1)*np.exp(-t/.34); x[:int(.018*SR)]*=.08; [x.__setitem__(slice(int(d*SR),int(d*SR)+40),x[int(d*SR):int(d*SR)+40]+g*r.randn(40)*3) for d,g in ((.023,1),(.041,.8),(.067,.6),(.093,.4))]; return x/np.sqrt((x**2).sum())
L+=fftconvolve(WL,ir(1))[:len(L)]*.75; R+=fftconvolve(WR,ir(2))[:len(R)]*.75
if TALL: L[:TAIL]+=L[n_:]; R[:TAIL]+=R[n_:]
o=np.stack([L[:n_],R[:n_]],1); o=sosfilt(butter(2,30,'hp',fs=SR,output='sos'),o,axis=0)
if not TALL: fo=int(1.0*SR); o[-fo:]*=np.linspace(1,0,fo)[:,None]**1.4
o/=np.percentile(np.abs(o),99.93); o=np.tanh(o*.95)*.92
if TALL: k=int(.004*SR); o[:k]*=np.linspace(0,1,k)[:,None]; o[-k:]*=np.linspace(1,0,k)[:,None]
pk=np.abs(o).max(); o*=min(1,.89/pk); wavfile.write(f'm_{M}.wav',SR,(o*32767).astype(np.int16)); print(M,'seconds',round(len(o)/SR,3),'peak',round(np.abs(o).max(),3),'rms dB',round(20*np.log10(np.sqrt((o**2).mean())),1),'L/R',round(np.sqrt((o[:,0]**2).mean()/(o[:,1]**2).mean()),2))
