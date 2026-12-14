/* The News in Data: NBC News Decision Desk poll year-end questions (Dec. 14, 2026).
   Mounts: #nid-ye-dumb, #nid-ye-fin, #nid-ye-next, #nid-ye-home */
(function(){
if(window.__nidYe)return;window.__nidYe=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-ye-css'))return;var s=document.createElement('style');s.id='nid-ye-css';
 s.textContent='.nid-ye{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-ye .x-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-ye .x-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-ye svg{width:100%;height:auto;display:block;overflow:visible}.nid-ye .x-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-ye');var h=document.createElement('p');h.className='x-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='x-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='x-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}


var SRC='Source: <a href="https://www.nbcnews.com/politics/politics-news/poll-americans-split-top-priorities-congress-big-democratic-wins-rcna613281">NBC News Decision Desk Poll</a>, powered by SurveyMonkey: 20,080 U.S. adults, Nov. 16–Dec. 7, 2026, and 20,252 adults, Nov. 20–Dec. 8, 2025, surveyed online.';
var M=[['Say the country is on the wrong track',64,74,true],['Say their finances are worse than a year ago',35,42,true],['Say their finances are better than a year ago',24,17,false],['Say the year was good for their family',59,54,false]];
function dumb(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Americans Turned Gloomier On All Four Measures In A Year',compact?null:'Share of U.S. adults, year-end polls in 2025 and 2026');
 var W=narrow?400:760,L=narrow?14:300,R=30,top=narrow?40:44,row=narrow?78:62,H=top+M.length*row+(narrow?4:10);
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};
 svg.appendChild(el('circle',{cx:(narrow?20:L)+6,cy:14,r:7,fill:GRAY}));T(svg,(narrow?20:L)+18,19,'2025',{s:14,w:'bold',f:MUTED});
 svg.appendChild(el('circle',{cx:(narrow?20:L)+86,cy:14,r:7,fill:GREEN}));T(svg,(narrow?20:L)+98,19,'2026',{s:14,w:'bold',f:GREEN});
 [0,25,50,75,100].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top-6,y2:H-4,stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));});
 var anim=[];
 M.forEach(function(m,i){var y=top+i*row+(narrow?36:row/2);
  if(narrow)T(svg,L,y-20,m[0],{s:14.5,w:'bold',f:INK});else T(svg,L-14,y+5,m[0],{a:'end',s:15,w:'bold',f:INK});
  svg.appendChild(el('line',{x1:X(0),x2:X(100),y1:y,y2:y,stroke:FAINT,'stroke-width':1}));
  var ln=el('line',{x1:X(m[1]),x2:X(m[1]),y1:y,y2:y,stroke:GREEN,'stroke-width':4,opacity:.5});svg.appendChild(ln);
  svg.appendChild(el('circle',{cx:X(m[1]),cy:y,r:9,fill:GRAY}));
  var c=el('circle',{cx:X(m[1]),cy:y,r:9,fill:GREEN});svg.appendChild(c);
  var up=m[2]>m[1];
  T(svg,X(m[1])+(up?-14:14),y+5,m[1]+'%',{a:up?'end':'start',s:14,w:'bold',f:MUTED});
  var t=T(svg,X(m[2])+(up?14:-14),y+5,m[2]+'%',{a:up?'start':'end',s:16,w:'bold',f:GREEN});t.setAttribute('opacity',0);
  anim.push([ln,c,t,X(m[2])]);});
 function go(){anim.forEach(function(a,i){setTimeout(function(){a[0].style.transition='all .7s ease';a[0].setAttribute('x2',a[3]);a[1].style.transition='cx .7s ease';a[1].setAttribute('cx',a[3]);a[2].style.transition='opacity .3s ease .6s';a[2].setAttribute('opacity',1);},i*150);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,SRC);
}
function fin(box){
 var narrow=box.clientWidth<520;
 frame(box,'42% Say Their Finances Got Worse, Up From 35% A Year Earlier','How U.S. adults rate their personal finances compared with a year earlier');
 var C=[['Worse',INK],['About the same',GRAY],['Better',GREEN]],D=[['2025',35,41,24],['2026',42,41,17]];
 var W=narrow?400:760,L=narrow?50:70,R=10,top=36,row=70,H=top+D.length*row+6;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};
 C.forEach(function(c,i){var x=L+(narrow?[0,76,212]:[0,150,320])[i];svg.appendChild(el('rect',{x:x,y:4,width:14,height:14,fill:c[1]}));T(svg,x+20,16,c[0],{s:14,w:'bold',f:INK});});
 var segs=[];
 D.forEach(function(d,i){var y=top+i*row;T(svg,L-10,y+row/2+3,d[0],{a:'end',s:16,w:'bold',f:BLACK});var acc=0;
  for(var k=1;k<=3;k++){var v=d[k],x0=X(acc),x1=X(acc+v);var r=el('rect',{x:x0,y:y+8,width:Math.max(0,x1-x0-2),height:row-20,fill:C[k-1][1],opacity:0});svg.appendChild(r);segs.push(r);
   var t=T(svg,(x0+x1)/2,y+row/2+4,v+'%',{a:'middle',s:19,w:'bold',f:k==2?INK:'#fff'});t.setAttribute('opacity',0);segs.push(t);acc+=v;}});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:H-4,stroke:BLACK,'stroke-width':2}));
 seen(svg,function(){segs.forEach(function(s,i){s.style.transition='opacity .4s ease '+(i*0.06)+'s';s.setAttribute('opacity',1);});});
 src(box,SRC);
}
function next(box){
 var narrow=box.clientWidth<520;
 frame(box,'71% Expect 2027 To Be Better, Even As Fewer Call 2026 A Good Year','Share of U.S. adults. Each square is 1%.');
 var P=[['Said 2025 was a good year for their family',59,GRAY],['Say 2026 was a good year for their family',54,LGREEN],['Expect 2027 to be better than 2026',71,GREEN]];
 var cell=narrow?11:15,gap=narrow?2:3,gw=10*(cell+gap),cols=narrow?1:3,W=narrow?400:760,colW=W/cols;
 var gh=10*(cell+gap),H=narrow?P.length*(gh+96):gh+90;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var sq=[];
 P.forEach(function(p,i){var ox=narrow?(W-gw)/2:i*colW+(colW-gw)/2,oy=narrow?i*(gh+96)+44:62;
  T(svg,narrow?W/2:i*colW+colW/2,oy-30,p[1]+'%',{a:'middle',s:26,w:'bold',f:p[2]==GRAY?MUTED:GREEN});
  T(svg,narrow?W/2:i*colW+colW/2,oy+gh+20,p[0],{a:'middle',s:narrow?13:12.5,w:'bold',f:INK});
  for(var k=0;k<100;k++){var r=Math.floor(k/10),c=k%10;var on=k<p[1];var s=el('rect',{x:ox+c*(cell+gap),y:oy+(9-r)*(cell+gap),width:cell,height:cell,fill:on?p[2]:FAINT,opacity:on?0:1});svg.appendChild(s);if(on)sq.push(s);}});
 seen(svg,function(){sq.forEach(function(s,i){s.style.transition='opacity .2s ease '+(i*0.006)+'s';s.setAttribute('opacity',1);});});
 src(box,SRC);
}
function boot(){var m={'nid-ye-dumb':function(b){dumb(b,false);},'nid-ye-home':function(b){dumb(b,true);},'nid-ye-fin':fin,'nid-ye-next':next};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
