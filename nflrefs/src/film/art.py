"""The Reel cover (1080x1920) and the YouTube thumbnail (1280x720).  python3 art.py tall|wide"""
import sys, os; MODE=sys.argv[1]; sys.argv=['film.py',MODE,'x']; import film as F; from film import *
sys.path[:0]=['/home/claude/newsindata-stories/corrupt/src']; from kit import Page, plt
import re; src=open('plates.py').read(); ns=dict(np=np,Page=Page,plt=plt,W=W,H=H,TALL=TALL,INK='#13241b')
exec(src[src.index('def page(bg=True)'):src.index('# ---------- layout')].replace("P=page(False); w=max","P=page(False); w=max"),ns); title=ns['title']
def put(im,t,a=1.): q,x,y=t; over(im,q,x,y,a)
SH=(16,1.0,5)
if TALL:
    im=turf(HX[1],HX[0]); 
    for k,X,Y,s,a in ((3,-330,560,290,.2),(1,330,570,280,1.1),(13,-300,-430,330,2.0),(9,70,-560,340,.4),(10,370,-400,290,3.0),(4,250,-800,280,5.0),(11,-330,-790,250,.9)): throw(im,k,99,0,X,Y,s,a)
    put(im,title('How Often\nRoughing Gets Called\nDepends On\nThe NFL Ref',132,690,'#ffffff',1.12,SH)); cv2.imwrite('nfl-refs-reel-cover.jpg',im[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,95])
else:
    im=turf(HX[1],HX[0],0.); rows=[r[2] for r in LAY['race']]; assert (max(rows),min(rows))==(62,19)
    for k,X,Y,s_,an in ((9,18,-262,330,.3),(13,12,130,290,2.0)): throw(im,k,99,0,X,Y,s_,an)
    def at(t,px,x,base,col): q,x0,y0=title(t,px,900,col,1.1,SH); over(im,q,x-q.shape[1]//2,base-(900-y0))
    at('Roughing Flags Per 100 Games',122,960,170,'#ffffff'); at('62',600,470,690,'#ffd21f'); at('19',600,1450,690,'#ffd21f'); at('Strictest Ref',120,470,900,'#ffffff'); at('Most Lenient',120,1450,900,'#ffffff')
    cv2.imwrite('nfl-refs-youtube-thumb.jpg',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA)[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,94])
