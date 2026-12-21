"""Words and pictures laid over the 3D map, for the Reel (tall) and YouTube (wide)."""
import json, math, cairocffi as cairo
WORLD=json.load(open('/home/claude/work/xmas/v2/cfg.json'))['world']
SRC='Source: NOAA, 1991–2020 U.S. Climate Normals'
def number(F,c,cx,y,p,city,sub,t,t0,a,sizes):
    """one row, for the wide cut: 99%  Steamboat Springs, Colo."""
    sn,sc,sd=sizes; v=F.CT[p][2] if isinstance(p,tuple) else p; k=F.out3((t-t0)/.6); s=F.pct(v) if k>=1 or v<1 else f'{int(v*k+.5)}%'
    wn=F.tw(F.pct(v),sn,1); wc=max(F.tw(city,sc,1),F.tw(sub,sd) if sub else 0); x=cx-(wn+44+wc)/2
    F.text(c,x+wn,y,s,sn,F.GREEN,1,'r',a); F.text(c,x+wn+44,y-(sn*.34 if sub else sn*.17),city,sc,F.INK,1,'l',a)
    if sub: F.text(c,x+wn+44,y-2,sub,sd,F.MUTED,0,'l',a)
def key2(F,c,cx,y,a,f):
    """what the glass sheet means"""
    if a<=0: return
    L=[('ffffff','50% or better'),('0f3f30','Below 50%')]; ws=[f*1.5+F.tw(s,f) for _,s in L]; g=f*1.7; x=cx-(sum(ws)+g)/2
    for (col,s),w in zip(L,ws):
        F.rrect(c,x,y-f*.78,f*1.05,f*.95,6); c.set_source_rgba(*F.rgb(col),a); c.fill_preserve(); c.set_line_width(2.2); c.set_source_rgba(*F.rgb(F.INK),a); c.stroke(); F.text(c,x+f*1.5,y,s,f,F.INK,0,'l',a); x+=w+g
def metros(F,c,cm,t,a,b,big):
    """25 largest metro areas as dots; the one above 50% gets its name"""
    al=F.win(t,a+.1,b,.4,.4)
    if al<=0: return
    r=9.5 if big else 8
    for i,k in enumerate(F.P25):
        q=F.CT[k]; z=max(0,F.hat(q[3],q[4]))*F.ZS; x,y,_=cm.scr(q[3],q[4],z+3); p=F.back((t-a-.25-i*.028)/.4)*al
        if p<=0 or k==('Minneapolis','MN'): continue
        c.new_path(); c.arc(x,y,r*min(1.2,p),0,7); c.set_source_rgba(1,1,1,.92*al); c.fill_preserve(); c.set_line_width(3); c.set_source_rgba(*F.rgb(F.PINE),al); c.stroke()
    q=F.CT[('Minneapolis','MN')]; z=q[2]*F.ZS; x,y,_=cm.scr(q[3],q[4],z+(20 if big else 16)); gx,gy,_=cm.scr(q[3],q[4],z); p=F.back((t-a-1.05)/.45)
    if p>0: pill(F,c,x,y,gy,'Minneapolis–St. Paul','74%',42 if big else 36,al*min(1,p),t)
def pill(F,c,x,y,gy,nm,pc,fs,a,t):
    if a<=0: return
    c.set_line_width(3); c.set_source_rgba(*F.rgb(F.INK),.7*a); c.move_to(x,y); c.line_to(x,gy); c.stroke(); u=(t*1.1)%1; c.new_path(); c.arc(x,y,10+30*u,0,7); c.set_line_width(4*(1-u)+.6); c.set_source_rgba(*F.rgb(F.GREEN),(1-u)*a); c.stroke()
    w0,w1=F.tw(nm+' ',fs),F.tw(pc,fs,1); w=w0+w1; p=fs*.45; bw,bh=w+2*p,fs*1.66; bx,by=max(24,min(F.W-24-bw,x-bw/2)),y-bh-fs*.55
    F.shadow(c,bx,by,bw,bh,bh/2,.32*a); F.rrect(c,bx,by,bw,bh,bh/2); c.set_source_rgba(*F.rgb(F.GREEN),a); c.fill_preserve(); c.set_line_width(3); c.set_source_rgba(1,1,1,a); c.stroke()
    F.text(c,bx+p,by+bh*.69,nm,fs,'ffffff',0,'l',a); F.text(c,bx+p+w0,by+bh*.69,pc,fs,'ffffff',1,'l',a); F.dot(c,x,y,a,9,'ffffff',F.GREEN,4.4)
