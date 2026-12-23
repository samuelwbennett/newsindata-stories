/* The News in Data: what penalties have been worth to Mahomes' Chiefs.
   The charts are matplotlib images (chiefs/src/charts.py). This script adds two things around them:
   #nid-kc-games   tap a square in the heat map to read that game's biggest calls
   #nid-kc-seasons pick a team or quarterback and swap in its image
   Without it, both blocks still show their charts. */
(function(){
var BASE='https://stories.thenewsindata.com/chiefs/',V='1';
if(window.__nidKC)return;window.__nidKC=1;
var me=document.currentScript;if(me&&/^(http:\/\/(127|localhost)|file:)/.test(me.src))BASE=me.src.replace(/embed\.js.*$/,'');
var G='#007a55',DK='#2f3b35',F='"Times New Roman",Times,serif';
var css='.nkc{font-family:'+F+';color:#13241b;max-width:620px;margin:2.4em auto}.nkc *{box-sizing:border-box}.nkc img{display:block;width:100%;height:auto;border:0!important}'
+'.nkc .map{position:relative}.nkc .hit{position:absolute;cursor:pointer;touch-action:manipulation}.nkc .on{position:absolute;border:3px solid #000;pointer-events:none;transition:left .12s,top .12s}'
+'.nkc .pn{border-top:2px solid #000;margin-top:4px;padding-top:12px;min-height:250px}.nkc .hd{display:flex;gap:12px;align-items:flex-start;justify-content:space-between}'
+'.nkc .hd b{font-size:21px;line-height:1.15;display:block}.nkc .hd span{font-size:16px;line-height:1.3;color:#5f7268;display:block;margin-top:3px}.nkc .big{font-size:36px;font-weight:700;line-height:1;white-space:nowrap;text-align:right}.nkc .big small{display:block;font-size:14px;font-weight:400;color:#5f7268;margin-top:5px}'
+'.nkc ul{list-style:none!important;margin:10px 0 0!important;padding:0!important}.nkc li{display:grid;grid-template-columns:54px 1fr;gap:10px;font-size:17px;line-height:1.3;padding:7px 0;border-top:1px solid #dfe5e2;margin:0!important}.nkc li:before{content:none!important}.nkc li b{font-size:18px}.nkc li em{font-style:normal;color:#5f7268;white-space:nowrap}'
+'.nkc .bt{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:12px 0}.nkc button,.nkc select{font:700 16px/1 '+F+';color:#13241b;background:#fff;border:1.5px solid #13241b;border-radius:3px;padding:0 13px;height:42px;cursor:pointer;margin:0;width:auto;letter-spacing:0;text-transform:none}'
+'.nkc button:hover{background:#eef6f2}.nkc button[aria-pressed=true]{background:#13241b;color:#fff}.nkc button:focus-visible,.nkc select:focus-visible{outline:3px solid #007a55;outline-offset:2px}.nkc select{max-width:100%;padding:0 8px}'
+'.nkc .t{font:700 25px/1.12 '+F+'!important;text-align:center;margin:0 0 4px!important}.nkc .s{font:400 16px/1.35 '+F+'!important;text-align:center;color:#5f7268;margin:0 auto 6px!important;max-width:540px}.nkc .ln{font:400 18px/1.4 '+F+'!important;text-align:center;margin:8px auto 0!important;max-width:580px;min-height:50px}.nkc .ln b{color:#007a55}'
+'@media(max-width:520px){.nkc .hd b{font-size:18.5px}.nkc .big{font-size:30px}.nkc .big small{font-size:13px}.nkc li{grid-template-columns:46px 1fr;font-size:16px}.nkc .pn{min-height:300px}.nkc .four{display:grid;grid-template-columns:1fr 1fr}.nkc button{padding:0 11px;font-size:15px}.nkc .t{font-size:22px!important}.nkc .ln{font-size:17px!important}}';
var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
function el(t,a,h){var e=document.createElement(t);for(var k in a||{})e.setAttribute(k,a[k]);if(h!=null)e.innerHTML=h;return e}
function get(f){return fetch(BASE+f+'?v='+V).then(function(r){if(!r.ok)throw 0;return r.json()})}
function sg(v,d){var a=Math.abs(v).toFixed(d==null?1:d);return +a===0?a:(v>0?'+':'−')+a}
function ord(n){var s=['th','st','nd','rd'],v=n%100;return n+(s[(v-20)%10]||s[v]||s[0])}
var MO=['Jan.','Feb.','March','April','May','June','July','Aug.','Sept.','Oct.','Nov.','Dec.'],RD={19:'Wild card',20:'Divisional round',21:'AFC title game',22:'Super Bowl'};
function day(s){var p=s.split('-');return MO[+p[1]-1]+' '+(+p[2])+', '+p[0]}

/* ---------- tap a game in the heat map ---------- */
function games(box,J){
  var N=J.nick,D=J.games,sel=D.length-1,ys=[],img=box.querySelector('img');if(!img)return;
  D.forEach(function(g){if(ys.indexOf(g[1])<0)ys.push(g[1])});
  box.className+=' nkc';var map=el('div',{'class':'map'}),pic=img.closest('picture')||img;pic.parentNode.insertBefore(map,pic);map.appendChild(pic);
  var hit=el('div',{'class':'hit','aria-hidden':'true'}),on=el('div',{'class':'on'});map.appendChild(hit);map.appendChild(on);
  var pn=el('div',{'class':'pn','aria-live':'polite'}),bt=el('div',{'class':'bt four'});box.appendChild(el('p',{'class':'s'},'Tap any square to see that game’s biggest calls.'));box.appendChild(pn);box.appendChild(bt);
  var order=D.map(function(g,i){return i}).sort(function(a,b){return D[b][7]-D[a][7]}),hi=-1,lo=-1;
  [['‹ Previous',function(){pick(Math.max(0,sel-1))}],['Next ›',function(){pick(Math.min(D.length-1,sel+1))}],['Helped most',function(){hi=(hi+1)%10;pick(order[hi])}],['Hurt most',function(){lo=(lo+1)%10;pick(order[order.length-1-lo])}]].forEach(function(b){var e=el('button',{type:'button'},b[0]);e.onclick=b[1];bt.appendChild(e)});
  function geo(){return J.geo[/phone/.test(img.currentSrc||img.src)?'m':'d']}
  function cell(w,q){return w-1+(w>18?q[4]:0)}
  function lay(){var q=geo(),g=D[sel],cw=q[2]/(22+q[4]),rh=q[3]/ys.length;hit.style.left=q[0]*100+'%';hit.style.top=q[1]*100+'%';hit.style.width=q[2]*100+'%';hit.style.height=q[3]*100+'%';on.style.left=(q[0]+cell(g[2],q)*cw)*100+'%';on.style.top=(q[1]+ys.indexOf(g[1])*rh)*100+'%';on.style.width=cw*100+'%';on.style.height=rh*100+'%'}
  function at(e){var b=hit.getBoundingClientRect(),q=geo(),c=(e.clientX-b.left)/b.width*(22+q[4]),r=Math.floor((e.clientY-b.top)/b.height*ys.length),w=c<18?Math.floor(c)+1:(c>=18+q[4]?Math.floor(c-q[4])+1:0);for(var i=0;i<D.length;i++)if(D[i][1]===ys[r]&&D[i][2]===w)return i;return -1}
  hit.addEventListener('click',function(e){var i=at(e);if(i>=0)pick(i)});
  if(window.matchMedia&&matchMedia('(hover:hover)').matches)hit.addEventListener('mousemove',function(e){var i=at(e);if(i>=0&&i!==sel)pick(i)});
  function pick(i){sel=i;lay();panel()}
  function panel(){
    var g=D[sel],o=N[g[4]],kc=g[5],op=g[6],sc=kc>op?'Chiefs '+kc+', '+o+' '+op:(kc<op?o+' '+op+', Chiefs '+kc:'Chiefs '+kc+', '+o+' '+op),v=g[7];
    var h='<div class="hd"><div><b>'+sc+'</b><span>'+day(g[0])+(g[2]>18?' · '+RD[g[2]]:' · Week '+g[2])+'<br>'+g[8]+' flag'+(g[8]===1?'':'s')+' on the '+o+', '+g[9]+' on the Chiefs</span></div><div class="big" style="color:'+(v>=0?G:DK)+'">'+sg(v)+'<small>points to the Chiefs</small></div></div><ul>';
    g[12].forEach(function(c){var p=/^(wiped|gave|brought)/.test(c[6]);h+='<li><b style="color:'+(c[5]>=0?G:DK)+'">'+sg(c[5])+'</b><span>'+c[3]+(c[4]?' on '+c[4]:'')+' ('+N[c[2]]+')'+(p?' '+c[6]:', '+c[6])+' <em>'+c[0]+' '+c[1]+'</em></span></li>'});
    pn.innerHTML=h+'</ul>';
  }
  lay();panel();img.addEventListener('load',lay);window.addEventListener('resize',lay);
}

/* ---------- pick a team or quarterback ---------- */
var FULL={ARI:'Arizona',ATL:'Atlanta',BAL:'Baltimore',BUF:'Buffalo',CAR:'Carolina',CHI:'Chicago',CIN:'Cincinnati',CLE:'Cleveland',DAL:'Dallas',DEN:'Denver',DET:'Detroit',GB:'Green Bay',HOU:'Houston',IND:'Indianapolis',JAX:'Jacksonville',KC:'Kansas City',LA:'Los Angeles',LAC:'Los Angeles',LV:'Las Vegas',MIA:'Miami',MIN:'Minnesota',NE:'New England',NO:'New Orleans',NYG:'New York',NYJ:'New York',PHI:'Philadelphia',PIT:'Pittsburgh',SEA:'Seattle',SF:'San Francisco',TB:'Tampa Bay',TEN:'Tennessee',WAS:'Washington'};
function seasons(box,J){
  var N=J.nick,S=J.sum,mode='t',cur='KC',img=box.querySelector('img');if(!img)return;box.className+=' nkc';
  var top=el('div');box.insertBefore(top,box.firstChild);top.appendChild(el('p',{'class':'t'},'Pick Any Team Or Quarterback'));
  var bar=el('div',{'class':'bt'}),bT=el('button',{type:'button'},'Teams'),bQ=el('button',{type:'button'},'Quarterbacks'),se=el('select',{'aria-label':'Pick a team or quarterback'});bar.appendChild(bT);bar.appendChild(bQ);bar.appendChild(se);top.appendChild(bar);
  var ln=el('p',{'class':'ln','aria-live':'polite'});box.appendChild(ln);
  function last(k){return J.qbs[k][0].split(' ').slice(1).join(' ')+' '+J.qbs[k][0]}
  var qk=Object.keys(J.qbs).filter(function(k){return J.qbs[k][1]>=48}).sort(function(a,b){return last(a)<last(b)?-1:1}),tk=Object.keys(FULL).sort(function(a,b){return FULL[a]+N[a]<FULL[b]+N[b]?-1:1});
  function name(k){return FULL[k]&&mode==='t'?FULL[k]+' '+N[k]:J.qbs[k][0]}
  function fill(){se.innerHTML='';(mode==='t'?tk:qk).forEach(function(k){se.appendChild(el('option',{value:k},name(k)))});se.value=cur;bT.setAttribute('aria-pressed',mode==='t');bQ.setAttribute('aria-pressed',mode==='q')}
  function show(first){
    if(!first){var k=cur,n=new Image();n.onload=function(){if(k===cur){img.src=n.src;img.alt='Line chart of net points per game from penalties by season for '+name(k)}};n.src=BASE+'s/'+k+'.png?v='+V}
    var a,b,t;
    if(mode==='t'){a=S.t18[cur];b=S.p18[cur];t='The '+N[cur]+' are at <b>'+sg(a[0])+'</b> points a game since 2018, '+ord(a[2])+' of '+S.nt18+' teams.'+(b?' In '+b[1]+' playoff games they are at <b>'+sg(b[0])+'</b>, '+ord(b[2])+' of '+S.np18+'.':' They have played fewer than five playoff games in that time.')}
    else{a=S.q[cur];b=S.qp[cur];t=J.qbs[cur][0]+' is at <b>'+sg(a[0])+'</b> points a start since 1999, '+ord(a[2])+' of '+S.nq+' quarterbacks with at least 48 regular-season starts.'+(b?' In '+b[1]+' playoff starts he is at <b>'+sg(b[0])+'</b>, '+ord(b[2])+' of '+S.nqp+'.':'')}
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
