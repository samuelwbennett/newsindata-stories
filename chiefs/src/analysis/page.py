# Render the story page locally at desktop and phone width, and work the two controls.
import sys, threading, http.server, functools, re
from playwright.sync_api import sync_playwright
R='/home/claude/newsindata-stories'; O='/home/claude/work/chiefs/shots/'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',8765),functools.partial(Q,directory=R)); threading.Thread(target=s.serve_forever,daemon=True).start()
h=open(R+'/chiefs/post-body.html').read().replace('https://stories.thenewsindata.com/','http://127.0.0.1:8765/')
open(R+'/_t.html','w').write('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>body{margin:0 auto;max-width:760px;padding:0 20px;font:19px/1.6 Georgia,serif;color:#222}img{max-width:100%}</style>'+h)
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,w,hh,sc,touch in (('desk',1100,900,1,False),('phone',390,844,2,True)):
        c=b.new_context(viewport={'width':w,'height':hh},device_scale_factor=sc,has_touch=touch,is_mobile=touch); g=c.new_page(); er=[]; g.on('console',lambda m:er.append(m.text) if m.type=='error' else None); g.on('pageerror',lambda e:er.append(str(e)))
        g.goto('http://127.0.0.1:8765/_t.html'); g.wait_for_selector('.nkc .hit'); g.wait_for_selector('.nkc select'); g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(900)
        print(nm,'sideways scroll',g.evaluate('document.documentElement.scrollWidth-innerWidth'),'svg elements',g.evaluate("document.querySelectorAll('svg').length"),'grid image',g.evaluate("document.querySelector('#nid-kc-games img').currentSrc.split('/').pop()"),'broken local images',g.evaluate("[...document.images].filter(i=>i.src.includes('127')&&!i.naturalWidth).map(i=>i.src)"))
        g.locator('#nid-kc-games').screenshot(path=O+nm+'-games.png')
        bx=g.locator('.hit').bounding_box(); q=g.evaluate("fetch('/chiefs/games.json').then(r=>r.json()).then(j=>j.geo)")['m' if nm=='phone' else 'd']; cw=bx['width']/(22+q[4]); rh=bx['height']/9
        def tap(week,row): 
            x=bx['x']+(week-1+(q[4] if week>18 else 0)+.5)*cw; y=bx['y']+(row+.5)*rh
            g.mouse.click(x,y) if not touch else g.touchscreen.tap(x,y); g.wait_for_timeout(80); return g.inner_text('.pn .hd').replace('\n',' | ')
        g.evaluate("document.querySelector('#nid-kc-games').scrollIntoView()"); g.wait_for_timeout(300); bx=g.locator('.hit').bounding_box()
        print('  tap 2018 wk1:',tap(1,0)); print('  tap 2022 Super Bowl:',tap(22,4)); print('  tap 2025 wk5:',tap(5,7)); print('  empty 2019 wk8:',tap(8,1))
        for t in ('Helped most','Hurt most','‹ Previous','Next ›'): g.click(f'.nkc button:has-text("{t}")'); print('  ',t,'->',g.inner_text('.pn .hd').replace('\n',' | '))
        g.click('button:has-text("Quarterbacks")'); g.wait_for_timeout(400); print('  picker QB:',g.evaluate("document.querySelector('#nid-kc-seasons img').src.split('/').pop()"),g.inner_text('.ln')); g.select_option('.nkc select',label='Tom Brady'); g.wait_for_timeout(400); print('  ',g.evaluate("document.querySelector('#nid-kc-seasons img').src.split('/').pop()"),g.inner_text('.ln')); g.locator('#nid-kc-seasons').screenshot(path=O+nm+'-seasons.png'); g.click('button:has-text("Teams")'); g.select_option('.nkc select',label='Cincinnati Bengals'); g.wait_for_timeout(300); print('  ',g.inner_text('.ln'),'| options',g.evaluate("document.querySelectorAll('.nkc select option').length"))
        print('  errors',[e for e in er if 'ERR_' not in e][:4],'height',g.evaluate('document.body.scrollHeight'))
    b.close()
s.shutdown(); import os; os.remove(R+'/_t.html')
