// Heightfield renderer for the white Christmas film. Triangle rasterizer, supersampled, with sky light, soft sun shadows and a glass sheet.
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <float.h>
#define MX(a,b) ((a)>(b)?(a):(b))
#define MN(a,b) ((a)<(b)?(a):(b))
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static int GW,GH; static float *HT; static uint8_t *LAND; static float CX,CY;
static float *HZ[64]; static int NA; static float *HS[16]; static int NS; static float SUNAZ;
// horizon slope looking toward azimuth (dx,dy in grid cells): max over upstream q of (h(q)-h(p))/dist, by marching with a decaying step
static void horizon(const float*h,float*o,float dx,float dy,int steps){
 for(int y=0;y<GH;y++)for(int x=0;x<GW;x++){float h0=h[y*GW+x],m=0,t=1.2f;for(int s=0;s<steps;s++){float fx=x+dx*t,fy=y+dy*t;if(fx<0||fy<0||fx>=GW-1||fy>=GH-1)break;int i=(int)fx,j=(int)fy;float u=fx-i,v=fy-j;const float*q=h+j*GW+i;float g=(q[0]*(1-u)+q[1]*u)*(1-v)+(q[GW]*(1-u)+q[GW+1]*u)*v;float sl=(g-h0)/(t*CX);if(sl>m)m=sl;t*=1.16f;t+=.35f;}o[y*GW+x]=m;}}
void init(int gw,int gh,const float*h,const uint8_t*land,float sunaz,int na,int ns){
 GW=gw;GH=gh;CX=975.f/gw;CY=615.f/gh;HT=malloc(4L*gw*gh);memcpy(HT,h,4L*gw*gh);LAND=malloc((long)gw*gh);memcpy(LAND,land,(long)gw*gh);NA=na;NS=ns;SUNAZ=sunaz;
 for(int k=0;k<na;k++){HZ[k]=malloc(4L*gw*gh);float a=2*M_PI*k/na;horizon(h,HZ[k],cosf(a),-sinf(a),30);}
 for(int k=0;k<ns;k++){HS[k]=malloc(4L*gw*gh);float a=sunaz+(k-(ns-1)*.5f)*.045f;horizon(h,HS[k],cosf(a),-sinf(a),38);}}
void sethorizons(float**dummy){}
// light for a given height scale zs: ambient (sky visibility) + sun (with soft shadow). out: 2 floats per cell, plus normals used for snow sparkle
void light(float zs,float sunel,float*out){
 float se=sinf(sunel),ce=cosf(sunel),sx=cosf(SUNAZ)*ce,sy=sinf(SUNAZ)*ce,sz=se,te=tanf(sunel);
 for(int y=0;y<GH;y++)for(int x=0;x<GW;x++){long p=(long)y*GW+x;int xl=x?x-1:x,xr=x<GW-1?x+1:x,yu=y?y-1:y,yd=y<GH-1?y+1:y;
  float gx=(HT[y*GW+xr]-HT[y*GW+xl])/((xr-xl)*CX)*zs,gy=(HT[yu*GW+x]-HT[yd*GW+x])/((yd-yu)*CY)*zs; // y up = north
  float il=1/sqrtf(gx*gx+gy*gy+1),nx=-gx*il,ny=-gy*il,nz=il;
  float a=0;for(int k=0;k<NA;k++){float t=zs*HZ[k][p];a+=1/(1+t*t);}a/=NA;a*=.5f+.5f*nz;
  float d=MX(0,nx*sx+ny*sy+nz*sz),sh=0;for(int k=0;k<NS;k++){float t=zs*HS[k][p];sh+=cl((te*1.16f-t)/(te*.32f),0,1);}sh/=NS;
  out[p*3]=a;out[p*3+1]=d;out[p*3+2]=sh;}}
