// Penalty-flag cloth and fast picture mixing for the referees film.  gcc -O3 -march=native -ffast-math -shared -fPIC -o libfilm.so film.c -lm
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef uint8_t u8;
static inline float mn(float a,float b){return a<b?a:b;} static inline float mx(float a,float b){return a>b?a:b;} static inline float cl(float a){return a<0?0:a>1?1:a;}
static uint32_t rs; static inline float rnd(void){ rs^=rs<<13; rs^=rs>>17; rs^=rs<<5; return (rs>>8)*(1.f/16777216.f); }
// ---------- cloth: n x n points, one unit wide, a weight sewn into the middle, thrown from height z0 onto grass at z=0
typedef struct {int a,b; float r,c;} Con;
void sim(int n,int frames,int sub,float hz,uint32_t seed,const float*q,float*out){
  int N=n*n; float h=1.f/(n-1),dt=1.f/(hz*sub); rs=seed*2654435761u+12345u; for(int i=0;i<9;i++) rnd();
  float *x=calloc(N*3,4),*p=calloc(N*3,4),*v=calloc(N*3,4),*im=calloc(N,4),*nr=calloc(N*3,4); Con*C=malloc(sizeof(Con)*N*8); int nc=0;
  #define ID(i,j) ((j)*n+(i))
  for(int j=0;j<n;j++) for(int i=0;i<n;i++){ int k=ID(i,j);
    if(i+1<n) C[nc++]=(Con){k,ID(i+1,j),h,0}; if(j+1<n) C[nc++]=(Con){k,ID(i,j+1),h,0};
    if(i+1<n&&j+1<n){ C[nc++]=(Con){k,ID(i+1,j+1),h*1.41421356f,2e-6f}; C[nc++]=(Con){ID(i+1,j),ID(i,j+1),h*1.41421356f,2e-6f}; }
    if(i+2<n) C[nc++]=(Con){k,ID(i+2,j),2*h,q[12]}; if(j+2<n) C[nc++]=(Con){k,ID(i,j+2),2*h,q[12]}; }
  for(int i=nc-1;i>0;i--){ int j=(int)(rnd()*(i+1)); if(j>i)j=i; Con t=C[i]; C[i]=C[j]; C[j]=t; }          // random order, so no direction is favored
  float cx=cosf(q[4]),sx=sinf(q[4]),cy=cosf(q[5]),sy=sinf(q[5]),cz=cosf(q[6]),sz=sinf(q[6]); float m0=1.f/N; int c0=n/2; float a1=rnd()*6.28f,a2=rnd()*6.28f,a3=rnd()*6.28f;
  for(int j=0;j<n;j++) for(int i=0;i<n;i++){ int k=ID(i,j); float X=i*h-.5f,Y=j*h-.5f,Z=.10f*sinf(5.1f*X+a1)*cosf(4.3f*Y+a2)+.05f*sinf(9.f*(X+Y)+a3); X*=.93f; Y*=.93f;
    float y1=Y*cx-Z*sx,z1=Y*sx+Z*cx,x1=X*cy+z1*sy,z2=-X*sy+z1*cy,x2=x1*cz-y1*sz,y2=x1*sz+y1*cz; x[3*k]=x2; x[3*k+1]=y2; x[3*k+2]=q[0]+z2;
    v[3*k]=q[1]+q[8]*z2-q[9]*y2; v[3*k+1]=q[2]+q[9]*x2-q[7]*z2; v[3*k+2]=q[3]+q[7]*y2-q[8]*x2; int di=i-c0,dj=j-c0; float w=m0; if(di*di+dj*dj<=2) w+=q[10]/9; im[k]=m0/w; }
  int HS=8192; int*hd=malloc(4*HS),*nx=malloc(4*N); float th=.92f*h,g=-24.5f;
  for(int f=0;f<frames;f++){ memcpy(out+(size_t)f*N*3,x,N*12);
    for(int s=0;s<sub;s++){ float t=(f*sub+s)*dt;
      memset(nr,0,N*12);
      for(int j=0;j+1<n;j++) for(int i=0;i+1<n;i++){ int a=ID(i,j),b=ID(i+1,j),c=ID(i,j+1),d=ID(i+1,j+1); float ux=x[3*d]-x[3*a],uy=x[3*d+1]-x[3*a+1],uz=x[3*d+2]-x[3*a+2],wx=x[3*c]-x[3*b],wy=x[3*c+1]-x[3*b+1],wz=x[3*c+2]-x[3*b+2]; float A=uy*wz-uz*wy,B=uz*wx-ux*wz,D=ux*wy-uy*wx; int id[4]={a,b,c,d}; for(int k=0;k<4;k++){ nr[3*id[k]]+=A; nr[3*id[k]+1]+=B; nr[3*id[k]+2]+=D; } }
      for(int k=0;k<N;k++){ float*V=v+3*k,*X=x+3*k,*M=nr+3*k; float l=1/sqrtf(M[0]*M[0]+M[1]*M[1]+M[2]*M[2]+1e-20f); float a=M[0]*l,b=M[1]*l,c=M[2]*l; V[2]+=g*dt;
        float wx=1.1f*sinf(3.f*X[1]+7.f*t+a1),wy=1.1f*sinf(3.4f*X[0]+6.1f*t+a2),wz=.7f*sinf(2.7f*(X[0]+X[1])+8.f*t+a3); float vn=(V[0]-wx)*a+(V[1]-wy)*b+(V[2]-wz)*c; float d=q[11]*dt*im[k]*vn; if(d>.5f*fabsf(vn))d=.5f*vn; if(d<-.5f*fabsf(vn))d=.5f*vn;
        V[0]-=d*a; V[1]-=d*b; V[2]-=d*c; float is=1-.35f*dt*im[k]; V[0]*=is; V[1]*=is; V[2]*=is; for(int e=0;e<3;e++) p[3*k+e]=X[e]+dt*V[e]; }
      float idt2=1/(dt*dt);
      for(int pass=0;pass<2;pass++) for(int e=0;e<nc;e++){ Con*o=C+e; float*A=p+3*o->a,*B=p+3*o->b; float dx=A[0]-B[0],dy=A[1]-B[1],dz=A[2]-B[2],l=sqrtf(dx*dx+dy*dy+dz*dz)+1e-12f,wa=im[o->a],wb=im[o->b]; float lam=(l-o->r)/((wa+wb+o->c*idt2)*l); A[0]-=lam*wa*dx; A[1]-=lam*wa*dy; A[2]-=lam*wa*dz; B[0]+=lam*wb*dx; B[1]+=lam*wb*dy; B[2]+=lam*wb*dz; }
      if(s%2==0){ memset(hd,-1,4*HS); float ic=1/th;
        #define KEY(i,j,k) (((uint32_t)((i)*73856093)^(uint32_t)((j)*19349663)^(uint32_t)((k)*83492791))&(HS-1))
        for(int k=0;k<N;k++){ int i=(int)floorf(p[3*k]*ic),j=(int)floorf(p[3*k+1]*ic),l=(int)floorf(p[3*k+2]*ic); uint32_t K=KEY(i,j,l);
          for(int a=-1;a<=1;a++) for(int b=-1;b<=1;b++) for(int c=-1;c<=1;c++) for(int m=hd[KEY(i+a,j+b,l+c)];m>=0;m=nx[m]){ int di=abs(k%n-m%n),dj=abs(k/n-m/n); if(di<=2&&dj<=2) continue; float dx=p[3*k]-p[3*m],dy=p[3*k+1]-p[3*m+1],dz=p[3*k+2]-p[3*m+2],r2=dx*dx+dy*dy+dz*dz; if(r2>=th*th||r2<1e-14f) continue; float r=sqrtf(r2),c=.30f*(th-r)/r; p[3*k]+=c*dx; p[3*k+1]+=c*dy; p[3*k+2]+=c*dz; p[3*m]-=c*dx; p[3*m+1]-=c*dy; p[3*m+2]-=c*dz; }
          nx[k]=hd[K]; hd[K]=k; } }
      for(int k=0;k<N;k++){ if(p[3*k+2]<.006f){ p[3*k+2]=.006f; p[3*k]=x[3*k]+(p[3*k]-x[3*k])*.35f; p[3*k+1]=x[3*k+1]+(p[3*k+1]-x[3*k+1])*.35f; }
        float damp=x[3*k+2]<.25f?.994f:1.f; for(int e=0;e<3;e++){ float V=(p[3*k+e]-x[3*k+e])/dt*damp; if(V>40)V=40; if(V<-40)V=-40; v[3*k+e]=V; x[3*k+e]=p[3*k+e]; } } } }
  free(x);free(p);free(v);free(im);free(nr);free(C);free(hd);free(nx); }
