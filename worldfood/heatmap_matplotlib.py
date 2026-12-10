import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams["font.family"]="Liberation Serif"
D={"Italy":[[81,1],[29,2],[29,1],[52,4],[19,8]],"Mexico":[[77,3],[31,4],[41,9],[12,42],[11,40]],
"Japan":[[63,3],[40,1],[26,6],[58,6],[33,8]],"China":[[61,6],[21,11],[12,11],[14,40],[5,58]],
"France":[[49,3],[30,3],[25,2],[46,8],[23,15]],"South Korea":[[39,6],[22,4],[22,7],[33,14],[21,17]],
"Germany":[[39,7],[31,3],[21,4],[45,6],[23,13]],"India":[[39,16],[11,8],[20,12],[6,47],[5,25]],
"Brazil":[[36,2],[35,2],[29,3],[14,17],[6,17]],"Canada":[[33,4],[42,3],[38,3],[59,8],[41,15]],
"Argentina":[[24,4],[22,7],[16,4],[11,17],[5,23]],"Turkey":[[23,7],[11,4],[9,5],[10,20],[4,27]],
"U.K.":[[23,20],[34,3],[42,4],[45,13],[25,22]],"Indonesia":[[22,5],[10,3],[8,4],[8,21],[3,13]],
"Australia":[[18,3],[32,2],[21,2],[52,3],[28,9]],"South Africa":[[12,5],[24,4],[13,4],[6,32],[4,29]],
"Saudi Arabia":[[12,8],[7,8],[5,10],[9,38],[3,48]],"Russia":[[11,11],[18,18],[12,10],[4,55],[3,69]]}
N={k:[p-n for p,n in v] for k,v in D.items()}
rows=sorted(N,key=lambda k:-sum(N[k])/5)
cols=["Food","Athletes","Music","Quality\nof life","Political\nsystem"]
G,GR,INK=(0,122/255,85/255),(70/255,82/255,76/255),"#111"
def col(v):
    if v>=0: a=0.12+0.88*min(1,v/80); c=G
    else: a=0.12+0.85*min(1,-v/66); c=GR
    return (*c,a)
def fmt(v): return ("+%d"%v if v>0 else ("−%d"%-v if v<0 else "0"))
def draw(W,H,out,dpi=100,compact=False):
    fig=plt.figure(figsize=(W/dpi,H/dpi),dpi=dpi,facecolor="white")
    if compact: L,R,T,B=0.20,0.98,0.80,0.03; ts,ss,cs,ls,vs=30,18,17,17,17
    else: L,R,T,B=0.23,0.97,0.785,0.02; ts,ss,cs,ls,vs=38,24,24,24,25
    ax=fig.add_axes([L,B,R-L,T-B]); n=len(rows)
    for i,k in enumerate(rows):
        for j,v in enumerate(N[k]):
            ax.add_patch(Rectangle((j+0.04,i+0.06),0.92,0.88,color=col(v),lw=0))
            ax.text(j+0.5,i+0.52,fmt(v),ha="center",va="center",fontsize=vs,
                    color="white" if col(v)[3]>=0.6 else INK,fontweight="bold" if k=="Canada" else "normal")
        ax.text(-0.12,i+0.52,k,ha="right",va="center",fontsize=ls,color=INK,
                fontweight="bold" if k=="Canada" else "normal")
    ci=rows.index("Canada")
    ax.add_patch(Rectangle((0.01,ci+0.02),4.98,0.96,fill=False,ec=INK,lw=2.2))
    for j,c in enumerate(cols):
        ax.text(j+0.5,-0.18,c,ha="center",va="bottom",fontsize=cs,fontweight="bold",color=INK,linespacing=0.95)
    ax.set_xlim(0,5); ax.set_ylim(n,0); ax.axis("off")
    x0=0.035
    fig.text(x0,0.975,"Americans Rate 16 Of 18 Countries' Food\nAbove Their Politics" if not compact else "Americans Rate 16 Of 18 Countries' Food Above Their Politics",
             ha="left",va="top",fontsize=ts,fontweight="bold",color=INK,linespacing=1.05)
    fig.text(x0,0.875 if not compact else 0.905,"Net rating from U.S. adults (% positive minus % negative)",ha="left",va="top",fontsize=ss,color="#444")
    fig.savefig(out,dpi=dpi,facecolor="white"); plt.close(fig)
draw(1080,1350,"mpl-reddit.png")
draw(1200,1300,"mpl-og.png")
draw(1200,628*2,"mpl-lead-tall.png",compact=True)
