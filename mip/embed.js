/* The News in Data: inflation as the most important problem, Gallup Nov. 2026 (Nov. 30, 2026). Mounts: #nid-ml-long, #nid-ml-hard, #nid-ml-month, #nid-ml-home */
(function(){
if(window.__nidMl)return;window.__nidMl=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',RULE='#dce5e0',FAINT='#eef3f0',GRAY='#b9c6bf',LIGHT='#9fcbb6',DARK='#0b4f37';
var SERIF='"Times New Roman",Times,serif',SANS='-apple-system,"Helvetica Neue",Arial,sans-serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function css(){if(document.getElementById('nid-ml-css'))return;var s=document.createElement('style');s.id='nid-ml-css';
 s.textContent='.nid-ml{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-ml .ml-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-ml .ml-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .8em;line-height:1.35}.nid-ml svg{width:100%;height:auto;display:block;overflow:visible}.nid-ml .ml-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}.nid-ml .ml-key{display:flex;flex-wrap:wrap;gap:.3em 1.1em;justify-content:center;margin:0 0 .6em;font:13px '+SERIF+';color:'+MUTED+'}.nid-ml .ml-key i{width:11px;height:11px;border-radius:2px;display:inline-block;margin-right:.35em;vertical-align:-1px}.nid-ml .ml-tip{position:absolute;pointer-events:none;background:#fff;border:1px solid '+RULE+';border-radius:8px;padding:6px 10px;font:14px '+SERIF+';box-shadow:0 2px 8px rgba(0,0,0,.08);display:none;white-space:nowrap;z-index:5}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-ml');var h=document.createElement('p');h.className='ml-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='ml-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='ml-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function key(box,items){var k=document.createElement('div');k.className='ml-key';k.innerHTML=items.map(function(i){return '<span><i style="background:'+i[0]+'"></i>'+i[1]+'</span>';}).join('');box.appendChild(k);}
function tip(box){var t=document.createElement('div');t.className='ml-tip';box.appendChild(t);return t;}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.25});io.observe(node);}else fn();}

/* Gallup, share naming inflation or the high cost of living as the most important problem facing the country.
   Highest reading each calendar year (Gallup marks readings under 0.5% with an asterisk, shown here as 0). The series starts in October 1981. */
var YR=[[1981,52,'Oct.'],[1982,49,'Jan.'],[1983,18,'Apr.'],[1984,18,'Aug.'],[1985,11,'Jan.'],[1986,8,'Jan.'],[1987,4,'Jan.'],[1988,0],[1989,3],[1990,2],[1991,3],[1992,2],[1993,1],[1994,2],[1995,2],[1996,4],[1997,2],[1998,1],[1999,1],[2000,2],[2001,7],[2002,1],[2003,1],[2004,2],[2005,3],[2006,3],[2007,4],[2008,6],[2009,3],[2010,1],[2011,3],[2012,3],[2013,1],[2014,1],[2015,1],[2016,1],[2017,1],[2018,1],[2019,1],[2020,0],[2021,7,'Nov.'],[2022,20,'Oct.'],[2023,15,'Jan.'],[2024,15,'Sept.'],[2025,12,'Jan.'],[2026,20,'Nov.']];
/* Monthly readings, January 2021 to November 2026 (null = no reading that month) */
var MO={2021:[0,null,1,1,2,2,1,2,1,5,7,6],2022:[8,10,17,17,18,18,17,18,17,20,16,null],2023:[15,13,12,9,10,10,8,8,9,14,10,12],2024:[12,10,11,13,12,13,13,14,15,14,11,11],2025:[12,8,9,11,8,8,7,9,6,8,9,11],2026:[11,8,10,11,15,14,11,16,13,17,20]};
var MN=['Jan.','Feb.','March','April','May','June','July','Aug.','Sept.','Oct.','Nov.','Dec.'];
/* Gallup Panel: hardship from recent price increases (severe, moderate) */
var HD=[['Nov. 2021',10,35],['Jan. 2022',9,40],['Nov. 2022',13,42],['April 2023',15,46],['Jan. 2024',17,46],['May 2025',18,43],['Nov. 2025',15,38],['April 2026',15,40],['Nov. 2026',18,41]];

