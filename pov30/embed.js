/* The News in Data: World Bank PIP via OWID: poverty at $3, $10, $30 a day (Dec. 19, 2026). Mounts: #nid-pov-lines, #nid-pov-people, #nid-pov-reg, #nid-pov-home */
(function(){
if(window.__nidPov)return;window.__nidPov=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-pov-css'))return;var s=document.createElement('style');s.id='nid-pov-css';
 s.textContent='.nid-pov{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-pov .x-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-pov .x-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-pov svg{width:100%;height:auto;display:block;overflow:visible}.nid-pov .x-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-pov');var h=document.createElement('p');h.className='x-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='x-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='x-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}


var Y0=1990,P3=[43.4,43.1,42.5,42.1,40.7,39.4,38.1,37.7,37.9,37.3,36.2,35.3,33.7,32.2,30.3,28.3,27.0,25.3,24.1,23.1,21.0,19.1,17.8,15.5,14.5,13.4,12.6,11.8,11.1,10.8,11.4,11.3,10.9,10.5,10.1,9.9,9.8],P10=[73.2,73.6,74.1,74.7,74.8,74.3,74.5,74.1,74.1,74.6,74.0,73.6,73.1,72.6,71.6,70.6,69.5,68.3,67.3,66.7,65.3,64.2,63.1,61.7,60.7,59.6,58.7,57.8,56.8,56.1,57.0,55.1,54.8,53.6,52.9,52.1,51.5],P30=[87.4,87.5,87.6,87.8,87.6,87.5,87.4,87.3,87.2,87.2,87.0,86.9,86.7,86.5,86.1,85.9,85.6,85.2,85.1,85.1,84.9,84.9,84.7,84.5,84.3,84.0,83.7,83.4,83.2,82.8,83.0,81.9,81.9,81.1,80.7,80.4,80.1];
var NY=[1990,1994,1998,2002,2006,2010,2014,2018,2022,2026],N3=[2.30,2.30,2.27,2.13,1.80,1.47,1.07,0.86,0.87,0.81],N30=[4.63,4.95,5.23,5.49,5.70,5.94,6.20,6.40,6.54,6.63];
var REG=[['South Asia',100.0,99.6],['Sub-Saharan Africa',99.1,99.2],['Middle East, North Africa, Afghanistan & Pakistan',97.3,91.2],['East Asia and Pacific',93.9,79.6],['Latin America and Caribbean',91.9,78.9],['Europe and Central Asia',65.6,36.8],['North America',22.5,12.0]];
var SRC='Source: World Bank Poverty and Inequality Platform (2026), via <a href="https://ourworldindata.org/data-insights/what-does-global-poverty-look-like-if-we-rely-on-the-poverty-line-used-in-rich-countries">Our World in Data</a> (CC BY). Income or consumption per person per day, in 2021 international dollars adjusted for price differences between countries. 2026 values are projections.';
function lines(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Extreme Poverty Fell Fast; Living Under $30 A Day Barely Moved',compact?null:'Share of the world’s population living on less than each amount per day, 1990–2026');
 var W=narrow?400:760,L=narrow?42:46,R=narrow?84:130,top=12,H=narrow?300:370,bot=H-30;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var X=function(i){return L+i/36*(W-L-R);},Y=function(v){return bot-v/100*(bot-top);};
 [0,25,50,75,100].forEach(function(v){svg.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));T(svg,L-8,Y(v)+4,v+(v==100?'%':''),{a:'end',s:12,w:'bold',f:BLACK});});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:bot,stroke:BLACK,'stroke-width':2}));
 [1990,2000,2010,2020,2026].forEach(function(y){var i=y-Y0;svg.appendChild(el('line',{x1:X(i),x2:X(i),y1:bot,y2:bot+5,stroke:BLACK,'stroke-width':2}));T(svg,X(i),bot+20,y,{a:'middle',s:12,w:'bold',f:BLACK});});
 var ps=[];[[P30,GREEN,'$30',4],[P10,'#5aa888','$10',3],[P3,DGRAY,'$3',3]].forEach(function(s){var d=s[0].map(function(v,i){return (i?'L':'M')+X(i).toFixed(1)+' '+Y(v).toFixed(1);}).join('');var p=el('path',{d:d,fill:'none',stroke:s[1],'stroke-width':s[3],'stroke-linejoin':'round'});svg.appendChild(p);ps.push(p);
  var e=s[0][36];svg.appendChild(el('circle',{cx:X(36),cy:Y(e),r:5,fill:s[1]}));T(svg,X(36)+9,Y(e)+5,Math.round(e)+'%',{s:15,w:'bold',f:s[1]});T(svg,X(36)+9,Y(e)+20,narrow?'< '+s[2]+'/day':'under '+s[2]+' a day',{s:12,f:s[1]});
  T(svg,X(0)+4,Y(s[0][0])-8,Math.round(s[0][0])+'%',{s:13.5,w:'bold',f:s[1]});});
 function go(){ps.forEach(function(p){var l=p.getTotalLength();p.style.strokeDasharray=l;p.style.strokeDashoffset=l;p.getBoundingClientRect();p.style.transition='stroke-dashoffset 1.6s ease';p.style.strokeDashoffset=0;});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,'$3 a day is the World Bank’s extreme poverty line. $30 a day is the higher line Max Roser of Our World in Data proposed, based on the poverty lines rich countries set for themselves. '+SRC);
}
function people(box){
 var narrow=box.clientWidth<520;
 frame(box,'6.6 Billion People Live On Less Than $30 A Day, Up From 4.6 Billion','Number of people living below each line, billions');
 var W=narrow?400:760,L=narrow?34:40,R=narrow?78:100,top=14,H=narrow?280:330,bot=H-30;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var bw=(W-L-R)/36*(narrow?1.5:1.6);var X=function(y){return L+bw+6+(y-1990)/36*(W-L-R-2*bw-12);},Yv=function(v){return bot-v/8*(bot-top);};
 [0,2,4,6,8].forEach(function(v){svg.appendChild(el('line',{x1:L,x2:W-R,y1:Yv(v),y2:Yv(v),stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));T(svg,L-8,Yv(v)+4,v+(v==8?'B':''),{a:'end',s:12,w:'bold',f:BLACK});});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:bot,stroke:BLACK,'stroke-width':2}));
 var bs=[];NY.forEach(function(y,i){if(!narrow||i%3==0)T(svg,X(y),bot+20,y,{a:'middle',s:12,w:'bold',f:BLACK});
  [[N30[i],GREEN,-1],[N3[i],DGRAY,1]].forEach(function(s){var r=el('rect',{x:X(y)+(s[2]<0?-bw-1:1),y:bot,width:bw,height:0,fill:s[1]});svg.appendChild(r);bs.push([r,Yv(s[0])]);});});
 T(svg,X(2026)+bw+8,Yv(6.63)+5,'6.6B',{s:15,w:'bold',f:GREEN});T(svg,X(2026)+bw+8,Yv(6.63)+20,'under $30',{s:12,f:GREEN});T(svg,X(2026)+bw+8,Yv(0.81)+2,'0.8B',{s:15,w:'bold',f:DGRAY});T(svg,X(2026)+bw+8,Yv(0.81)+17,'under $3',{s:12,f:DGRAY});
 seen(svg,function(){bs.forEach(function(b,i){setTimeout(function(){b[0].style.transition='all .5s';b[0].setAttribute('y',b[1]);b[0].setAttribute('height',bot-b[1]);},i*40);});});
 src(box,'People under $3 a day are also counted under $30. World population grew by about 3 billion over the period. '+SRC);
}
function reg(box){
 var narrow=box.clientWidth<520;
 frame(box,'In South Asia And Sub-Saharan Africa, Nearly Everyone Is Below $30','Share living on less than $30 a day, 1990 and 2026');
 var W=narrow?400:760,L=narrow?168:300,R=narrow?36:50,row=narrow?50:40,top=32,H=top+REG.length*row+26;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};
 svg.appendChild(el('circle',{cx:L+6,cy:12,r:6,fill:GRAY,stroke:DGRAY}));T(svg,L+16,17,'1990',{s:13.5,w:'bold',f:MUTED});svg.appendChild(el('circle',{cx:L+76,cy:12,r:6,fill:GREEN}));T(svg,L+86,17,'2026',{s:13.5,w:'bold',f:GREEN});
 [0,25,50,75,100].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top-4,y2:H-22,stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));T(svg,X(v),H-6,v+'%',{a:'middle',s:12,w:'bold',f:BLACK});});
 var an=[];REG.forEach(function(d,i){var y=top+i*row+row/2;var nm=d[0];if(narrow&&nm.length>20){var ws=nm.split(' '),ls=[''];ws.forEach(function(w){if((ls[ls.length-1]+' '+w).trim().length>20)ls.push(w);else ls[ls.length-1]=(ls[ls.length-1]+' '+w).trim();});ls.forEach(function(l,j){T(svg,L-10,y+4+(j-(ls.length-1)/2)*13,l,{a:'end',s:11.5});});}else T(svg,L-10,y+5,nm,{a:'end',s:narrow?12:14});
  var ln=el('line',{x1:X(d[1]),x2:X(d[1]),y1:y,y2:y,stroke:GRAY,'stroke-width':3});svg.appendChild(ln);svg.appendChild(el('circle',{cx:X(d[1]),cy:y,r:6,fill:GRAY,stroke:DGRAY}));var g=el('circle',{cx:X(d[1]),cy:y,r:6.5,fill:GREEN});svg.appendChild(g);
  var t=T(svg,X(d[2])+(d[2]<d[1]?-10:10),y-9,Math.round(d[2])+'%',{a:d[2]<d[1]?'end':'start',s:13,w:'bold',f:GREEN});t.setAttribute('opacity',0);an.push([ln,g,X(d[2]),t]);});
 seen(svg,function(){an.forEach(function(a,i){setTimeout(function(){a[0].style.transition='all .6s';a[0].setAttribute('x2',a[2]);a[1].style.transition='all .6s';a[1].setAttribute('cx',a[2]);a[3].style.transition='opacity .3s .5s';a[3].setAttribute('opacity',1);},i*70);});});
 src(box,'World Bank regions. '+SRC);
}
function boot(){var m={'nid-pov-lines':function(b){lines(b,false);},'nid-pov-home':function(b){lines(b,true);},'nid-pov-people':people,'nid-pov-reg':reg};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
