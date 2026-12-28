"""Bindings for film.c, and the cloth flags."""
import ctypes, numpy as np, os
L=ctypes.CDLL('/home/claude/work/refsfilm/libfilm.so'); P=lambda a: a.ctypes.data_as(ctypes.c_void_p); F=ctypes.c_float; I=ctypes.c_int
def sim(seed,z0=7.,v=(0,0,-2.),rot=(0,0,0),spin=(0,0,0),ball=1.6,drag=9.,bend=2e-5,n=37,frames=200,hz=120.,sub=10):
    q=np.array([z0,*v,*rot,*spin,ball,drag,bend],np.float32); o=np.zeros((frames,n*n,3),np.float32); L.sim(I(n),I(frames),I(sub),F(hz),ctypes.c_uint32(seed),P(q),P(o)); return o
def flag(img,poses,X,Y,s,Hc=9.,ang=0.,op=1.,SS=2):
    """X, Y: where the flag's own origin sits, in pixels from the middle of the picture (Y up); s: pixels per flag width on the grass"""
    p=np.ascontiguousarray(poses,np.float32); ns=len(p); n=int(round(p.shape[1]**.5)); H,W=img.shape[:2]; L.flag(I(W),I(H),P(img),I(n),I(ns),P(p),F(X),F(Y),F(s),F(Hc),F(ang),F(op),I(SS))
def over(img,src,x=0,y=0,a=1.): H,W=img.shape[:2]; h,w=src.shape[:2]; L.over(I(W),I(H),P(img),I(w),I(h),P(src),I(int(x)),I(int(y)),I(int(round(a*256))))
def blit(img,src,x,y,sc=1.,an=0.,a=1.): H,W=img.shape[:2]; h,w=src.shape[:2]; L.blit(I(W),I(H),P(img),I(w),I(h),P(src),F(x),F(y),F(sc),F(an),F(a))
def cards(img,A,B,rc,ph,bg=(233,238,235)):
    H,W=img.shape[:2]; rc=np.ascontiguousarray(rc,np.float32); ph=np.ascontiguousarray(ph,np.float32); b=np.array(bg,np.uint8); L.cards(I(W),I(H),P(img),P(A),P(B),I(len(ph)),P(rc),P(ph),P(b))
def fade(img,mask,col,a): H,W=img.shape[:2]; c=np.array(col,np.uint8); L.fade(I(W),I(H),P(img),P(mask),P(c),I(int(round(a*256))))