// tex: RGBA8 (TW x TH), alpha = land. lit colour is computed per pixel from texture * light
typedef struct{float m[16];}M4;
static inline void xf(const float*m,float x,float y,float z,float*o){for(int i=0;i<4;i++)o[i]=m[i*4]*x+m[i*4+1]*y+m[i*4+2]*z+m[i*4+3];}
static int W,H;static float*ZB;static uint8_t*CB;
typedef struct{float x,y,w,u,v,a,d;}VT;
static const uint8_t*TX;static int TW,TH;static const uint8_t*MIP[8];static int MW[8],MH[8],NM;
void settex(const uint8_t*t,int tw,int th){static uint8_t*own[8];TX=t;TW=tw;TH=th;MIP[0]=t;MW[0]=tw;MH[0]=th;NM=1;for(int l=1;l<6;l++){int w=MW[l-1]/2,h=MH[l-1]/2;if(own[l])free(own[l]);uint8_t*o=own[l]=malloc(4L*w*h);const uint8_t*s=MIP[l-1];int sw=MW[l-1];for(int y=0;y<h;y++)for(int x=0;x<w;x++)for(int c=0;c<4;c++){const uint8_t*q=s+4L*((long)(2*y)*sw+2*x)+c;o[4L*((long)y*w+x)+c]=(q[0]+q[4]+q[4L*sw]+q[4L*sw+4]+2)>>2;}MIP[l]=o;MW[l]=w;MH[l]=h;NM++;}}
static inline void samp(int l,float u,float v,float*o){int w=MW[l],h=MH[l];float x=u*w-.5f,y=v*h-.5f;x=cl(x,0,w-1.001f);y=cl(y,0,h-1.001f);int i=(int)x,j=(int)y;float a=x-i,b=y-j;const uint8_t*q=MIP[l]+4L*((long)j*w+i);float k0=(1-a)*(1-b),k1=a*(1-b),k2=(1-a)*b,k3=a*b;const uint8_t*r=q+4L*w;for(int c=0;c<4;c++)o[c]=q[c]*k0+q[c+4]*k1+r[c]*k2+r[c+4]*k3;}
typedef struct{float ar,ag,ab,sr,sg,sb;float fogr,fogg,fogb,fog0,fog1;float glz,glr,glg,glb,gla,rimw;float lod;float cam[3];float wipe,wipew;}PM;
static void tri(const VT*A,const VT*B,const VT*C,const PM*P){
 float ar=(B->x-A->x)*(C->y-A->y)-(C->x-A->x)*(B->y-A->y);if(fabsf(ar)<1e-7f)return;float ia=1/ar;
 int x0=(int)ceilf(MN(A->x,MN(B->x,C->x))-.5f),x1=(int)floorf(MX(A->x,MX(B->x,C->x))-.5f),y0=(int)ceilf(MN(A->y,MN(B->y,C->y))-.5f),y1=(int)floorf(MX(A->y,MX(B->y,C->y))-.5f);
 if(x0<0)x0=0;if(y0<0)y0=0;if(x1>=W)x1=W-1;if(y1>=H)y1=H-1;if(x0>x1||y0>y1)return;
 float e0x=(B->y-C->y)*ia,e0y=(C->x-B->x)*ia,e1x=(C->y-A->y)*ia,e1y=(A->x-C->x)*ia;
 for(int y=y0;y<=y1;y++){float py=y+.5f;float px=x0+.5f;float w0=((B->x-px)*(C->y-py)-(C->x-px)*(B->y-py))*ia,w1=((C->x-px)*(A->y-py)-(A->x-px)*(C->y-py))*ia;
  float*zb=ZB+(long)y*W+x0;uint8_t*cb=CB+3*((long)y*W+x0);
  for(int x=x0;x<=x1;x++,w0+=e0x,w1+=e1x,zb++,cb+=3){float w2=1-w0-w1;if(w0<-1e-5f||w1<-1e-5f||w2<-1e-5f)continue;
   float iw=w0*A->w+w1*B->w+w2*C->w;if(iw<=*zb)continue;float r=1/iw,u=(w0*A->u*A->w+w1*B->u*B->w+w2*C->u*C->w)*r,v=(w0*A->v*A->w+w1*B->v*B->w+w2*C->v*C->w)*r;
   float t[4];float l=P->lod;l+=log2f(r*.0014f+1e-6f)*0;int L0=(int)cl(l,0,NM-1.01f);float lf=cl(l-L0,0,1);samp(L0,u,v,t);if(lf>.02f){float t2[4];samp(L0+1,u,v,t2);for(int c=0;c<4;c++)t[c]+=(t2[c]-t[c])*lf;}
   if(t[3]<128)continue;*zb=iw;float am=w0*A->a+w1*B->a+w2*C->a,su=w0*A->d+w1*B->d+w2*C->d;float k=1/(MX(t[3],1)/255.f);
   float R=t[0]*k,G=t[1]*k,Bc=t[2]*k;R=R*(am*P->ar+su*P->sr);G=G*(am*P->ag+su*P->sg);Bc=Bc*(am*P->ab+su*P->sb);
   float f=cl((r-P->fog0)/(P->fog1-P->fog0),0,1);f=f*f*.85f;R+=(P->fogr-R)*f;G+=(P->fogg-G)*f;Bc+=(P->fogb-Bc)*f;
   cb[0]=(uint8_t)cl(Bc,0,255);cb[1]=(uint8_t)cl(G,0,255);cb[2]=(uint8_t)cl(R,0,255);}}}