function long(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Inflation Worry Has Tied Its Highest Level Since 1982',compact?null:'Highest share each year naming inflation or the high cost of living as the most important problem facing the country');
 var W=narrow?400:760,L=narrow?30:38,R=narrow?12:20,top=compact?26:30,H=narrow?300:340,bot=H-30,n=YR.length,step=(W-L-R)/n;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var g=el('g');svg.appendChild(g);
 var Y=function(v){return top+(55-v)/55*(bot-top);};
 [0,10,20,30,40,50].forEach(function(v){g.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:v?FAINT:INK,'stroke-width':v?1:2}));T(g,L-6,Y(v)+4,v+'%',{a:'end',s:11.5,f:v?MUTED:INK,w:v?'normal':'bold'});});
 g.appendChild(el('line',{x1:L,x2:W-R,y1:Y(20),y2:Y(20),stroke:GREEN,'stroke-width':1.3,'stroke-dasharray':'5 4'}));
 var cx=function(i){return L+step*(i+.5);};
 [1981,1990,2000,2010,2020,2026].forEach(function(y){var i=y-1981;T(g,cx(i),bot+18,narrow&&y!=1981&&y!=2026?("'"+String(y).slice(2)):String(y),{a:'middle',s:12,f:INK,w:'bold'});g.appendChild(el('line',{x1:cx(i),x2:cx(i),y1:bot,y2:bot+5,stroke:INK,'stroke-width':1.5}));});
 var dots=[];
 YR.forEach(function(d,i){var hi=d[1]>=20,x=cx(i);var ln=el('line',{x1:x,x2:x,y1:Y(0),y2:Y(0),stroke:hi?GREEN:GRAY,'stroke-width':narrow?2:3,'stroke-linecap':'round'});g.appendChild(ln);
  var c=el('circle',{cx:x,cy:Y(0),r:hi?(narrow?4.5:5.5):(narrow?2.4:3),fill:hi?GREEN:'#8fa39a'});g.appendChild(c);dots.push([ln,c,d]);});
 function lab(i,txt,dy,anchor){var d=YR[i];T(g,cx(i)+(anchor=='end'?-8:anchor=='start'?8:0),Y(d[1])+dy,txt,{a:anchor||'middle',s:narrow?11.5:13,w:'bold',f:GREEN});}
 function go(){dots.forEach(function(o,i){var d=o[2];setTimeout(function(){o[0].setAttribute('y2',Y(d[1]));o[1].setAttribute('cy',Y(d[1]));},i*18);});
  setTimeout(function(){lab(0,'52% in Oct. 1981',4,'start');lab(1,'49% in Jan. 1982',4+14,'start');
   T(g,cx(narrow?16:20),Y(20)-7,narrow?'20%, reached again in 2022 and 2026':'20%: the level reached in Oct. 2022 and Nov. 2026',{a:'middle',s:narrow?11:12.5,f:GREEN});
   lab(41,'Oct. 2022',-10,'end');lab(45,'Nov. 2026',narrow?-28:-30,'end');},n*18+200);}
 dots.forEach(function(o){o[0].style.transition=o[1].style.transition='all .6s ease';});
 if(compact)go();else seen(svg,go);
 if(!compact){var tp=tip(box);svg.addEventListener('mousemove',function(e){var r=svg.getBoundingClientRect(),x=(e.clientX-r.left)*W/r.width,i=Math.max(0,Math.min(n-1,Math.floor((x-L)/step)));var d=YR[i];tp.style.display='block';tp.innerHTML='<b>'+d[0]+'</b>: '+(d[1]?d[1]+'%':'under 1%')+(d[2]?' ('+d[2]+')':'');var bx=box.getBoundingClientRect();tp.style.left=Math.min(e.clientX-bx.left+12,bx.width-170)+'px';tp.style.top=(e.clientY-bx.top-40)+'px';});svg.addEventListener('mouseleave',function(){tp.style.display='none';});
  src(box,'Source: <a href="https://news.gallup.com/poll/717371/satisfaction-drops-republicans-mood-sours.aspx">Gallup</a>, open-ended question asked monthly in telephone polls; readings under 1% plotted as zero.');}
}