def found(F,c,cm,t,a,fs):
    """the search result, on the map"""
    if a<=0: return
    q=F.CT[('Vail','CO')]; m=float(F.rise(t)[int(q[3]/975*F.GW)]); z=q[2]*F.ZS*m; x,y,_=cm.scr(q[3],q[4],z+18); gx,gy,_=cm.scr(q[3],q[4],z); pill(F,c,x,y,gy,'Vail, Colo.','91%',fs,a,t)
def callout(F,c,cm,t,fs):
    for t0,t1,k,city,sub in F.HERO:
        a=F.win(t,t0-.12,t1+.02,.25,.2)
        if a>0: q=F.CT[k]; z=max(0,F.hat(q[3],q[4]))*F.ZS; pin=14 if F.TALL else 11; x,y,_=cm.scr(q[3],q[4],z+pin); gx,gy,_=cm.scr(q[3],q[4],z); pill(F,c,x,y,gy,q[0],F.pct(q[2]),fs,a,t)
def tall(F,c,t,cm,fr):
    T,W,HH,CX=F.T,F.W,F.HH,F.W/2; ss,win=F.ss,F.win; tr=ss(t,T['tour'][0]+.3,T['tour'][0]+1.1)*(1-ss(t,T['tour'][1]+.1,T['tour'][1]+.9))
    F.snow(c,t,.25+.75*ss(t,.3,2)-.35*ss(t,T['line'][0],T['line'][0]+1)+.35*ss(t,T['cta'][0],T['cta'][0]+1))
    if tr>0: F.mist(c,585,735,tr); F.mist(c,1590,1490,tr)
    a,b=T['big']; F.rim(c,cm,t); metros(F,c,cm,t,a,b,True); F.draw_names(c,fr,t); callout(F,c,cm,t,42)
    # words
    loop=ss(t,F.DUR-.45,F.DUR-.05); a=max(1-ss(t,3.35,3.65),loop); F.block(c,CX,352,['What Are Your Odds Of','A White Christmas?'],92,a)
    a=win(t,*T['key'],.4,.3); F.block(c,CX,366,['The Taller And Whiter The Land,','The Better Your Odds'],66,a,(1-a)*16); F.block(c,CX,516,['Chance of at least 1 inch of snow','on the ground on Dec. 25'],38,a,(1-a)*16,1.2,F.MUTED,b=0)
    a=ss(t,2.6,3.2)*(1-ss(t,T['tour'][0],T['tour'][0]+.4)); F.legend(c,CX-250,1442,500,a)
    for t0,t1,k,city,sub in F.HERO:
        a=win(t,t0,t1,.25,.2)
        if a>0:
            v=F.CT[k][2]; u=F.out3((t-t0)/.55); s=F.pct(v) if u>=1 or v<1 else f'{int(v*u+.5)}%'; F.text(c,CX,418,s,212,F.GREEN,1,'c',a); F.text(c,CX,504,city,66,F.INK,1,'c',a)
            if sub: F.text(c,CX,560,sub,40,F.MUTED,0,'c',a)
    a0,b0=T['line']; a=win(t,a0+.1,a0+2.15,.35,.25); F.block(c,CX,352,['Where Is It More Likely','Than Not?'],84,a,(1-a)*16)
    a=win(t,a0+2.25,b0+.05,.35,.25); F.text(c,CX,418,'30%',212,F.GREEN,1,'c',a); F.block(c,CX,504,['Of The Lower 48 Has','Even Odds Or Better'],62,a)
    a=ss(t,a0+2.0,a0+2.6)*(1-ss(t,T['big'][1]-.2,T['big'][1]+.1)); key2(F,c,CX,1432,a,38)
    a=win(t,a0+3.0,b0+.05,.4,.25); F.block(c,CX,1506,['In the other 70%, a white Christmas','is less likely than not'],36,a,0,1.2,F.MUTED,b=0)
    a=win(t,*T['big'],.35,.25); F.block(c,CX,338,['Of The 25 Largest','Metro Areas, Only One','Tops 50%'],80,a,(1-a)*16)
    a0,b0=T['cta']; a=ss(t,a0+.1,a0+.5)*(1-ss(t,F.DUR-.6,F.DUR-.25))
    if a>0:
        F.text(c,CX,370,'Find Your Town’s Odds',90,F.INK,1,'c',a); F.searchbox(c,CX-370,440,740,100,t-a0-.55,a); found(F,c,cm,t,a*F.back((t-a0-1.6)/.4) if t>a0+1.6 else 0,44)
        F.text(c,CX,1420,'thenewsindata.com',78,F.GREEN,1,'c',a); F.text(c,CX,1482,'Every U.S. town and ZIP code, link in bio',40,F.MUTED,0,'c',a)
    F.brand(c,CX,150,34); c.set_source_rgba(*F.rgb(F.RULE),1); c.set_line_width(2); c.move_to(60,1596); c.line_to(W-60,1596); c.stroke()
    F.text(c,60,1640,SRC,24,F.MUTED,0,'l'); F.text(c,W-60,1640,'thenewsindata.com',25,F.GREEN,1,'r')