// ---------- draw one flag seen from straight above; ns poses are averaged for motion blur.  img is RGB
static const float RMP[6][4]={{0,.36f,.335f,.03f},{.28f,.62f,.545f,.045f},{.52f,.87f,.745f,.065f},{.74f,1.f,.835f,.125f},{.90f,1.f,.905f,.34f},{1.f,1.f,.965f,.70f}};
static inline void ramp(float t,float*o){ t=cl(t); int i=0; while(i<4&&t>RMP[i+1][0]) i++; float u=(t-RMP[i][0])/(RMP[i+1][0]-RMP[i][0]); for(int k=0;k<3;k++) o[k]=RMP[i][k+1]+(RMP[i+1][k+1]-RMP[i][k+1])*u; }
void flag(int W,int H,u8*img,int n,int ns,const float*P,float X,float Y,float s,float Hc,float ang,float op,int SS){
  int N=n*n; float ca=cosf(ang),sa=sinf(ang); float*Q=malloc(ns*N*12); float bx0=1e9,by0=1e9,bx1=-1e9,by1=-1e9;
  for(int k=0;k<ns*N;k++){ const float*a=P+3*k; float z=mn(a[2],Hc*.93f),f=s*Hc/(Hc-z); float x=a[0]*ca-a[1]*sa+X/s,y=a[0]*sa+a[1]*ca+Y/s; float px=W*.5f+x*f,py=H*.5f-y*f; Q[3*k]=px; Q[3*k+1]=py; Q[3*k+2]=z; bx0=mn(bx0,px); bx1=mx(bx1,px); by0=mn(by0,py); by1=mx(by1,py); }
  int x0=(int)mx(0,floorf(bx0)-1),x1=(int)mn(W-1,ceilf(bx1)+1),y0=(int)mx(0,floorf(by0)-1),y1=(int)mn(H-1,ceilf(by1)+1); if(x0>x1||y0>y1){ free(Q); return; }
  int w=x1-x0+1,h=y1-y0+1,ww=w*SS,hh=h*SS; float*acc=calloc((size_t)w*h*4,4),*Z=malloc((size_t)ww*hh*4),*A=malloc((size_t)ww*hh*20),*nr=malloc(N*12);
  for(int k=0;k<ns;k++){ const float*q=Q+(size_t)k*N*3,*p3=P+(size_t)k*N*3; memset(nr,0,N*12); for(size_t i=0;i<(size_t)ww*hh;i++) Z[i]=-1e9f;
    for(int j=0;j+1<n;j++) for(int i=0;i+1<n;i++){ int a=j*n+i,b=a+1,c=a+n,d=c+1; const float*pa=p3+3*a,*pb=p3+3*b,*pc=p3+3*c,*pd=p3+3*d; float ux=pd[0]-pa[0],uy=pd[1]-pa[1],uz=pd[2]-pa[2],wx=pc[0]-pb[0],wy=pc[1]-pb[1],wz=pc[2]-pb[2]; float A0=uy*wz-uz*wy,B=uz*wx-ux*wz,D=ux*wy-uy*wx; int id[4]={a,b,c,d}; for(int e=0;e<4;e++){ nr[3*id[e]]+=A0; nr[3*id[e]+1]+=B; nr[3*id[e]+2]+=D; } }
    for(int j=0;j+1<n;j++) for(int i=0;i+1<n;i++) for(int tr=0;tr<2;tr++){ int a=j*n+i,id[3]={a+1,a+n,tr?a+n+1:a}; float X_[3],Y_[3]; for(int e=0;e<3;e++){ X_[e]=(q[3*id[e]]-x0)*SS; Y_[e]=(q[3*id[e]+1]-y0)*SS; }
      float ar=(X_[1]-X_[0])*(Y_[2]-Y_[0])-(Y_[1]-Y_[0])*(X_[2]-X_[0]); if(fabsf(ar)<1e-6f) continue; float ia=1/ar; int u0=(int)mx(0,floorf(mn(X_[0],mn(X_[1],X_[2])))),u1=(int)mn(ww-1,ceilf(mx(X_[0],mx(X_[1],X_[2])))),v0=(int)mx(0,floorf(mn(Y_[0],mn(Y_[1],Y_[2])))),v1=(int)mn(hh-1,ceilf(mx(Y_[0],mx(Y_[1],Y_[2]))));
      for(int y=v0;y<=v1;y++) for(int x=u0;x<=u1;x++){ float px=x+.5f,py=y+.5f; float a0=((X_[1]-px)*(Y_[2]-py)-(Y_[1]-py)*(X_[2]-px))*ia; if(a0<0) continue; float a1=((X_[2]-px)*(Y_[0]-py)-(Y_[2]-py)*(X_[0]-px))*ia; if(a1<0) continue; float a2=1-a0-a1; if(a2<0) continue;
        float z=a0*q[3*id[0]+2]+a1*q[3*id[1]+2]+a2*q[3*id[2]+2]; size_t o=(size_t)y*ww+x; if(z<=Z[o]) continue; Z[o]=z; float*B=A+5*o; for(int e=0;e<3;e++) B[e]=a0*nr[3*id[0]+e]+a1*nr[3*id[1]+e]+a2*nr[3*id[2]+e];
        float u=a0*(id[0]%n)+a1*(id[1]%n)+a2*(id[2]%n),v=a0*(id[0]/n)+a1*(id[1]/n)+a2*(id[2]/n); B[3]=u/(n-1); B[4]=v/(n-1); } }
    float R=s*SS*.075f; 
    #pragma omp parallel for schedule(dynamic,16)
    for(int y=0;y<hh;y++) for(int x=0;x<ww;x++){ size_t o=(size_t)y*ww+x; if(Z[o]<-1e8f) continue; float*B=A+5*o; float l=1/sqrtf(B[0]*B[0]+B[1]*B[1]+B[2]*B[2]+1e-20f); float nx=(B[0]*ca-B[1]*sa)*l,ny=(B[0]*sa+B[1]*ca)*l,nz=B[2]*l; float bk=nz<0?1:0; if(bk){nx=-nx;ny=-ny;nz=-nz;}
      float d=nx*-.46f+ny*.56f+nz*.69f; float dif=cl((d+.22f)/1.22f); float hx=-.249f,hy=.303f,hz=.920f; float sp=mx(0,nx*hx+ny*hy+nz*hz); sp=sp*sp; sp=sp*sp; sp=sp*sp; sp=sp*sp;
      float oc=0; for(int e=0;e<12;e++){ float r=R*sqrtf((e+.5f)/12),t=e*2.399963f+((x*7+y*13)&15)*.39f; int sx=x+(int)(r*cosf(t)),sy=y+(int)(r*sinf(t)); if(sx<0||sy<0||sx>=ww||sy>=hh) continue; float zs=Z[(size_t)sy*ww+sx]; if(zs<-1e8f) continue; float dz=(zs-Z[o])/.07f; if(dz>.12f) oc+=mn(1,dz)*(dz<4?1:.4f); } oc/=12;
      float ed=mn(mn(B[3],1-B[3]),mn(B[4],1-B[4])); float hem=ed<.052f?(ed>.040f?-.13f:.035f):0; float wv=.014f*sinf(B[3]*330.f)*sinf(B[4]*330.f);
      float t=(.14f+.66f*dif)*(1-.62f*oc)+.17f*sp+hem+wv-.05f*bk; float c[3]; ramp(t,c); float*D=acc+4*((size_t)(y/SS)*w+x/SS); 
      #pragma omp critical
      { D[0]+=c[0]; D[1]+=c[1]; D[2]+=c[2]; D[3]+=1; } } }
  float q=op/(ns*SS*SS); for(int y=0;y<h;y++) for(int x=0;x<w;x++){ float*D=acc+4*((size_t)y*w+x); if(D[3]<=0) continue; float a=D[3]*q; u8*o=img+3*((size_t)(y+y0)*W+x+x0); for(int e=0;e<3;e++) o[e]=(u8)(o[e]*(1-a)+D[e]*q*255.f+.5f); }
  free(Q);free(acc);free(Z);free(A);free(nr); }