// flat-coloured triangle (walls), with optional alpha and no depth write
static void trif(const float*A,const float*B,const float*C,const float*ca,const float*cb_,const float*cc,int blend){
 float ar=(B[0]-A[0])*(C[1]-A[1])-(C[0]-A[0])*(B[1]-A[1]);if(fabsf(ar)<1e-7f)return;float ia=1/ar;
 int x0=(int)ceilf(MN(A[0],MN(B[0],C[0]))-.5f),x1=(int)floorf(MX(A[0],MX(B[0],C[0]))-.5f),y0=(int)ceilf(MN(A[1],MN(B[1],C[1]))-.5f),y1=(int)floorf(MX(A[1],MX(B[1],C[1]))-.5f);
 if(x0<0)x0=0;if(y0<0)y0=0;if(x1>=W)x1=W-1;if(y1>=H)y1=H-1;
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float px=x+.5f,py=y+.5f;float w0=((B[0]-px)*(C[1]-py)-(C[0]-px)*(B[1]-py))*ia,w1=((C[0]-px)*(A[1]-py)-(A[0]-px)*(C[1]-py))*ia,w2=1-w0-w1;if(w0<-1e-5f||w1<-1e-5f||w2<-1e-5f)continue;
  float iw=w0*A[2]+w1*B[2]+w2*C[2];float*zb=ZB+(long)y*W+x;if(iw<=*zb)continue;uint8_t*q=CB+3*((long)y*W+x);
  float R=w0*ca[0]+w1*cb_[0]+w2*cc[0],G=w0*ca[1]+w1*cb_[1]+w2*cc[1],Bc=w0*ca[2]+w1*cb_[2]+w2*cc[2],al=w0*ca[3]+w1*cb_[3]+w2*cc[3];
  if(blend){q[0]+=(Bc-q[0])*al;q[1]+=(G-q[1])*al;q[2]+=(R-q[2])*al;}else{*zb=iw;q[0]=(uint8_t)cl(Bc,0,255);q[1]=(uint8_t)cl(G,0,255);q[2]=(uint8_t)cl(R,0,255);}}}