def wide(F,c,t,cm,fr,wa):
    T,W,HH,CX=F.T,F.W,F.HH,F.W/2; ss,win=F.ss,F.win; wx=1-wa
    tr=ss(t,T['tour'][0]+.4,T['tour'][0]+1.4)*(1-ss(t,T['tour'][1]+.2,T['tour'][1]+1.2))
    if cm is not None:
        F.snow(c,t,.25+.75*ss(t,.4,2.4)-.4*ss(t,T['line'][0],T['line'][0]+1)+.4*ss(t,T['cta'][0],T['cta'][0]+1))
        if tr>0: F.mist(c,205,330,tr); F.mist(c,1060,985,tr)
        a,b=T['big']; F.rim(c,cm,t); metros(F,c,cm,t,a,b,False); F.draw_names(c,fr,t); callout(F,c,cm,t,38)
        if wa>0: c.set_source_rgba(*F.rgb(F.PAPER),wa); c.paint()
    a=1-ss(t,4.85,5.15); F.text(c,CX,168,'What Are Your Odds Of A White Christmas?',88,F.INK,1,'c',a)
    a=win(t,*T['key'],.4,.3); F.text(c,CX,150+(1-a)*14,'The Taller And Whiter The Land, The Better Your Odds',68,F.INK,1,'c',a); F.text(c,CX,206+(1-a)*14,'Chance of at least 1 inch of snow on the ground on Dec. 25, from 1991–2020 weather records',36,F.MUTED,0,'c',a)
    a=ss(t,3.4,4.0)*(1-ss(t,T['tour'][0],T['tour'][0]+.4)); F.legend(c,CX-220,1006,440,a)
    for t0,t1,k,city,sub in F.HERO:
        a=win(t,t0,t1,.25,.2)
        if a>0: number(F,c,CX,196,k,city,sub,t,t0,a,(150,68,37))
    a0,b0=T['line']; a=win(t,a0+.1,a0+2.9,.35,.25); F.text(c,CX,160+(1-a)*14,'Where Is It More Likely Than Not?',84,F.INK,1,'c',a)
    a=win(t,a0+3.0,b0+.05,.35,.25)
    if a>0: number(F,c,CX,196,30.,'Of The Lower 48 Has Even Odds Or Better','In the other 70%, a white Christmas is less likely than not',t,a0+3.0,a,(150,60,37))
    a=ss(t,a0+2.6,a0+3.2)*(1-ss(t,T['big'][1]-.2,T['big'][1]+.1)); key2(F,c,CX,1022,a,31)
    a=win(t,*T['big'],.35,.25); F.text(c,CX,150+(1-a)*14,'Of The 25 Largest Metro Areas, Only One Tops 50%',72,F.INK,1,'c',a); F.text(c,CX,206+(1-a)*14,'Boston and Detroit come next at 35%, and 18 of the 25 are below 10%',38,F.MUTED,0,'c',a)
    a=win(t,T['now'][0],T['now'][1],.4,.3); F.text(c,CX,150+(1-a)*14,'Snow Covered 18% Of The Lower 48 On Dec. 21',72,F.INK,1,'c',a); F.text(c,CX,206+(1-a)*14,'White marks land with at least 0.4 inch on the ground that morning',38,F.MUTED,0,'c',a)
    if wa>0: world(F,c,t,wa)
    a0,b0=T['cta']; a=ss(t,a0+.1,a0+.6)
    if a>0:
        F.text(c,CX,132,'Find Your Town’s Odds',84,F.INK,1,'c',a); F.searchbox(c,CX-330,168,660,88,t-a0-.8,a); found(F,c,cm,t,a*F.back((t-a0-1.9)/.4) if t>a0+1.9 else 0,40)
        F.text(c,CX,978,'thenewsindata.com',72,F.GREEN,1,'c',a); F.text(c,CX,1030,'Every U.S. town and ZIP code. The link is in the description.',34,F.MUTED,0,'c',a)
    F.brand(c,48,56,25,'l'); a=1-ss(t,T['cta'][0],T['cta'][0]+.4); s=SRC
    if t>=T['world'][0]+.2: s='Source: NOAA Global Historical Climatology Network Daily, Dec. 25 snow depth, 1991–2020'
    elif t>=T['now'][0]: s='Source: NOAA National Snow Analysis, Dec. 21, 2026'
    F.text(c,48,1052,s,24,F.MUTED,0,'l',a); F.text(c,W-48,1052,'thenewsindata.com',25,F.GREEN,1,'r',a)
