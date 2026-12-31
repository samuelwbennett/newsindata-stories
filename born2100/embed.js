/* The News in Data: look up a birth year. The flowers are matplotlib pictures (born2100/src/sprite.py), 101 of them on one sheet;
   table.json (born2100/src/table.py) holds one character per number, worked out from U.N. death rates. */
(function(){
var BASE='https://stories.thenewsindata.com/born2100/',V='1';
if(window.__nidBorn)return;window.__nidBorn=1;
var me=document.currentScript;if(me&&/^(http:\/\/(127|localhost)|file:)/.test(me.src))BASE=me.src.replace(/embed\.js.*$/,'');
var F='"Times New Roman",Times,serif',S=150;
var css='.nbn{font-family:'+F+';color:#13241b;max-width:620px;margin:2.4em auto;border-top:4px solid #007a55;border-bottom:1px solid #dfe6e2;padding:16px 0 18px}.nbn *{box-sizing:border-box}'
+'.nbn .t{font:700 28px/1.12 '+F+';text-align:center;margin:0 0 12px}.nbn .c{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;align-items:center;margin:0 0 14px;font-size:19px}'
+'.nbn .l{display:inline-flex;gap:10px;align-items:center;white-space:nowrap;max-width:100%}.nbn select{font:700 17px/1 '+F+';color:#13241b;background:#fff;border:1.5px solid #13241b;border-radius:3px;padding:0 8px;height:44px;margin:0;width:auto;min-width:0;flex:0 1 auto;max-width:300px;letter-spacing:0}.nbn select:focus-visible{outline:3px solid #007a55;outline-offset:2px}'
+'.nbn .g{display:grid;grid-template-columns:1fr 1fr;gap:18px}.nbn .b{text-align:center}.nbn .f{width:'+S+'px;height:'+S+'px;margin:0 auto;background-repeat:no-repeat;background-size:'+S*10+'px '+S*11+'px}'
+'.nbn .n{font:700 34px/1 '+F+';color:#007a55;margin:8px 0 6px;white-space:nowrap}.nbn .w{font-size:19px;line-height:1.3;margin:0 auto;max-width:270px}'
+'@media(max-width:520px){.nbn .t{font-size:25px}.nbn .g{grid-template-columns:1fr;gap:16px}.nbn .b{display:grid;grid-template-columns:126px 1fr;gap:14px;align-items:center;text-align:left}.nbn .f{transform:scale(.84);transform-origin:left center;margin:-12px 0}.nbn .n{font-size:30px;margin:0 0 4px}.nbn .w{font-size:18.5px;margin:0}.nbn select{max-width:230px}}';
var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
function el(t,a,h){var e=document.createElement(t);for(var k in a||{})e.setAttribute(k,a[k]);if(h!=null)e.innerHTML=h;return e}
function go(box,J){
  var A={},i;for(i=0;i<J.a.length;i++)A[J.a[i]]=i;
  box.className+=' nbn';box.innerHTML='';box.appendChild(el('div',{'class':'t'},'Find Your Birth Year'));
  var c=el('div',{'class':'c hint'}),place=el('select',{'aria-label':'Where you were born'}),year=el('select',{'aria-label':'The year you were born'});
  J.c.forEach(function(r,k){var o=el('option',{value:k});o.textContent=r[0];place.appendChild(o)});for(i=2026;i>=1950;i--){var o=el('option',{value:i});o.textContent=i;year.appendChild(o)}
  [['Born in',place],['in',year]].forEach(function(q){var l=el('span',{'class':'l'});l.appendChild(el('span',{},q[0]));l.appendChild(q[1]);c.appendChild(l)});box.appendChild(c);
  var g=el('div',{'class':'g','aria-live':'polite'}),P=[0,1].map(function(){var b=el('div',{'class':'b'}),f=el('div',{'class':'f','aria-hidden':'true'}),x=el('div'),n=el('div',{'class':'n'}),w=el('div',{'class':'w'});f.style.backgroundImage='url('+BASE+'flowers.png?v='+V+')';x.appendChild(n);x.appendChild(w);b.appendChild(f);b.appendChild(x);g.appendChild(b);return {f:f,n:n,w:w}});box.appendChild(g);
  function set(p,v,t){p.f.style.backgroundPosition=-(v%10)*S+'px '+-Math.floor(v/10)*S+'px';p.n.textContent=v+' of 100';p.w.textContent=t}
  function show(){var r=J.c[+place.value],y=+year.value,world=r[0]==='World',nm=world?'worldwide':'in '+(r[1]?'the ':'')+r[0],a=A[r[2][y-1950]],b=A[r[2][77]];
    set(P[0],a,'babies born '+nm+' in '+y+' are alive to see 2027');set(P[1],b,'babies born '+(world?'worldwide':'there')+' in 2027 are on track to see 2100')}
  var us=0;J.c.forEach(function(r,k){if(r[0]==='United States')us=k});place.value=us;year.value=1980;place.onchange=year.onchange=show;show();
}
var box=document.getElementById('nid-born-year');if(!box)return;
fetch(BASE+'table.json?v='+V).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(J){go(box,J)}).catch(function(){});
})();
