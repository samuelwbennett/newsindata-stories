// Small software renderer: depth-buffered triangles, material balls from Blender, soft contact shadows, thin see-through skins.
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
static inline float mn(float a,float b){return a<b?a:b;} static inline float mx(float a,float b){return a>b?a:b;}
static inline float cl(float a){return a<0?0:a>1?1:a;}
// mode 0: nearest surface; 1: nearest, facing the camera only; 2: farthest, facing away (normal flipped)
void raster(int W,int H,int nT,const int32_t*T,const float*P,const float*N,const uint8_t*M,int mode,float*Z,float*NB,uint8_t*MB){
  for(int t=0;t<nT;t++){
    int a=T[3*t],b=T[3*t+1],c=T[3*t+2]; float s=1;
    if(mode==2) s=-1;
    float ax=P[3*a],ay=P[3*a+1],bx=P[3*b],by=P[3*b+1],cx=P[3*c],cy=P[3*c+1]; float A=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax); if(fabsf(A)<1e-7f) continue; float iA=1/A;
    int x0=(int)floorf(mx(0,mn(ax,mn(bx,cx)))),x1=(int)ceilf(mn(W-1,mx(ax,mx(bx,cx)))),y0=(int)floorf(mx(0,mn(ay,mn(by,cy)))),y1=(int)ceilf(mn(H-1,mx(ay,mx(by,cy)))); if(x0>x1||y0>y1) continue;
    float az=P[3*a+2],bz=P[3*b+2],cz=P[3*c+2];
    for(int y=y0;y<=y1;y++){ float py=y+.5f; for(int x=x0;x<=x1;x++){ float px=x+.5f;
      float w0=((bx-px)*(cy-py)-(by-py)*(cx-px))*iA; if(w0<0) continue; float w1=((cx-px)*(ay-py)-(cy-py)*(ax-px))*iA; if(w1<0) continue; float w2=1-w0-w1; if(w2<0) continue;
      float z=w0*az+w1*bz+w2*cz; size_t i=(size_t)y*W+x; if(mode==2? z<=Z[i] : z>=Z[i]) continue; Z[i]=z;
      float nx=w0*N[3*a]+w1*N[3*b]+w2*N[3*c],ny=w0*N[3*a+1]+w1*N[3*b+1]+w2*N[3*c+1],nz=w0*N[3*a+2]+w1*N[3*b+2]+w2*N[3*c+2]; float k=s/sqrtf(nx*nx+ny*ny+nz*nz+1e-12f); if(mode&&nz*k<0){ nz=0; k=s/sqrtf(nx*nx+ny*ny+1e-12f); } NB[3*i]=nx*k; NB[3*i+1]=ny*k; NB[3*i+2]=nz*k; if(MB) MB[i]=M[t]; } } } }
// soft shadow where solid parts sit close together
void ssao(int W,int H,const float*Z,const float*N,float ppu,float rad,int ns,float strength,float*out){
  const int S=2; int w=W/S,h=H/S; float*lo=(float*)malloc(sizeof(float)*w*h),*tm=(float*)malloc(sizeof(float)*w*h); float R=rad*ppu;
  for(int j=0;j<h;j++) for(int i=0;i<w;i++){ int x=i*S,y=j*S; size_t p=(size_t)y*W+x; float z=Z[p]; if(z>1e8f){lo[j*w+i]=1;continue;}
    float nx=N[3*p],ny=N[3*p+1],nz=N[3*p+2]; float rot=6.2831853f*fmodf(52.9829189f*fmodf(.06711056f*i+.00583715f*j,1.f),1.f); float sum=0;
    for(int k=0;k<ns;k++){ float r=R*sqrtf((k+.5f)/ns),a=rot+k*2.399963f; int sx=x+(int)(r*cosf(a)),sy=y+(int)(r*sinf(a)); if(sx<0||sy<0||sx>=W||sy>=H) continue; float zs=Z[(size_t)sy*W+sx]; if(zs>1e8f) continue;
      float vx=(sx-x)/ppu,vy=-(sy-y)/ppu,vz=z-zs; float vv=vx*vx+vy*vy+vz*vz,vn=vx*nx+vy*ny+vz*nz; float f=cl(1.6f-vv/(rad*rad)*1.2f); sum+=mx(0,vn-.012f)*f/(vv+.0016f)*rad; }
    lo[j*w+i]=mx(0,1-strength*sum/ns); }
  for(int pass=0;pass<2;pass++){ for(int j=0;j<h;j++) for(int i=0;i<w;i++){ float z=Z[(size_t)(j*S)*W+i*S]; if(z>1e8f){tm[j*w+i]=1;continue;} float s=0,q=0; for(int k=-5;k<=5;k++){ int u=pass?i:i+k,v=pass?j+k:j; if(u<0||v<0||u>=w||v>=h) continue; float zz=Z[(size_t)(v*S)*W+u*S]; if(fabsf(zz-z)>.12f) continue; float g=expf(-k*k/12.f); s+=g*lo[v*w+u]; q+=g; } tm[j*w+i]=s/q; } memcpy(lo,tm,sizeof(float)*w*h); }
  for(int y=0;y<H;y++) for(int x=0;x<W;x++){ int i=x/S,j=y/S; if(i>=w)i=w-1; if(j>=h)j=h-1; out[(size_t)y*W+x]=lo[j*w+i]; }
  free(lo); free(tm); }
