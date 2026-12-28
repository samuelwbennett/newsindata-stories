"""Everything flat in the film, drawn once in matplotlib with real Times New Roman: chart pages, titles, names, numbers.  python3 plates.py tall|wide"""
import os, sys, json, pickle, numpy as np
MODE=sys.argv[1]; TALL=MODE=='tall'; W,H=(1080,1920) if TALL else (1920,1080)
sys.argv=['x','/home/claude/work/nflrefs','/tmp/none']; sys.path[:0]=['/home/claude/newsindata-stories/nflrefs/src']
import charts as c; from charts import *
import pandas as pd
WHITE='#ffffff'; OUT={}; full=dict(zip(A.referee.map(short),A.referee))
def page(bg=True): P=Page(W,H); P.fig.patch.set_alpha(1 if bg else 0); return P
def grab(P,rgba=False,check=True):
    P.fig.canvas.draw(); r=P.fig.canvas.get_renderer()
    if check:
        for t in P.t:
            b=t.get_window_extent(r)
            if b.x0<8 or b.x1>W-8 or b.y0<4 or b.y1>H-4: print('   OUTSIDE',t.get_text()[:40],[round(v) for v in (b.x0,b.x1,H-b.y1,H-b.y0)])
    a=np.asarray(P.fig.canvas.buffer_rgba()).copy(); plt.close(P.fig)
    if not rgba: return a[...,:3].copy()
    f=a[...,3:4].astype(np.uint16); a[...,:3]=((a[...,:3]*f+127)//255).astype(np.uint8); return a
def crop(a):   # trim an RGBA picture to what is on it: (picture, x, y)
    ys,xs=np.where(a[...,3]>0); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; return np.ascontiguousarray(a[y0:y1,x0:x1]),int(x0),int(y0)
def soft(a,sig,k,dy=0,col=(0,38,26),pad=None):   # white words on grass get a soft dark-green shadow
    import cv2; pad=pad or int(sig*3)+abs(dy); b=np.pad(a,((pad,pad),(pad,pad),(0,0))); s=cv2.GaussianBlur(b[...,3],(0,0),sig).astype(np.float32); s=np.clip(np.roll(s,dy,0)*k,0,255)/255; al=b[...,3:4].astype(np.float32)/255; o=np.zeros(b.shape,np.float32); o[...,:3]=b[...,:3]+np.array(col,np.float32)*s[...,None]*(1-al); o[...,3]=255*(al[...,0]+s*(1-al[...,0])); return np.ascontiguousarray(o.clip(0,255).astype(np.uint8)),pad
def words(draw,shadow=None):
    P=page(False); draw(P); a,x,y=crop(grab(P,True))
    if shadow: a,p=soft(a,*shadow); x-=p; y-=p
    return a,x,y
def fit(lines,px,wide):   # largest size up to px that keeps every line inside the width
    P=page(False); w=max(P.width(q,px,True) for q in lines); plt.close(P.fig); return min(px,px*wide/w)
def title(lines,px,y,col=INK,lh=1.10,shadow=None,wide=None):
    lines=lines.split('\n'); px=fit(lines,px,wide or (W-(72 if TALL else 90)))
    def d(P):
        for i,q in enumerate(lines): P.text(W/2,y+i*px*lh,q,px,col,True,'center','top')
    return words(d,shadow)
def sprite(s,px,col=INK,shadow=None):   # one word or number, centered on its own middle
    P=page(False); P.text(W/2,H/2,s,px,col,True,'center','center'); a=grab(P,True); ys,xs=np.where(a[...,3]>0); hx=max(W//2-xs.min(),xs.max()+1-W//2); hy=int(px*.62); a=np.ascontiguousarray(a[H//2-hy:H//2+hy,W//2-hx:W//2+hx])
    if shadow: a,_=soft(a,*shadow)
    return a
# ---------- layout ----------
if TALL: X0,Y0,RH,CW=166,572,56,(1080-14-166)/12; YD=12.8; TX0,TY0,TRH=168,478,33; TCW=(1080-14-TX0)/16
else:    X0,Y0,RH,CW=252,196,47,(1920-24-252)/12; YD=24.6; TX0,TY0,TRH=210,286,42; TCW=(1920-24-TX0)/32
LAY=dict(W=W,H=H,X0=X0,Y0=Y0,RH=RH,CW=CW,YD=YD,TX0=TX0,TY0=TY0,TRH=TRH,TCW=TCW)
refs=list(A.referee); nm=(lambda r: last(r)) if TALL else (lambda r: r); NPX=31 if TALL else 30
# ---------- words on grass ----------
SH=(9,.85,3) if TALL else (8,.85,3)
if TALL:
    OUT['hook']=title('How Often\nRoughing Gets Called\nDepends On\nThe NFL Ref',128,330,WHITE,1.10,(14,.95,4))
    OUT['race']=title('How Often 16 NFL Refs\nCall Roughing The Passer',78,232,WHITE,1.10,SH)
    OUT['four']=title('The Strictest Four Call It Twice\nAs Often As The Most Lenient Four',70,236,WHITE,1.10,SH)
    OUT['end']=title('Find Your Team At',122,850,WHITE,1.12,(14,.95,4)); OUT['url']=title('TheNewsInData.com',114,1000,'#ffd21f',1.1,(14,.95,4))
else:
    OUT['hook']=title('How Often Roughing Gets Called\nDepends On The NFL Ref',124,470,WHITE,1.12,(14,.95,4))
    OUT['race']=title('How Often 16 NFL Refs Call Roughing The Passer',66,84,WHITE,1.1,SH)
    OUT['four']=title('The Strictest Four Call It Twice As Often As The Most Lenient Four',66,84,WHITE,1.1,SH)
    OUT['end']=title('Find Your Team At',116,490,WHITE,1.1,(14,.95,4)); OUT['url']=title('TheNewsInData.com',150,660,'#ffd21f',1.1,(14,.95,4))
def names_(P,col):
    for i,r in enumerate(refs): P.text(X0-(12 if TALL else 16),Y0+(i+.5)*RH,nm(r),NPX,col,True,'right','center')
OUT['names_w']=words(lambda P:names_(P,WHITE),(5,.7,2))
OUT['yards']=words(lambda P:[P.text(X0+n*YD,Y0-(38 if TALL else 26),str(n),46 if TALL else 38,WHITE,True,'center','center') for n in range(10,61,10)],(6,.6,2))
OUT['racelab']=words(lambda P:P.text(W/2,Y0+16*RH+(48 if TALL else 46),'ROUGHING FLAGS PER 100 GAMES SINCE 2018',34 if TALL else 32,WHITE,True,'center','center'),(6,.7,2))
OUT['num_w']=[sprite(str(n),44 if TALL else 38,WHITE,(5,.7,2)) for n in range(0,64)]; OUT['num_y']=[sprite(str(n),44 if TALL else 38,'#ffd21f',(5,.7,2)) for n in range(0,64)]
OUT['b59']=sprite('59',210 if TALL else 220,'#ffd21f',(10,.8,3)); OUT['b28']=sprite('28',210 if TALL else 220,'#ffd21f',(10,.8,3))
side=lambda t,px: words(lambda P:P.text(W/2,H/2,t,px,WHITE,True,'left','center',1.14),(7,.8,2))[0]
OUT['t59']=side('flags per 100 games\nfor the top four',46); OUT['t28']=side('flags per 100 games\nfor the bottom four',46)
# ---------- chart pages ----------
def heads(P):
    for j,k in enumerate(A.columns[1:]):
        x=X0+(j+.5)*CW
        if TALL: upright(P,x,Y0-13,'Roughing' if j==0 else UPRIGHT[k],31 if k[:7]!='Unsport' else 28.5)
        else: P.text(x,Y0-34,'Roughing\nthe passer' if j==0 else {'Unsports-\nmanlike':'Unsports-\nmanlike','Forma-\ntion':'Formation\nor motion'}.get(SHORT[k],SHORT[k]),26,INK,True,'center','center',1.04)
def grid():
    P=page(); heads(P); names_(P,INK); g=2.2 if TALL else 2.5
    for j,k in enumerate(A.columns[1:]):
        for i,v in enumerate(A[k]): col,ink=paint(v); x,y=X0+j*CW,Y0+i*RH; P.box(x+g,y+g,CW-2*g,RH-2*g,col,7); P.text(x+CW/2,y+RH/2,sign(v),31 if TALL else 30,ink,False,'center','center')
    b=Y0+16*RH
    if TALL: key(P,340,740,b+38,28,33); P.text(540,b+98,'PERCENT ABOVE OR BELOW LEAGUE\nAVERAGE (ADJUSTED FOR SAMPLE SIZE)',31,INK,True,'center','center')
    else: key(P,252,592,b+58,30,32); P.text(W-26,b+58,'PERCENT ABOVE OR BELOW LEAGUE AVERAGE (ADJUSTED FOR SAMPLE SIZE)',28.5,INK,True,'right','center')
    return grab(P)
OUT['grid']=grid()
def teams():
    P=page(); q=D.copy(); g=1.8
    if TALL:
        for i,r in enumerate(REFS): upright(P,TX0+(i+.5)*TCW,TY0-11,last(r),30)
        for j,t in enumerate(TEAMS): P.text(TX0-9,TY0+(j+.5)*TRH,t,26,INK,True,'right','center')
    else:
        for i,t in enumerate(TEAMS): upright(P,TX0+(i+.5)*TCW,TY0-11,t,30)
        for j,r in enumerate(REFS): P.text(TX0-14,TY0+(j+.5)*TRH,last(r),33,INK,True,'right','center')
    rects={}
    for z in q.itertuples():
        i,j=(REFS.index(z.referee),TEAMS.index(z.team)) if TALL else (TEAMS.index(z.team),REFS.index(z.referee)); x,y=TX0+i*TCW,TY0+j*TRH; P.box(x+g,y+g,TCW-2*g,TRH-2*g,paint(z.net_adjusted_for_sample_size/.5*42)[0],5)
        if z.stands_out: rects[(z.referee,z.team)]=(x,y,z.net_adjusted_for_sample_size)
    b=TY0+(32 if TALL else 16)*TRH
    if TALL: key(P,340,740,b+38,28,33); P.text(540,b+96,'NET JUDGMENT FLAGS PER GAME ON THE\nTEAM (ADJUSTED FOR SAMPLE SIZE)',31,INK,True,'center','center')
    else: key(P,210,540,b+54,30,32); P.text(W-26,b+54,'NET JUDGMENT FLAGS PER GAME ON THE TEAM (ADJUSTED FOR SAMPLE SIZE)',28.5,INK,True,'right','center')
    return grab(P),rects
OUT['teams'],RC=teams(); OUT['cells']=[]
for (r,t),(x,y,v) in sorted(RC.items(),key=lambda k:-abs(k[1][2])):
    m=14; w,h=TCW+2*m,TRH+2*m; P=page(False); col,ink=paint(v/.5*42); ox,oy=200,200; P.box(ox+m+1.8,oy+m+1.8,TCW-3.6,TRH-3.6,col,5); P.box(ox+m+1.8,oy+m+1.8,TCW-3.6,TRH-3.6,'none',5,INK,5,7); P.text(ox+w/2,oy+h/2,tenth(v,TALL),25 if TALL else 32,ink,True,'center','center'); a=grab(P,True,False)[200:200+int(np.ceil(h)),200:200+int(np.ceil(w))]; OUT['cells'].append((np.ascontiguousarray(a),x+TCW/2,y+TRH/2,r,t,float(v)))
if TALL:
    OUT['t_grid']=title('How Often Roughing Gets Called\nDepends On The NFL Ref',78,216); OUT['t_teams']=title('11 Of 472 NFL Ref And\nTeam Pairings Stand Out',80,216); OUT['t_none']=title('No Single Pairing Proves A Ref\nFavors Or Dislikes A Team',80,216)
else:
    TY=74
    for k,t in dict(t_grid='How Often Roughing Gets Called Depends On The NFL Ref',t_hold='Holding Calls Run From 2.1 To 3.6 A Game Depending On The Ref',t_dpi='Defensive Pass Interference Barely Changes With The Ref',t_play='NFL Refs Throw 27% Fewer Judgment Flags In The Playoffs',t_teams='11 Of 472 NFL Ref And Team Pairings Stand Out',t_read='Red Means The Flags Went Against That Team And Blue Means They Helped',t_none='No Single Pairing Proves A Ref Favors Or Dislikes A Team').items(): OUT[k]=title(t,70,TY)
    # playoffs: an empty page, then the bars move on top of it
    v=B.iloc[:,1].values; PX0,PX1,PY0,PY1=150,1880,950,222; w=(PX1-PX0-8)/len(v); sy=lambda q:PY0-q/100*(PY0-PY1); P=page(); P.text(30,PY1-54,'JUDGMENT FLAGS PER PLAY (REGULAR SEASON = 100)',30,INK,True,'left','center')
    for q in (0,25,50,75,100): P.text(PX0-18,sy(q),str(q),38,INK,True,'right','center')
    P.text(PX1,PY1-54,'Each referee’s own regular season',38,GREEN,True,'right','center'); P.text((PX0+PX1)/2,PY0+58,'20 REFEREES WITH FOUR OR MORE PLAYOFF GAMES SINCE 2010',30,INK,True,'center','center')
    for i in range(len(v)): P.box(PX0+8+i*w+4,PY1,w-8,PY0-PY1,SOFT)
    OUT['play']=grab(P); P=page(False); P.line(PX0,PY1,PX1,PY1,GREEN,8,6); P.line(PX0,PY0,PX1,PY0,INK,5,6); P.line(PX0,PY1-3,PX0,PY0+2,INK,5,6); OUT['playax']=crop(grab(P,True)); OUT['pct']=[sprite(str(n),42,INK) for n in range(0,101)]; LAY.update(bars=[(PX0+8+i*w+4,w-8,float(q)) for i,q in enumerate(v)],PY0=PY0,PY1=PY1)
# ---------- numbers checked against the data ----------
R=pd.read_csv('/home/claude/newsindata-stories/data/nfl-referees-raw-counts.csv'); r=R[R.foul=='Roughing the passer'].set_index('referee'); per=100*r['flags']/r['games']; o=per.sort_values(ascending=False); assert list(o.index)==refs, 'raw order differs from the chart order'
LAY['race']=[(x,float(o[x]),int(np.floor(o[x]+.5))) for x in refs]; hi,lo=refs[:4],refs[-4:]; av=lambda s:100*r['flags'][s].sum()/r['games'][s].sum(); assert (round(av(hi)),round(av(lo)))==(59,28) and round(av(hi)/av(lo),1)==2.1; print('strict four',round(av(hi),1),'lenient four',round(av(lo),1),'ratio',round(av(hi)/av(lo),2)); print([(x.split()[-1],n) for x,_,n in LAY['race']])
z=R[R.foul=='Offensive holding'].set_index('referee'); pg=z['flags']/z['games']; assert pg.idxmax()=='Shawn Hochuli' and pg.idxmin()=='Bill Vinovich' and (round(pg.max(),1),round(pg.min(),1))==(3.6,2.1); assert A['Defensive pass interference'].abs().max()==5
pickle.dump((LAY,OUT),open(f'plates_{MODE}.pkl','wb')); print(MODE,{k:(v[0].shape if isinstance(v,tuple) else getattr(v,'shape',len(v))) for k,v in OUT.items()})