// ---------- picture mixing.  sources are premultiplied RGBA, the page is RGB
void over(int W,int H,u8*d,int w,int h,const u8*s,int X,int Y,int al){ if(al<=0) return; int x0=X<0?-X:0,y0=Y<0?-Y:0,x1=X+w>W?W-X:w,y1=Y+h>H?H-Y:h;
  for(int y=y0;y<y1;y++){ const u8*S=s+4*((size_t)y*w+x0); u8*D=d+3*((size_t)(y+Y)*W+x0+X); for(int x=x0;x<x1;x++,S+=4,D+=3){ int a=S[3]*al; if(!a) continue; int k=65280-a; for(int e=0;e<3;e++){ int v=S[e]*al*255+D[e]*k; D[e]=(u8)((v+32640)/65280>255?255:(v+32640)/65280); } } } }   // al is 0 to 256
void blit(int W,int H,u8*d,int w,int h,const u8*s,float X,float Y,float sc,float an,float al){ if(al<=0||sc<=0) return; float c=cosf(an)/sc,q=sinf(an)/sc,r=.5f*sc*sqrtf((float)w*w+h*h)+1; int x0=(int)mx(0,floorf(X-r)),x1=(int)mn(W-1,ceilf(X+r)),y0=(int)mx(0,floorf(Y-r)),y1=(int)mn(H-1,ceilf(Y+r)); int m=sc<.7f?2:1; float st=1.f/m,wt=al/(m*m);
  for(int y=y0;y<=y1;y++) for(int x=x0;x<=x1;x++){ float o[4]={0}; for(int k=0;k<m*m;k++){ float dx=x+(k%m+.5f)*st-X,dy=y+(k/m+.5f)*st-Y; float u=dx*c+dy*q+w*.5f-.5f,v=-dx*q+dy*c+h*.5f-.5f; if(u<0||v<0||u>=w-1||v>=h-1) continue; int i=(int)u,j=(int)v; float a=u-i,b=v-j; const u8*p=s+4*((size_t)j*w+i),*z=p+4*w; float w0=(1-a)*(1-b),w1=a*(1-b),w2=(1-a)*b,w3=a*b; for(int e=0;e<4;e++) o[e]+=p[e]*w0+p[e+4]*w1+z[e]*w2+z[e+4]*w3; }
    if(o[3]<=0) continue; float a=1-o[3]*wt/255.f; u8*D=d+3*((size_t)y*W+x); for(int e=0;e<3;e++) D[e]=(u8)mn(255,D[e]*a+o[e]*wt+.5f); } }
