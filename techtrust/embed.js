/* The News in Data: Pew confidence in tech leaders (Dec. 7, 2026).
   Mounts: #nid-tt-groups, #nid-tt-deal, #nid-tt-home */
(function(){
if(window.__nidTt)return;window.__nidTt=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9',LGRAY='#e1e7e4';
var SERIF='"Times New Roman",Times,serif';
/* a great deal, a fair amount, net */
var G=[['The military',30,45,75],['Police officers',19,52,71],['Religious leaders',11,45,56],['Journalists',8,43,52],['Business leaders',3,35,38],['Leaders of tech companies',4,29,33],['Elected officials',3,29,32]];
var TECH='Leaders of tech companies';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-tt-css'))return;var s=document.createElement('style');s.id='nid-tt-css';
 s.textContent='.nid-tt{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-tt .tt-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-tt .tt-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-tt svg{width:100%;height:auto;display:block;overflow:visible}.nid-tt .tt-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}.nid-tt .tt-key{display:flex;flex-wrap:wrap;gap:.3em 1.1em;justify-content:center;margin:0 0 .6em;font:13px '+SERIF+';color:'+MUTED+'}.nid-tt .tt-key i{width:11px;height:11px;border-radius:2px;display:inline-block;margin-right:.35em;vertical-align:-1px}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-tt');var h=document.createElement('p');h.className='tt-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='tt-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='tt-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function key(box,items){var k=document.createElement('div');k.className='tt-key';k.innerHTML=items.map(function(i){return '<span><i style="background:'+i[0]+'"></i>'+i[1]+'</span>';}).join('');[].forEach.call(k.querySelectorAll('span'),function(s){hard(s,'13px');});box.appendChild(k);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}
var SRC='Source: <a href="https://www.pewresearch.org/science/2026/12/04/key-finding-few-americans-have-confidence-in-tech-company-leaders-to-act-in-the-publics-best-interests/">Pew Research Center</a> survey of U.S. adults, Nov. 16–23, 2026.';

function groups(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Tech Leaders Rank Near The Bottom For Public Confidence',compact?null:'Share of U.S. adults with a great deal or a fair amount of confidence in each group to act in the public’s best interests');
 var W=narrow?400:760,L=narrow?128:200,R=46,row=narrow?40:40,top=compact?8:34,H=top+G.length*row+4;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};var segs=[];
 if(!compact){svg.appendChild(el('rect',{x:L,y:6,width:12,height:12,fill:GREEN}));T(svg,L+16,16,'A great deal',{s:12,w:'bold',f:INK});svg.appendChild(el('rect',{x:L+110,y:6,width:12,height:12,fill:LGREEN}));T(svg,L+126,16,'A fair amount',{s:12,w:'bold',f:INK});}
 G.forEach(function(r,i){var y=top+i*row,hi=r[0]==TECH,bh=row-12,lab=narrow&&hi?'Tech leaders':r[0];
  if(hi)svg.appendChild(el('rect',{x:0,y:y,width:W,height:row-4,fill:'#f3f8f5'}));
  T(svg,L-10,y+bh/2+9,lab,{a:'end',s:narrow?13:14.5,w:hi?'bold':'normal',f:hi?GREEN:INK});
  var a=el('rect',{x:L,y:y+4,width:0,height:bh,fill:hi?GREEN:DGRAY});var b=el('rect',{x:X(r[1])+1,y:y+4,width:0,height:bh,fill:hi?LGREEN:GRAY});svg.appendChild(a);svg.appendChild(b);
  var t=T(svg,X(r[3])+6,y+bh/2+9,r[3]+'%',{s:narrow?13:15,w:'bold',f:hi?GREEN:DGRAY});t.setAttribute('opacity',0);
  segs.push([a,b,t,X(r[1])-L,X(r[3])-X(r[1])-1]);});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:H-4,stroke:BLACK,'stroke-width':2}));
 function go(){segs.forEach(function(s,i){setTimeout(function(){s[0].style.transition=s[1].style.transition='width .6s ease';s[0].setAttribute('width',s[3]);setTimeout(function(){s[1].setAttribute('width',Math.max(0,s[4]));},250);s[2].style.transition='opacity .4s ease .7s';s[2].setAttribute('opacity',1);},i*80);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,'Answers of “not too much,” “none at all” and no answer are not shown. '+SRC);
}

function deal(box){
 var narrow=box.clientWidth<520;
 frame(box,'Only 4% Have A Great Deal Of Confidence In Tech Leaders','Share of U.S. adults with a great deal of confidence in each group to act in the public’s best interests');
 var W=narrow?400:760,L=narrow?128:200,R=40,row=narrow?36:36,top=30,H=top+G.length*row+4;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/40*(W-L-R);};var dots=[];
 [0,10,20,30,40].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top-6,y2:H-4,stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));T(svg,X(v),top-12,v+(v==40?'%':''),{a:'middle',s:11,w:'bold',f:BLACK});});
 G.forEach(function(r,i){var y=top+i*row+row/2,hi=r[0]==TECH,lab=narrow&&hi?'Tech leaders':r[0];
  T(svg,L-12,y+5,lab,{a:'end',s:narrow?13:14.5,w:hi?'bold':'normal',f:hi?GREEN:INK});
  var ln=el('line',{x1:X(0),x2:X(0),y1:y,y2:y,stroke:hi?GREEN:GRAY,'stroke-width':hi?4:3});var c=el('circle',{cx:X(0),cy:y,r:hi?8:6.5,fill:hi?GREEN:DGRAY});svg.appendChild(ln);svg.appendChild(c);
  var t=T(svg,X(r[1])+13,y+5,r[1]+'%',{s:13.5,w:'bold',f:hi?GREEN:DGRAY});t.setAttribute('opacity',0);dots.push([ln,c,t,X(r[1])]);});
 seen(svg,function(){dots.forEach(function(d,i){setTimeout(function(){d[0].style.transition=d[1].style.transition='all .6s ease';d[0].setAttribute('x2',d[3]);d[1].setAttribute('cx',d[3]);d[2].style.transition='opacity .4s ease .5s';d[2].setAttribute('opacity',1);},i*70);});});
 src(box,SRC);
}

function boot(){var m={'nid-tt-groups':function(b){groups(b,false);},'nid-tt-home':function(b){groups(b,true);},'nid-tt-deal':deal};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