PICK=['Moscow','Quebec City','Montreal','Helsinki','Oslo','Toronto','Berlin','Zurich']
def world(F,c,t,wa):
    a0,b0=F.T['world']; CX=F.W/2; F.text(c,CX,150,'White Christmases Abroad, 1991 To 2020',72,F.INK,1,'c',wa); F.text(c,CX,206,'Each square is one Christmas. White squares had at least 1 inch of snow on the ground.',36,F.MUTED,0,'c',wa)
    D={w[0]:w for w in WORLD}; cw,ch,gx,gy=404,342,28,30; X0=(F.W-4*cw-3*gx)/2; Y0=256
    for i,n in enumerate(PICK):
        w=D[n]; x=X0+(i%4)*(cw+gx); y=Y0+(i//4)*(ch+gy); a=wa*F.ss(t,a0+.1+i*.06,a0+.5+i*.06); F.shadow(c,x,y,cw,ch,18,.16*a,14); F.rrect(c,x,y,cw,ch,18); c.set_source_rgba(*F.rgb('0f4a36'),a); c.fill()
        ys=w[3]; tot=sum(v>=0 for v in ys); wh=sum(v==1 for v in ys); assert tot==w[5] and round(100*wh/tot)==w[2],(n,wh,tot,w[2])
        F.text(c,x+26,y+62,n,44,'ffffff',1,'l',a); F.text(c,x+cw-26,y+62,f'{w[2]}%',44,'ffffff',1,'r',a); F.text(c,x+26,y+102,f'{wh} of {tot} Christmases',30,'c9e0d5',0,'l',a)
        g=5.6; q=(cw-52-9*g)/10
        for j,v in enumerate(ys):
            p=F.back((t-a0-.55-j*.062-(i%4)*.05)/.32)
            if p<=0: continue
            qx,qy=x+26+(j%10)*(q+g)+q/2,y+142+(j//10)*(q+g+22)+q/2; r=q*.5*min(1.12,p); F.rrect(c,qx-r,qy-r,2*r,2*r,5)
            if v==1: c.set_source_rgba(1,1,1,a); c.fill()
            elif v==0: c.set_source_rgba(1,1,1,.10*a); c.fill_preserve(); c.set_line_width(1.6); c.set_source_rgba(1,1,1,.34*a); c.stroke()
            else: c.new_path(); c.arc(qx,qy,3,0,7); c.set_source_rgba(1,1,1,.45*a); c.fill()
        for r,yr in enumerate(('1991','2001','2011')): F.text(c,x+26,y+142+r*(q+g+22)+q+19,yr,20,'9fc9b6',0,'l',a*F.ss(t,a0+.6,a0+1))
def overlay(F,c,t,cm,fr,wa):
    if F.TALL: tall(F,c,t,cm,fr)
    else: wide(F,c,t,cm,fr,wa)