// cards that turn over like a stadium card stunt.  ph 0 shows picture A, ph 1 shows picture B
void cards(int W,int H,u8*d,const u8*A,const u8*B,int nk,const float*rc,const float*ph,const u8*bg){
  for(int k=0;k<nk;k++){ int X=(int)rc[4*k],Y=(int)rc[4*k+1],w=(int)rc[4*k+2],h=(int)rc[4*k+3]; float t=ph[k]; const u8*S=t<.5f?A:B; if(X<0){w+=X;X=0;} if(Y<0){h+=Y;Y=0;} if(X+w>W)w=W-X; if(Y+h>H)h=H-Y; if(w<=0||h<=0) continue;
    if(t<=0||t>=1){ for(int y=0;y<h;y++) memcpy(d+3*((size_t)(Y+y)*W+X),S+3*((size_t)(Y+y)*W+X),3*w); continue; }
    float c=fabsf(cosf(t*3.14159265f)); if(c<.015f)c=.015f; float sh=t<.5f?.62f+.38f*c:.80f+.20f*c; float hw=w*.5f*c,cx=w*.5f,pin=.10f*(1-c)*mn(1,60.f/h);       // the far edge looks a little shorter
    for(int y=0;y<h;y++){ u8*D=d+3*((size_t)(Y+y)*W+X); float v=(y+.5f)/h-.5f; for(int x=0;x<w;x++){ float r=(x+.5f-cx)/hw,cov=cl(hw-fabsf(x+.5f-cx)+.5f); float sq=1-pin*(t<.5f?r:-r)*.5f-pin*.5f; float vv=v/sq; float cv=cov*cl((.5f-fabsf(vv))*h*sq+.5f);
        if(cv<=0){ D[3*x]=bg[0]; D[3*x+1]=bg[1]; D[3*x+2]=bg[2]; continue; } float u=mx(0,mn(w-1.001f,(r*.5f+.5f)*w-.5f)),yy=mx(0,mn(h-1.f,(vv+.5f)*h-.5f)); int i=(int)u,j=(int)(yy+.5f); float a=u-i; const u8*p=S+3*((size_t)(Y+j)*W+X+i); int st=i+1<w?3:0; for(int e=0;e<3;e++){ float q=(p[e]*(1-a)+p[e+st]*a)*sh; D[3*x+e]=(u8)(bg[e]*(1-cv)+q*cv+.5f); } } } } }
// fade everything toward one color, except where the mask is bright
void fade(int W,int H,u8*d,const u8*mask,const u8*col,int al){ size_t n=(size_t)W*H; for(size_t i=0;i<n;i++){ int a=(255-mask[i])*al; if(!a) continue; int k=65280-a; for(int e=0;e<3;e++) d[3*i+e]=(u8)((d[3*i+e]*k+col[e]*a+32640)/65280); } }
