/* The News in Data: Pew, how Americans rate other countries (political-system angle), Dec. 8, 2026.
   Mounts: #nid-wp-system, #nid-wp-party, #nid-wp-gap, #nid-wp-home */
(function(){
if(window.__nidWp)return;window.__nidWp=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
/* positive, negative by attribute: food, athletes, music, quality of life, political system */
var D={'Italy':[[81,1],[29,2],[29,1],[52,4],[19,8]],'Mexico':[[77,3],[31,4],[41,9],[12,42],[11,40]],'Japan':[[63,3],[40,1],[26,6],[58,6],[33,8]],'China':[[61,6],[21,11],[12,11],[14,40],[5,58]],'France':[[49,3],[30,3],[25,2],[46,8],[23,15]],'South Korea':[[39,6],[22,4],[22,7],[33,14],[21,17]],'Germany':[[39,7],[31,3],[21,4],[45,6],[23,13]],'India':[[39,16],[11,8],[20,12],[6,47],[5,25]],'Brazil':[[36,2],[35,2],[29,3],[14,17],[6,17]],'Canada':[[33,4],[42,3],[38,3],[59,8],[41,15]],'Argentina':[[24,4],[22,7],[16,4],[11,17],[5,23]],'Turkey':[[23,7],[11,4],[9,5],[10,20],[4,27]],'U.K.':[[23,20],[34,3],[42,4],[45,13],[25,22]],'Indonesia':[[22,5],[10,3],[8,4],[8,21],[3,13]],'Australia':[[18,3],[32,2],[21,2],[52,3],[28,9]],'South Africa':[[12,5],[24,4],[13,4],[6,32],[4,29]],'Saudi Arabia':[[12,8],[7,8],[5,10],[9,38],[3,48]],'Russia':[[11,11],[18,18],[12,10],[4,55],[3,69]]};
var ATTR=['Food','Athletes','Music','Quality of life','Political system'];
function net(c,k){return D[c][k][0]-D[c][k][1];}
function sorted(k){return Object.keys(D).sort(function(a,b){return net(b,k)-net(a,k)||D[b][k][0]-D[a][k][0];});}
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-wp-css'))return;var s=document.createElement('style');s.id='nid-wp-css';
 s.textContent='.nid-wp{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-wp .wp-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-wp .wp-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-wp svg{width:100%;height:auto;display:block;overflow:visible}.nid-wp .wp-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}.nid-wp .wp-key{display:flex;flex-wrap:wrap;gap:.3em 1.1em;justify-content:center;margin:0 0 .6em;font:13px '+SERIF+';color:'+MUTED+'}.nid-wp .wp-key i{width:11px;height:11px;border-radius:2px;display:inline-block;margin-right:.35em;vertical-align:-1px}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-wp');var h=document.createElement('p');h.className='wp-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='wp-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='wp-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function key(box,items){var k=document.createElement('div');k.className='wp-key';k.innerHTML=items.map(function(i){return '<span><i style="background:'+i[0]+'"></i>'+i[1]+'</span>';}).join('');[].forEach.call(k.querySelectorAll('span'),function(s){hard(s,'13px');});box.appendChild(k);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}
var SRC='Source: <a href="https://www.pewresearch.org/global/2026/12/07/americans-like-other-countries-food-athletes-and-music-more-than-their-politics/">Pew Research Center</a> survey of 5,193 U.S. adults, Sept. 14–20, 2026.';

function diverge(box,k,title,dek,compact,note){
 var narrow=box.clientWidth<520;frame(box,title,compact?null:dek);
 var C=sorted(k),W=narrow?400:760,L=narrow?92:120,R=narrow?40:50,row=compact?(narrow?17:19):(narrow?22:24),top=compact?6:34,H=top+C.length*row+4;
 var mx=0;C.forEach(function(c){mx=Math.max(mx,D[c][k][0],D[c][k][1]*1.0);});
 var negMax=0;C.forEach(function(c){negMax=Math.max(negMax,D[c][k][1]);});
 var span=W-L-R,Z=L+span*(negMax/(negMax+mx+4)),S=(W-R-Z)/(mx+4);
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var bars=[];
 if(!compact){T(svg,Z+6,top-12,'Positive →',{s:12,w:'bold',f:GREEN});T(svg,Z-6,top-12,'← Negative',{a:'end',s:12,w:'bold',f:DGRAY});}
 C.forEach(function(c,i){var y=top+i*row,h=row-5,p=D[c][k][0],n=D[c][k][1],nt=p-n;
  T(svg,L-8,y+h/2+4.5,c,{a:'end',s:narrow?11.5:13,f:INK,w:'normal'});
  var g=el('rect',{x:Z,y:y,width:0,height:h,fill:nt>=0?GREEN:LGREEN});var b=el('rect',{x:Z,y:y,width:0,height:h,fill:nt<0?'#5f6b65':GRAY});svg.appendChild(g);svg.appendChild(b);
  var t=T(svg,W-4,y+h/2+4.5,(nt>0?'+':nt<0?'−':'')+Math.abs(nt),{a:'end',s:narrow?11.5:13,w:'bold',f:nt>=0?GREEN:'#5f6b65'});t.setAttribute('opacity',0);
  bars.push([g,b,t,p*S,n*S]);});
 svg.appendChild(el('line',{x1:Z,x2:Z,y1:top-4,y2:H-2,stroke:BLACK,'stroke-width':2}));
 if(!compact)T(svg,W-4,top-12,'Net',{a:'end',s:12,w:'bold',f:BLACK});
 function go(){bars.forEach(function(o,i){setTimeout(function(){o[0].style.transition=o[1].style.transition='all .6s ease';o[0].setAttribute('width',o[3]);o[1].setAttribute('x',Z-o[4]);o[1].setAttribute('width',o[4]);o[2].style.transition='opacity .4s ease .4s';o[2].setAttribute('opacity',1);},i*35);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,(note||'')+'Net is the positive share minus the negative share; the rest were neutral or said they didn’t know. '+SRC);
}

var PARTY=[['Canada’s system is positive',64,20],['U.K.’s system is positive',35,16],['Mexico’s system is negative',27,55],['China’s system is negative',48,75],['Russia’s system is negative',73,68]];
function party(box){
 var narrow=box.clientWidth<520;frame(box,'Democrats Are Three Times As Likely As Republicans To Like Canada’s Politics','Share of Democrats and Republicans who rate each country’s political system this way');
 var BL='#3b6aa8',RD='#b8483a';var W=narrow?400:760,L=narrow?8:250,R=24,row=narrow?54:42,top=40,H=top+PARTY.length*row+4;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};var an=[];
 [0,25,50,75,100].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top-6,y2:H-4,stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));T(svg,X(v),top-12,v+(v==100?'%':''),{a:'middle',s:11,w:'bold',f:BLACK});});
 PARTY.forEach(function(r,i){var y=top+i*row+(narrow?row-14:row/2),ly=narrow?top+i*row+16:y+5;
  T(svg,narrow?X(0)+4:L-12,ly,r[0],{a:narrow?'start':'end',s:narrow?12.5:14,f:INK});
  var a=X(r[1]),b=X(r[2]);var ln=el('line',{x1:a,x2:b,y1:y,y2:y,stroke:GRAY,'stroke-width':4});svg.appendChild(ln);
  var cd=el('circle',{cx:a,cy:y,r:0,fill:BL}),cr=el('circle',{cx:b,cy:y,r:0,fill:RD});svg.appendChild(cd);svg.appendChild(cr);
  var dl=r[1]<r[2];T(svg,a+(dl?-12:12),y+4.5,r[1]+'%',{a:dl?'end':'start',s:12.5,w:'bold',f:BL});T(svg,b+(dl?12:-12),y+4.5,r[2]+'%',{a:dl?'start':'end',s:12.5,w:'bold',f:RD});
  if(i==0){T(svg,a,y-12,'Democrats',{a:'middle',s:11.5,w:'bold',f:BL});T(svg,b,y-12,'Republicans',{a:'middle',s:11.5,w:'bold',f:RD});}
  an.push(cd,cr);});
 seen(svg,function(){an.forEach(function(c,i){setTimeout(function(){c.style.transition='r .4s ease';c.setAttribute('r',7.5);},i*60);});});
 src(box,'Democrats and Republicans include independents who lean to each party. Pew reported these party splits in its text; it did not publish them for every country. '+SRC);
}
function gap(box){
 var narrow=box.clientWidth<520;frame(box,'China And Mexico Show The Widest Gaps Between Food And Politics','Net rating from U.S. adults for each country’s food and its political system');
 var C=Object.keys(D).sort(function(a,b){return (net(b,0)-net(b,4))-(net(a,0)-net(a,4));});
 var W=narrow?400:760,L=narrow?88:120,R=narrow?14:30,row=narrow?24:26,top=narrow?52:44,H=top+C.length*row+4;
 var X=function(v){return L+(v+70)/160*(W-L-R);};
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var an=[];
 [-60,-30,0,30,60,90].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top-6,y2:H-4,stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));T(svg,X(v),top-12,(v>0?'+':v<0?'−':'')+Math.abs(v),{a:'middle',s:11,w:'bold',f:BLACK});});
 svg.appendChild(el('circle',{cx:L+4,cy:14,r:6,fill:GREEN}));T(svg,L+14,18,'Food',{s:12.5,w:'bold',f:GREEN});svg.appendChild(el('circle',{cx:L+74,cy:14,r:6,fill:'#5f6b65'}));T(svg,L+84,18,'Political system',{s:12.5,w:'bold',f:'#5f6b65'});
 C.forEach(function(c,i){var y=top+i*row+row/2,f=net(c,0),p=net(c,4);
  T(svg,L-10,y+4.5,c,{a:'end',s:narrow?11.5:13,f:INK,w:(c=='Mexico'||c=='China')?'bold':'normal'});
  var ln=el('line',{x1:X(p),x2:X(p),y1:y,y2:y,stroke:GRAY,'stroke-width':3});svg.appendChild(ln);
  var cp=el('circle',{cx:X(p),cy:y,r:6,fill:'#5f6b65'}),cf=el('circle',{cx:X(p),cy:y,r:6,fill:GREEN});svg.appendChild(cp);svg.appendChild(cf);
  if(!narrow||c=='Mexico'||c=='China'){var t=T(svg,X(Math.max(f,p))+10,y+4.5,(f>0?'+':'')+f,{s:11.5,w:'bold',f:GREEN});t.setAttribute('opacity',0);an.push([ln,cf,X(f),t]);}else an.push([ln,cf,X(f),null]);});
 seen(svg,function(){an.forEach(function(o,i){setTimeout(function(){o[0].style.transition=o[1].style.transition='all .6s ease';o[0].setAttribute('x2',o[2]);o[1].setAttribute('cx',o[2]);if(o[3]){o[3].style.transition='opacity .4s ease .5s';o[3].setAttribute('opacity',1);}},i*40);});});
 src(box,'Countries are sorted by the gap between the two scores. Net scores not printed in Pew’s text were computed from its chart data. '+SRC);
}
function boot(){var m={'nid-wp-system':function(b){diverge(b,4,'Canada And Japan Lead, Russia And China Trail On Political Systems','Share of U.S. adults with a positive or negative view of each country’s political system',false,'Net scores not printed in Pew’s text were computed from its chart data. ');},'nid-wp-home':function(b){diverge(b,4,'How Americans Rate Each Country’s Political System','',true);},'nid-wp-party':party,'nid-wp-gap':gap};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