static inline void look(const float*cap,int C,float nx,float ny,float sc,float*o){ float u=(nx*sc*.5f+.5f)*(C-1),v=(-ny*sc*.5f+.5f)*(C-1); if(u<0)u=0; if(v<0)v=0; if(u>C-1.001f)u=C-1.001f; if(v>C-1.001f)v=C-1.001f; int i=(int)u,j=(int)v; float a=u-i,b=v-j; const float*p=cap+3*(j*C+i),*q=p+3*C; for(int k=0;k<3;k++) o[k]=(p[k]*(1-a)+p[k+3]*a)*(1-b)+(q[k]*(1-a)+q[k+3]*a)*b; }
// skins: L layers ordered far to near; each has a gray and a green look, mixed by a wave that spreads from (wx,wy)
void shade(int W,int H,const float*Zo,const float*No,const uint8_t*Mo,const float*AO,const float*caps,int C,int L,const float**ZL,const float**NL,const int*capA,const int*capB,const float*fa,const float*fb,float wx,float wy,float wr,float ws,const float*tintAO,float*out){
  for(int y=0;y<H;y++) for(int x=0;x<W;x++){ size_t i=(size_t)y*W+x; float c[3]={1,1,1}; float zo=Zo[i]; int solid=zo<1e8f;
    if(solid){ look(caps+(size_t)Mo[i]*3*C*C,C,No[3*i],No[3*i+1],.965f,c); float a=AO[i]; for(int k=0;k<3;k++) c[k]*=a+(1-a)*tintAO[k]; }
    float g=-1;
    for(int l=0;l<L;l++){ float z=ZL[l][i]; if(fabsf(z)>1e8f) continue; if(solid&&z>zo) continue; const float*n=NL[l]+3*i;
      if(g<0){ float d=sqrtf((x-wx)*(x-wx)+(y-wy)*(y-wy)); g=cl((wr-d)/ws+.5f); g=g*g*(3-2*g); }
      float f=1-fabsf(n[2]); if(f<0)f=0; float s1[3]={0},s2[3]={0},a1=0,a2=0; if(g<1){ look(caps+(size_t)capA[l]*3*C*C,C,n[0],n[1],l<L/2?.62f:.95f,s1); a1=fa[3*l]+(fa[3*l+1]-fa[3*l])*powf(f,fa[3*l+2]); } if(g>0){ look(caps+(size_t)capB[l]*3*C*C,C,n[0],n[1],l<L/2?.62f:.95f,s2); a2=fb[3*l]+(fb[3*l+1]-fb[3*l])*powf(f,fb[3*l+2]); }
      float a=a1*(1-g)+a2*g; for(int k=0;k<3;k++) c[k]=c[k]*(1-a)+(s1[k]*(1-g)+s2[k]*g)*a;  if(l>=L/2){ float u=(n[0]-.20f)/.30f,v=(n[1]-.885f)/.075f; float h=(l==L-1?.80f:.42f)*expf(-u*u-v*v); if(h>.003f) for(int k=0;k<3;k++) c[k]=c[k]*(1-h)+h; } }
    out[3*i]=c[0]; out[3*i+1]=c[1]; out[3*i+2]=c[2]; } }
void down(int W,int H,int S,const float*in,float*out){ int w=W/S,h=H/S; float q=1.f/(S*S); for(int j=0;j<h;j++) for(int i=0;i<w;i++){ float c[3]={0}; for(int y=0;y<S;y++) for(int x=0;x<S;x++){ const float*p=in+3*((size_t)(j*S+y)*W+i*S+x); c[0]+=p[0]; c[1]+=p[1]; c[2]+=p[2]; } float*o=out+3*((size_t)j*w+i); for(int k=0;k<3;k++){ float v=cl(c[k]*q); o[k]=v<=.0031308f?12.92f*v:1.055f*powf(v,1/2.4f)-.055f; } } }
// multiply many small pictures (drawn on white) onto the page; each has a center, a width, a strength and a tile number
void splat(int W,int H,float*page,int n,const float*x,const float*y,const float*d,const float*a,const int32_t*k,int S,const uint8_t*tiles){
  static float lut[256]; for(int i=0;i<256;i++) lut[i]=i/255.f;
  for(int c=0;c<n;c++){ if(a[c]<=.002f||d[c]<.5f) continue; const uint8_t*t=tiles+(size_t)k[c]*S*S*3; float X0=x[c]-d[c]*.5f,Y0=y[c]-d[c]*.5f,sc=S/d[c]; int x0=(int)floorf(mx(0,X0)),x1=(int)ceilf(mn(W-1,X0+d[c])),y0=(int)floorf(mx(0,Y0)),y1=(int)ceilf(mn(H-1,Y0+d[c]));
    int q=sc>1.15f?2:1; float st=1.f/q;
    for(int py=y0;py<=y1;py++) for(int px=x0;px<=x1;px++){ float o[3]={0}; for(int s=0;s<q*q;s++){ float u=(px+(s%q+.5f)*st-X0)*sc-.5f,v=(py+(s/q+.5f)*st-Y0)*sc-.5f; if(u<0||v<0||u>=S-1||v>=S-1){ o[0]+=1;o[1]+=1;o[2]+=1; continue; } int i=(int)u,j=(int)v; float f=u-i,g=v-j; const uint8_t*p=t+3*(j*S+i),*r=p+3*S; for(int m=0;m<3;m++) o[m]+=(lut[p[m]]*(1-f)+lut[p[m+3]]*f)*(1-g)+(lut[r[m]]*(1-f)+lut[r[m+3]]*f)*g; }
      float*P=page+3*((size_t)py*W+px); for(int m=0;m<3;m++) P[m]*=1-a[c]*(1-o[m]*st*st); } } }