static float *PX=0;static VT*VB=0;
static const float*HH;
static inline float hat(float x,float y){float u=cl(x/CX-.5f,0,GW-1.001f),v=cl(y/CY-.5f,0,GH-1.001f);int i=(int)u,j=(int)v;u-=i;v-=j;const float*q=HH+(long)j*GW+i;return (q[0]*(1-u)+q[1]*u)*(1-v)+(q[GW]*(1-u)+q[GW+1]*u)*v;}
// main entry. mvp maps (x, y north-up, z) to clip; heights: z = zs*h*ZS + sink; lit = light(); cb in/out: BGR at W x H (already holds background)
void render(int w,int h,uint8_t*cb,float*zb,const float*mvp,const float*lit,float zscale,const float*rg,int nr,float base,const PM*P,const float*ht){
 HH=ht?ht:HT;
 W=w;H=h;CB=cb;ZB=zb;long n=(long)W*H;for(long i=0;i<n;i++)ZB[i]=0;if(!VB)VB=malloc(sizeof(VT)*(long)GW*GH);
 #define SC(o,X,Y,Q) (Q)[0]=((o)[0]/(o)[3]*.5f+.5f)*W;(Q)[1]=(.5f-(o)[1]/(o)[3]*.5f)*H;(Q)[2]=1/(o)[3];
 for(int y=0;y<GH;y++)for(int x=0;x<GW;x++){long p=(long)y*GW+x;VT*q=VB+p;if(!LAND[p]){q->w=0;continue;}float X=(x+.5f)*CX,Y=(y+.5f)*CY,o[4];xf(mvp,X,615-Y,HH[p]*zscale,o);if(o[3]<1){q->w=0;continue;}q->w=1/o[3];q->x=(o[0]*q->w*.5f+.5f)*W;q->y=(.5f-o[1]*q->w*.5f)*H;q->u=X/975;q->v=Y/615;q->a=lit[p*2];q->d=lit[p*2+1];}
 // walls first
 for(int i=0;i+1<nr;i++){const float*a=rg+i*3,*b=a+3;if(a[2]!=b[2])continue;float za=hat(a[0],a[1])*zscale,zb_=hat(b[0],b[1])*zscale;float p[4][4],s[4][3];xf(mvp,a[0],615-a[1],za,p[0]);xf(mvp,a[0],615-a[1],base,p[1]);xf(mvp,b[0],615-b[1],zb_,p[2]);xf(mvp,b[0],615-b[1],base,p[3]);if(p[0][3]<1||p[1][3]<1||p[2][3]<1||p[3][3]<1)continue;for(int k=0;k<4;k++){SC(p[k],0,0,s[k])}
  float nx=(b[1]-a[1]),ny=(b[0]-a[0]),L=sqrtf(nx*nx+ny*ny)+1e-6f;float f=.86f+.14f*(nx*-.35f-ny*.6f)/L; if(f<.72f)f=.72f;
  float ha=cl(za/105.f,0,1),hb=cl(zb_/105.f,0,1);
  #define TOP(hv,c) {float q=(hv);c[0]=(16+q*150)*f;c[1]=(64+q*118)*f;c[2]=(46+q*128)*f;c[3]=1;}
  float c0[4],c2[4],c1[4]={9*f,44*f,32*f,1};TOP(ha,c0)TOP(hb,c2)
  trif(s[0],s[1],s[2],c0,c1,c2,0);trif(s[2],s[1],s[3],c2,c1,c1,0);}
 for(int y=0;y<GH-1;y++)for(int x=0;x<GW-1;x++){VT*a=VB+(long)y*GW+x,*b=a+1,*c=a+GW,*d=c+1;if(!(a->w>0&&b->w>0&&c->w>0&&d->w>0))continue;
  float mx=MX(MX(a->x,b->x),MX(c->x,d->x)),mn=MN(MN(a->x,b->x),MN(c->x,d->x)),my=MX(MX(a->y,b->y),MX(c->y,d->y)),ny=MN(MN(a->y,b->y),MN(c->y,d->y));if(mx<0||mn>W||my<0||ny>H)continue;tri(a,c,b,P);tri(b,c,d,P);}
}
// a glass sheet at height zg over all land lower than it. alpha blended against the depth buffer; rim = bright line where it meets the terrain
void sheet(const float*mvp,float zscale,float zg,const float*col,float al,const float*rim,float rima){
 for(int y=0;y<GH-1;y++)for(int x=0;x<GW-1;x++){long p=(long)y*GW+x;if(!(LAND[p]&&LAND[p+1]&&LAND[p+GW]&&LAND[p+GW+1]))continue;float h0=HH[p]*zscale;if(h0>zg+4&&HH[p+GW+1]*zscale>zg+4)continue;
  float s[4][3];int ok=1;for(int k=0;k<4;k++){float X=(x+(k&1)+.5f)*CX,Y=(y+(k>>1)+.5f)*CY,o[4];xf(mvp,X,615-Y,zg,o);if(o[3]<1){ok=0;break;}SC(o,0,0,s[k])}if(!ok)continue;
  if(MX(s[0][0],s[3][0])<0||MN(s[0][0],s[3][0])>W||MX(s[0][1],s[3][1])<0||MN(s[0][1],s[3][1])>H)continue;
  float c[4][4];for(int k=0;k<4;k++){long q=p+(k&1)+(k>>1)*GW;float d=fabsf(zg-HH[q]*zscale),e=cl(1-d/3.2f,0,1);for(int j=0;j<3;j++)c[k][j]=col[j]+(rim[j]-col[j])*e;c[k][3]=al+(rima-al)*e;}
  trif(s[0],s[2],s[1],c[0],c[2],c[1],1);trif(s[1],s[2],s[3],c[1],c[2],c[3],1);}}
// box filter down by f into BGRA
void down(const uint8_t*s,int w,int h,int f,uint8_t*o){int ow=w/f,oh=h/f,dv=f*f;for(int y=0;y<oh;y++)for(int x=0;x<ow;x++){int a=0,b=0,c=0;for(int j=0;j<f;j++){const uint8_t*q=s+3*((long)(y*f+j)*w+x*f);for(int i=0;i<f;i++,q+=3){a+=q[0];b+=q[1];c+=q[2];}}uint8_t*r=o+4*((long)y*ow+x);r[0]=(a+dv/2)/dv;r[1]=(b+dv/2)/dv;r[2]=(c+dv/2)/dv;r[3]=255;}}
