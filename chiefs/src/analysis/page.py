# Render the story page locally at desktop and phone width, and work the controls and the appendix.
import sys, threading, http.server, functools, json
from playwright.sync_api import sync_playwright
R='/home/claude/newsindata-stories'; O='/home/claude/work/chiefs/shots/'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',8766),functools.partial(Q,directory=R)); threading.Thread(target=s.serve_forever,daemon=True).start()
h=open(R+'/chiefs/post-body.html').read().replace('https://stories.thenewsindata.com/','http://127.0.0.1:8766/')
open(R+'/_t.html','w').write('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>body{margin:0 auto;max-width:700px;padding:0 20px;font:19px/1.6 Helvetica,Arial,sans-serif;color:#222}img{max-width:100%}</style>'+h)
J=json.load(open(R+'/chiefs/games.json')); G=J['games']; SQ=J['sq']
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,w,hh,sc,touch in (('desk',1100,900,1,False),('phone',390,844,2,True)):
        c=b.new_context(viewport={'width':w,'height':hh},device_scale_factor=sc,has_touch=touch,is_mobile=touch); g=c.new_page(); er=[]; g.on('console',lambda m:er.append(m.text) if m.type=='error' else None); g.on('pageerror',lambda e:er.append(str(e)))
        g.goto('http://127.0.0.1:8766/_t.html'); g.wait_for_selector('.nkc .hit'); g.wait_for_selector('.nkc select'); g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(900)
        print(nm,'sideways',g.evaluate('document.documentElement.scrollWidth-innerWidth'),'svg',g.evaluate("document.querySelectorAll('svg').length"),'broken',g.evaluate("[...document.images].filter(i=>i.src.includes('127')&&!i.naturalWidth).map(i=>i.src)"),'images',g.evaluate("[...document.querySelectorAll('.nid-mpl img')].map(i=>i.currentSrc.split('/').pop())"))
        g.evaluate("document.querySelector('#nid-kc-games').scrollIntoView()"); g.wait_for_timeout(300); bx=g.locator('.hit').bounding_box(); bad=0
        for i in range(0,160,7): # tap a spread of squares and confirm each opens its own game
            q=SQ['m' if touch else 'd']; x=bx['x']+(q['p'][i][0]+q['w']/2)*bx['width']; y=bx['y']+(q['p'][i][1]+q['h']/2)*bx['height']; g.mouse.click(x,y) if not touch else g.touchscreen.tap(x,y); t=g.inner_text('.pn .hd'); d=G[i][0].split('-'); bad+=(str(int(d[2]))+', '+d[0]) not in t
        print('  taps that opened the wrong game:',bad,'| last:',t.replace('\n',' | ')); g.click('.nkc button:has-text("Hurt most")'); print('  hurt most:',g.inner_text('.pn .hd').replace('\n',' | '))
        g.locator('#nid-kc-games').screenshot(path=O+nm+'-games.png'); print('  picker:',g.inner_text('.ln')); g.select_option('.nkc select',label='Baltimore Ravens'); g.wait_for_timeout(300); print('  ',g.inner_text('.ln'))
        g.click('.nid-ap summary'); g.wait_for_timeout(200); g.locator('.nid-ap').screenshot(path=O+nm+'-ap.png'); g.locator('.nid-up').screenshot(path=O+nm+'-up.png'); print('  after opening the appendix, sideways',g.evaluate('document.documentElement.scrollWidth-innerWidth'),'errors',[e for e in er if 'ERR_' not in e][:4])
    b.close()
s.shutdown(); import os; os.remove(R+'/_t.html')