function hardship(box){
 var narrow=box.clientWidth<520;
 frame(box,'Price Hardship Rose To 59%, From 53% A Year Ago','Each square is 1% of U.S. adults, by how much recent price increases have affected their ability to keep their standard of living');
 key(box,[[DARK,'Severe hardship'],[LIGHT,'Moderate hardship'],[FAINT,'No hardship']]);
 var W=narrow?400:760,H=narrow?262:290,svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var sets=[['November 2025',15,38],['November 2026',18,41]];
 var cell=narrow?14.5:17,gap=narrow?2.6:3.4,gw=10*cell+9*gap;
 sets.forEach(function(s,k){var ox=k?W/2+(W/2-gw)/2:(W/2-gw)/2,oy=36;
  T(svg,ox+gw/2,oy-12,s[0],{a:'middle',s:15,w:'bold'});
  var g=el('g');svg.appendChild(g);var rects=[];
  for(var i=0;i<100;i++){var r=Math.floor(i/10),c=i%10;var rc=el('rect',{x:ox+c*(cell+gap),y:oy+(9-r)*(cell+gap),width:cell,height:cell,rx:2.5,fill:FAINT});g.appendChild(rc);rects.push(rc);}
  var tot=s[1]+s[2];if(narrow){T(svg,ox+gw/2,oy+10*(cell+gap)+16,tot+'% total',{a:'middle',s:14,w:'bold',f:k?GREEN:INK});T(svg,ox+gw/2,oy+10*(cell+gap)+33,s[1]+'% severe, '+s[2]+'% moderate',{a:'middle',s:12,f:MUTED});}else T(svg,ox+gw/2,oy+10*(cell+gap)+18,tot+'% total: '+s[1]+'% severe, '+s[2]+'% moderate',{a:'middle',s:14,w:'bold',f:k?GREEN:INK});
  seen(svg,function(){rects.forEach(function(rc,i){setTimeout(function(){rc.setAttribute('fill',i<s[1]?DARK:i<tot?LIGHT:FAINT);},i*12+k*500);});});});
 /* trend strip */
 var p=document.createElement('p');p.className='ml-d';p.style.marginTop='1em';p.textContent='Every reading since November 2021';hard(p,'.95em');box.appendChild(p);
 var W2=narrow?400:760,H2=narrow?150:130,s2=el('svg',{viewBox:'0 0 '+W2+' '+H2});box.appendChild(s2);
 var L=narrow?8:20,R=narrow?8:20,st=(W2-L-R)/HD.length,top=20,bot=H2-36,Y=function(v){return top+(70-v)/70*(bot-top);};
 s2.appendChild(el('line',{x1:L,x2:W2-R,y1:bot,y2:bot,stroke:INK,'stroke-width':2}));
 HD.forEach(function(d,i){var x=L+st*i+st*.2,w=st*.6,t=d[1]+d[2],last=i==HD.length-1;
  s2.appendChild(el('rect',{x:x,y:Y(t),width:w,height:Y(d[1])-Y(t)+0,fill:last?LIGHT:'#d3ddd8'}));
  s2.appendChild(el('rect',{x:x,y:Y(d[1]),width:w,height:bot-Y(d[1]),fill:last?DARK:'#8fa39a'}));
  T(s2,x+w/2,Y(t)-5,t+'%',{a:'middle',s:narrow?11:12.5,w:'bold',f:last?GREEN:INK});
  var lb=d[0].split(' ');T(s2,x+w/2,bot+15,lb[0],{a:'middle',s:narrow?10:11.5,f:MUTED});T(s2,x+w/2,bot+28,lb[1],{a:'middle',s:narrow?10:11.5,f:MUTED});});
 src(box,'Source: <a href="https://news.gallup.com/poll/717371/satisfaction-drops-republicans-mood-sours.aspx">Gallup</a> Panel web surveys; Nov. 4-18, 2026, 2,020 adults, margin of error ±4 points. Bars in the strip start at zero.');
}

