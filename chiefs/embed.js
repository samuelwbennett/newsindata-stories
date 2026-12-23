/* The News in Data: what penalties have been worth to Mahomes' Chiefs.
   The charts are matplotlib images (chiefs/src/charts.py). This script adds two things around them:
   #nid-kc-games   tap a square in the heat map to read that game's biggest calls
   #nid-kc-seasons pick a team or quarterback and swap in its image
   Without it, both blocks still show their charts. */
(function(){
var BASE='https://stories.thenewsindata.com/chiefs/',V='5';
if(window.__nidKC)return;window.__nidKC=1;
var me=document.currentScript;if(me&&/^(http:\/\/(127|localhost)|file:)/.test(me.src))BASE=me.src.replace(/embed\.js.*$/,'');
var G='#e31837',DK='#2d2a2a',F='"Times New Roman",Times,serif';
var css='.nkc{font-family:'+F+';color:#1f1b1b;max-width:620px;margin:2.4em auto}.nkc *{box-sizing:border-box}.nkc img{display:block;width:100%;height:auto;border:0!important}'
+'.nkc .map{position:relative}.nkc .hit{position:absolute;left:0;top:0;width:100%;height:100%;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent}.nkc .on{position:absolute;box-shadow:0 0 0 2px #ffb81c,0 0 0 3.5px #1f1b1b;pointer-events:none;transition:left .12s,top .12s}'
+'.nkc .pn{border-top:4px solid #e31837;box-shadow:inset 0 3px 0 #ffb81c;margin-top:4px;padding-top:12px;min-height:250px}.nkc .hd{display:flex;gap:12px;align-items:flex-start;justify-content:space-between}'
+'.nkc .hd b{font-size:21px;line-height:1.15;display:block}.nkc .hd span{font-size:16px;line-height:1.3;color:#6d6766;display:block;margin-top:3px}.nkc .big{font-size:36px;font-weight:700;line-height:1;white-space:nowrap;text-align:right}.nkc .big small{display:block;font-size:14px;font-weight:400;color:#6d6766;margin-top:5px}'
+'.nkc .ls{margin:10px 0 0}.nkc .r{display:grid;grid-template-columns:54px 1fr;gap:10px;font-size:18px;line-height:1.28;padding:8px 0;border-top:1px solid #e6e1df}.nkc .r em{font-style:normal;color:#6d6766;white-space:nowrap}'
+'.nkc .bt{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:12px 0}.nkc button,.nkc select{font:700 16px/1 '+F+';color:#1f1b1b;background:#fff;border:1.5px solid #1f1b1b;border-radius:3px;padding:0 13px;height:42px;cursor:pointer;margin:0;width:auto;letter-spacing:0;text-transform:none}'
+'.nkc button:hover{background:#fff1cf}.nkc button[aria-pressed=true]{background:#e31837;border-color:#e31837;color:#fff}.nkc button:focus-visible,.nkc select:focus-visible{outline:3px solid #e31837;outline-offset:2px}.nkc select{max-width:100%;padding:0 8px}'
+'.nkc .t{font:700 26px/1.12 '+F+';text-align:center;margin:0 0 4px}.nkc .s{font:italic 400 17px/1.35 '+F+';text-align:center;color:#6d6766;margin:2px auto 10px}.nkc .ln{font:400 19px/1.4 '+F+';text-align:center;margin:8px auto 0;max-width:580px;min-height:50px}.nkc .ln b{color:#e31837}'
+'@media(max-width:520px){.nkc .hd b{font-size:18.5px}.nkc .big{font-size:30px}.nkc .big small{font-size:13px}.nkc .r{grid-template-columns:46px 1fr;font-size:17px}.nkc .pn{min-height:300px}.nkc .four{display:grid;grid-template-columns:1fr 1fr}.nkc button{padding:0 11px;font-size:15px}.nkc .t{font-size:23px}.nkc .ln{font-size:18px}}';
var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
/* the story page's own colors, for a copy of the post that doesn't carry them in <style id="nid-kc"> */
if(!document.getElementById('nid-kc')&&document.querySelector('.nid-a')){var sk=document.createElement('style');sk.id='nid-kc';sk.textContent="#siteWrapper .blog-item-category,#siteWrapper .blog-author-name,#siteWrapper .nie-follow a,#siteWrapper .nie .nie-note a,#siteWrapper .npc .npc-note a,#siteWrapper .nid-reuse a,#siteWrapper .nid-mini .o{color:#c8102e!important}#siteWrapper .nid-a>p a,#siteWrapper .nid-a figcaption a,#siteWrapper .nid-ap a{color:#c8102e!important;border-bottom:0!important;text-decoration:underline!important;text-decoration-color:#ffb81c!important;text-decoration-thickness:2px!important;text-underline-offset:3px!important}#siteWrapper .nid-a>p a:hover,#siteWrapper .nid-a figcaption a:hover,#siteWrapper .nid-ap a:hover{background:#ffe7b0!important}#siteWrapper .nid-a h2{color:#e31837!important}#siteWrapper .nie .nie-k,#siteWrapper .nid-use .lbl,#siteWrapper .nid-more .k,#siteWrapper .npc .npc-k{color:#e31837!important}#siteWrapper .nie button:hover,#siteWrapper .nid-use a:hover,#siteWrapper .nid-use button:hover{border-color:#e31837!important;background:#fff6df!important}#siteWrapper .nie-bar{background:#f5f2f1!important}#siteWrapper .nie-bar i{background:#ffe7b0!important}#siteWrapper .nie-bar.me i{background:#ffb81c!important}#siteWrapper .nid-use:not(.nid-mini){background:#fff8e8!important;border-color:#f3dfae!important}#siteWrapper .nid-use .pr,#siteWrapper .npc .npc-cta{background:#e31837!important;border-color:#e31837!important;color:#fff!important}#siteWrapper .nid-use .pr:hover,#siteWrapper .npc .npc-cta:hover{background:#a50d25!important;border-color:#a50d25!important}#siteWrapper .nid-use .pk button{border-color:#f3dfae!important}#siteWrapper .nid-use .pk button[aria-pressed=true]{border-color:#e31837!important;box-shadow:0 0 0 2px #e31837!important}#siteWrapper .nid-mini .o:hover{background:none!important}#siteWrapper .nyt{--g:#e31837;--ink:#1f1b1b}#siteWrapper .nig-story{--g:#e31837;--gd:#a50d25;border-bottom:7px solid #ffb81c}#siteWrapper .nig-story a.nig-cta{background:#ffb81c!important}#siteWrapper .nig-story .nig-pill i{background:#ffb81c!important;animation:none!important}#siteWrapper .nie-bar.me span::after{color:#1f1b1b!important}#siteWrapper .blog-meta-item--author::before{box-shadow:0 0 0 2px #fff,0 0 0 4px #ffb81c!important}#siteWrapper .nid-a .nid-rel a{border-left-color:#e31837!important}#siteWrapper .nid-a .nid-rel a:hover{border-color:#e31837!important}#siteWrapper .nid-a .nid-rel-k,#siteWrapper .nid-a .nid-rel-go,#siteWrapper .nid-a .nid-ap summary:after{color:#e31837!important}#siteWrapper .nid-a .nid-up{border-left-color:#e31837!important;background:#fff8e8!important;padding:12px 16px!important}";document.head.appendChild(sk)}
function el(t,a,h){var e=document.createElement(t);for(var k in a||{})e.setAttribute(k,a[k]);if(h!=null)e.innerHTML=h;return e}
function get(f){return fetch(BASE+f+'?v='+V).then(function(r){if(!r.ok)throw 0;return r.json()})}
function sg(v,d){var a=Math.abs(v).toFixed(d==null?1:d);return +a===0?a:(v>0?'+':'−')+a}
function bn(v){return '<b style="color:'+(v>=0?G:DK)+'">'+sg(v)+'</b>'}
function ord(n){var s=['th','st','nd','rd'],v=n%100;return n+(s[(v-20)%10]||s[v]||s[0])}
var MO=['Jan.','Feb.','March','April','May','June','July','Aug.','Sept.','Oct.','Nov.','Dec.'],RD={19:'Wild card',20:'Divisional round',21:'AFC title game',22:'Super Bowl'};
function day(s){var p=s.split('-');return MO[+p[1]-1]+' '+(+p[2])+', '+p[0]}

/* ---------- tap a game in the heat map ---------- */
function games(box,J){
  var N=J.nick,D=J.games,sel=D.length-1,img=box.querySelector('img');if(!img)return;
  box.className+=' nkc';var map=el('div',{'class':'map'}),pic=img.closest('picture')||img;pic.parentNode.insertBefore(map,pic);map.appendChild(pic);
  var hit=el('div',{'class':'hit','aria-hidden':'true'}),on=el('div',{'class':'on'});map.appendChild(hit);map.appendChild(on);
  var pn=el('div',{'class':'pn','aria-live':'polite'}),bt=el('div',{'class':'bt four'});box.appendChild(el('div',{'class':'s'},'Tap any square to see that game’s biggest calls.'));box.appendChild(pn);box.appendChild(bt);
  var order=D.map(function(g,i){return i}).sort(function(a,b){return D[b][7]-D[a][7]}),hi=-1,lo=-1;
  [['‹ Previous',function(){pick(Math.max(0,sel-1))}],['Next ›',function(){pick(Math.min(D.length-1,sel+1))}],['Helped most',function(){hi=(hi+1)%10;pick(order[hi])}],['Hurt most',function(){lo=(lo+1)%10;pick(order[order.length-1-lo])}]].forEach(function(b){var e=el('button',{type:'button'},b[0]);e.onclick=b[1];bt.appendChild(e)});
  function geo(){return J.sq[/phone/.test(img.currentSrc||img.src)?'m':'d']}
  function lay(){var q=geo(),c=q.p[sel];on.style.left=c[0]*100+'%';on.style.top=c[1]*100+'%';on.style.width=q.w*100+'%';on.style.height=q.h*100+'%'}
  function at(e){var b=hit.getBoundingClientRect(),q=geo(),x=(e.clientX-b.left)/b.width,y=(e.clientY-b.top)/b.height;for(var i=0;i<D.length;i++)if(x>=q.p[i][0]&&x<q.p[i][0]+q.w&&y>=q.p[i][1]&&y<q.p[i][1]+q.h)return i;return -1}
  hit.addEventListener('click',function(e){var i=at(e);if(i>=0)pick(i)});
  if(window.matchMedia&&matchMedia('(hover:hover)').matches)hit.addEventListener('mousemove',function(e){var i=at(e);if(i>=0&&i!==sel)pick(i)});
  function pick(i){sel=i;lay();panel()}
  function panel(){
    var g=D[sel],o=N[g[4]],kc=g[5],op=g[6],sc=kc>op?'Chiefs '+kc+', '+o+' '+op:(kc<op?o+' '+op+', Chiefs '+kc:'Chiefs '+kc+', '+o+' '+op),v=g[7];
    var h='<div class="hd"><div><b>'+sc+'</b><span>'+day(g[0])+(g[2]>18?' · '+RD[g[2]]:' · Week '+g[2])+', '+(g[3]===1?'at home':g[3]===-1?'on the road':'neutral site')+'<br>'+g[8]+' flag'+(g[8]===1?'':'s')+' on the '+o+', '+g[9]+' on the Chiefs</span></div><div class="big" style="color:'+(v>=0?G:DK)+'">'+sg(v)+'<small>points to the Chiefs</small></div></div><div class="ls" role="list">';
    g[12].forEach(function(c){var p=/^(wiped|gave|brought)/.test(c[6]);h+='<div class="r" role="listitem"><b style="color:'+(c[5]>=0?G:DK)+'">'+sg(c[5])+'</b><span>'+c[3]+(c[4]?' on '+c[4]:'')+' ('+N[c[2]]+')'+(p?' '+c[6]:', '+c[6])+' <em>'+c[0]+' '+c[1]+'</em></span></div>'});
    pn.innerHTML=h+'</div>';
  }
  lay();panel();img.addEventListener('load',lay);window.addEventListener('resize',lay);
}

/* ---------- pick a team or quarterback ---------- */
var FULL={ARI:'Arizona',ATL:'Atlanta',BAL:'Baltimore',BUF:'Buffalo',CAR:'Carolina',CHI:'Chicago',CIN:'Cincinnati',CLE:'Cleveland',DAL:'Dallas',DEN:'Denver',DET:'Detroit',GB:'Green Bay',HOU:'Houston',IND:'Indianapolis',JAX:'Jacksonville',KC:'Kansas City',LA:'Los Angeles',LAC:'Los Angeles',LV:'Las Vegas',MIA:'Miami',MIN:'Minnesota',NE:'New England',NO:'New Orleans',NYG:'New York',NYJ:'New York',PHI:'Philadelphia',PIT:'Pittsburgh',SEA:'Seattle',SF:'San Francisco',TB:'Tampa Bay',TEN:'Tennessee',WAS:'Washington'};
function seasons(box,J){
  var N=J.nick,S=J.sum,mode='t',cur='KC',img=box.querySelector('img');if(!img)return;box.className+=' nkc';
  var top=el('div');box.insertBefore(top,box.firstChild);top.appendChild(el('div',{'class':'t'},'Pick Any Team Or Quarterback'));
  var bar=el('div',{'class':'bt'}),bT=el('button',{type:'button'},'Teams'),bQ=el('button',{type:'button'},'Quarterbacks'),se=el('select',{'aria-label':'Pick a team or quarterback'});bar.appendChild(bT);bar.appendChild(bQ);bar.appendChild(se);top.appendChild(bar);
  var ln=el('div',{'class':'ln','aria-live':'polite'});box.appendChild(ln);
  function last(k){return J.qbs[k][0].split(' ').slice(1).join(' ')+' '+J.qbs[k][0]}
  var qk=Object.keys(J.qbs).filter(function(k){return J.qbs[k][1]>=48}).sort(function(a,b){return last(a)<last(b)?-1:1}),tk=Object.keys(FULL).sort(function(a,b){return FULL[a]+N[a]<FULL[b]+N[b]?-1:1});
  function name(k){return FULL[k]&&mode==='t'?FULL[k]+' '+N[k]:J.qbs[k][0]}
  function fill(){se.innerHTML='';(mode==='t'?tk:qk).forEach(function(k){se.appendChild(el('option',{value:k},name(k)))});se.value=cur;bT.setAttribute('aria-pressed',mode==='t');bQ.setAttribute('aria-pressed',mode==='q')}
  function show(first){
    if(!first){var k=cur,n=new Image();n.onload=function(){if(k===cur){img.src=n.src;img.alt='Line chart of net points per game from penalties by season for '+name(k)}};n.src=BASE+'s/'+k+'.png?v='+V}
    var a,b,t;
    if(mode==='t'){a=S.t18[cur];b=S.p18[cur];t='The '+N[cur]+' are at '+bn(a[0])+' points a game since 2018, '+ord(a[2])+' of '+S.nt18+' teams, with '+bn(S.hr[cur][0])+' at home and '+bn(S.hr[cur][2])+' on the road.'+(b?' In '+b[1]+' playoff games they are at '+bn(b[0])+', '+ord(b[2])+' of '+S.np18+'.':' They have played fewer than five playoff games in that time.')}
    else{a=S.q[cur];b=S.qp[cur];t=J.qbs[cur][0]+' is at '+bn(a[0])+' points a start since 1999, '+ord(a[2])+' of '+S.nq+' quarterbacks with at least 48 regular-season starts.'+(b?' In '+b[1]+' playoff starts he is at '+bn(b[0])+', '+ord(b[2])+' of '+S.nqp+'.':'')}
    ln.innerHTML=t;
  }
  bT.onclick=function(){if(mode!=='t'){mode='t';cur='KC';fill();show()}};bQ.onclick=function(){if(mode!=='q'){mode='q';cur='00-0033873';fill();show()}};se.onchange=function(){cur=se.value;show()};
  fill();show(1);
}
function go(){
  var a=document.getElementById('nid-kc-games'),b=document.getElementById('nid-kc-seasons');
  if(a)get('games.json').then(function(J){games(a,J)}).catch(function(){});
  if(b)get('seasons.json').then(function(J){seasons(b,J)}).catch(function(){});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
