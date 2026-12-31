"""One flower of 100 dots with 0 to 100 of them filled, 101 pictures on one sheet, for the birth-year lookup."""
from garden import *
F=220; C=10; R=11
p=Page(F*C,F*R); from matplotlib.collections import EllipseCollection
c=9.35; dot=13.6; u,v=flower(100,c); XA=[];XG=[];CA=[]
for n in range(101):
    x0,y0=(n%C)*F+F/2,(n//C)*F+F/2; P=np.column_stack([x0+u,y0+v]); XA.append(P[:n]); XG.append(P[n:]); CA+=[mix(CORE,RIM,(k/100)**.5) for k in range(n)]
XA=np.vstack(XA);XG=np.vstack(XG); print('radius',c*99.5**.5+dot/2,'of',F/2)
p.ax.add_collection(EllipseCollection(np.full(len(XA),dot),np.full(len(XA),dot),np.zeros(len(XA)),units='xy',offsets=XA,transOffset=p.ax.transData,fc=CA,ec='none'))
lw=2.3; dd=dot-lw; p.ax.add_collection(EllipseCollection(np.full(len(XG),dd),np.full(len(XG),dd),np.zeros(len(XG)),units='xy',offsets=XG,transOffset=p.ax.transData,fc='white',ec='#8b9b92',lw=lw*72/DPI))
p.save(OUT+'flowers_raw.png')
from PIL import Image
im=Image.open(OUT+'flowers_raw.png').convert('RGB').quantize(64,dither=Image.Dither.NONE); im.save(OUT+'flowers.png',optimize=True); import os; print(os.path.getsize(OUT+'flowers.png'))