function month(box){
 var narrow=box.clientWidth<520;
 frame(box,'The Share Naming Inflation Rose From 8% In February To 20% In November','Monthly share naming inflation or the high cost of living as the most important problem facing the country, 2021-2026');
 var yrs=[2021,2022,2023,2024,2025,2026],W=narrow?400:760,L=narrow?30:38,R=narrow?8:16,top=22,H=narrow?270:310,bot=H-30;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var g=el('g');svg.appendChild(g);
 var N=72,st=(W-L-R)/N,Y=function(v){return top+(22-v)/22*(bot-top);};
 [0,5,10,15,20].forEach(function(v){g.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:v?FAINT:INK,'stroke-width':v?1:2}));T(g,L-6,Y(v)+4,v+'%',{a:'end',s:11.5,f:v?MUTED:INK,w:v?'normal':'bold'});});
 var bars=[];
 yrs.forEach(function(y,yi){T(g,L+st*(yi*12+6),bot+19,String(y),{a:'middle',s:12.5,w:'bold'});if(yi)g.appendChild(el('line',{x1:L+st*yi*12,x2:L+st*yi*12,y1:bot,y2:bot+6,stroke:INK,'stroke-width':1.5}));
  MO[y].forEach(function(v,m){if(v==null)return;var x=L+st*(yi*12+m)+st*.14,w=st*.72,hi=v>=17;var r=el('rect',{x:x,y:bot,width:w,height:0,rx:1.5,fill:hi?GREEN:(y==2026?LIGHT:GRAY)});g.appendChild(r);bars.push([r,v,y,m]);});});
 seen(svg,function(){bars.forEach(function(b,i){setTimeout(function(){b[0].style.transition='all .45s ease';b[0].setAttribute('y',Y(b[1]));b[0].setAttribute('height',bot-Y(b[1]));},i*9);});
  setTimeout(function(){var i22=12+9,i26=60+10;T(g,L+st*(i22+.5),Y(20)-7,'20%, Oct. 2022',{a:'middle',s:narrow?11:12.5,w:'bold',f:GREEN});T(g,L+st*(i26+.5),Y(20)-7,'20%, Nov. 2026',{a:'end',s:narrow?11:12.5,w:'bold',f:GREEN});},bars.length*9+300);});
 var tp=tip(box);svg.addEventListener('mousemove',function(e){var r=svg.getBoundingClientRect(),x=(e.clientX-r.left)*W/r.width,i=Math.floor((x-L)/st);if(i<0||i>=N){tp.style.display='none';return;}var y=yrs[Math.floor(i/12)],m=i%12,v=MO[y][m];tp.style.display='block';tp.innerHTML='<b>'+MN[m]+' '+y+'</b>: '+(v==null?'no poll':v?v+'%':'under 1%');var bx=box.getBoundingClientRect();tp.style.left=Math.min(e.clientX-bx.left+12,bx.width-150)+'px';tp.style.top=(e.clientY-bx.top-40)+'px';});svg.addEventListener('mouseleave',function(){tp.style.display='none';});
 src(box,'Source: <a href="https://news.gallup.com/poll/717371/satisfaction-drops-republicans-mood-sours.aspx">Gallup</a> monthly telephone polls; Nov. 4-19, 2026, 1,002 adults, margin of error ±4 points. Gaps are months with no poll.');
}

function boot(){var m={'nid-ml-long':function(b){long(b,false);},'nid-ml-home':function(b){long(b,true);},'nid-ml-hard':hardship,'nid-ml-month':month};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
