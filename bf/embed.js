/* The News in Data: Black Friday 2026 (Nov. 29, 2026). Mounts: #nid-bf-year, #nid-bf-week, #nid-bf-growth, #nid-bf-home */
(function(){
if(window.__nidBf)return;window.__nidBf=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',RULE='#dce5e0',FAINT='#eef3f0',GRAY='#b9c6bf',GOLD='#d9a441',RUST='#b8483a',LIGHT='#9fcbb6',DARKG='#55656b';
var SERIF='"Times New Roman",Times,serif',SANS='-apple-system,"Helvetica Neue",Arial,sans-serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SANS,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function css(){if(document.getElementById('nid-bf-css'))return;var s=document.createElement('style');s.id='nid-bf-css';
 s.textContent='.nid-bf{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-bf .bf-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-bf .bf-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .8em;line-height:1.35}.nid-bf svg{width:100%;height:auto;display:block;overflow:visible}.nid-bf .bf-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}.nid-bf .bf-btns{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin:0 0 .7em}.nid-bf .bf-btns button{font:13px '+SANS+';padding:.42em .95em;border-radius:99px;border:1px solid '+RULE+';background:#fff;color:'+INK+';cursor:pointer}.nid-bf .bf-btns button.on{background:'+GREEN+';color:#fff;border-color:'+GREEN+'}.nid-bf .bf-key{display:flex;flex-wrap:wrap;gap:.3em 1.1em;justify-content:center;margin:0 0 .6em;font:12px '+SANS+';color:'+MUTED+'}.nid-bf .bf-key i{width:11px;height:11px;border-radius:2px;display:inline-block;margin-right:.35em;vertical-align:-1px}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-bf');var h=document.createElement('p');h.className='bf-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='bf-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='bf-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function key(box,items){var k=document.createElement('div');k.className='bf-key';k.innerHTML=items.map(function(i){return '<span><i style="background:'+i[0]+(i[2]?';outline:1.5px dashed '+i[2]+';outline-offset:-1.5px':'')+'"></i>'+i[1]+'</span>';}).join('');box.appendChild(k);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.25});io.observe(node);}else fn();}
var defs=0;function hatch(svg,col){var id='bfh'+(defs++);var d=el('defs');var p=el('pattern',{id:id,width:6,height:6,patternUnits:'userSpaceOnUse',patternTransform:'rotate(45)'});p.appendChild(el('rect',{width:6,height:6,fill:'#fff'}));p.appendChild(el('line',{x1:0,y1:0,x2:0,y2:6,stroke:col,'stroke-width':3}));d.appendChild(p);svg.appendChild(d);return 'url(#'+id+')';}

/* Adobe Analytics, U.S. online spending on Black Friday ($ billions); CPI-U November (October for 2026) via FRED */
var BF=[[2017,5.03],[2018,6.2],[2019,7.4],[2020,9.0],[2021,8.9],[2022,9.12],[2023,9.8],[2024,10.8],[2025,11.8],[2026,13.1]];
var CPI={2017:247.284,2018:252.594,2019:257.879,2020:260.911,2021:278.919,2022:298.786,2023:308.148,2024:316.528,2025:325.063,2026:337.476};
function year(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Black Friday Online Spending Hit A Record $13.1 Billion, $200 Million Above Adobe’s Forecast',compact?null:'U.S. online spending on Black Friday each year, according to Adobe Analytics.');
 var btns=document.createElement('div');btns.className='bf-btns';if(!compact)box.appendChild(btns);
 var W=narrow?400:760,L=narrow?40:50,R=narrow?10:20,top=24,H=narrow?290:340,bot=H-26,n=BF.length,bw=(W-L-R)/n;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var g=el('g');svg.appendChild(g);
 function draw(real){g.innerHTML='';var D=BF.map(function(b){return [b[0],real?b[1]*CPI[2026]/CPI[b[0]]:b[1]];});var hi=14,Y=function(v){return top+(hi-v)/hi*(bot-top);};
  [0,3,6,9,12].forEach(function(v){g.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:v?FAINT:RULE}));T(g,L-6,Y(v)+4,'$'+v+(narrow?'B':' bil.'),{a:'end',s:10.5,f:MUTED});});
  D.forEach(function(d,i){var x=L+i*bw+bw*.16,w=bw*.68,last=d[0]==2026;var r=el('rect',{x:x,y:bot,width:w,height:0,rx:3,fill:last?GREEN:(real?'#7f9a8c':DARKG)});g.appendChild(r);
   setTimeout(function(){r.style.transition='height .6s ease, y .6s ease';r.setAttribute('y',Y(d[1]));r.setAttribute('height',bot-Y(d[1]));},60+i*70);
   T(g,x+w/2,Y(d[1])-6,'$'+d[1].toFixed(1),{a:'middle',s:narrow?10:12,w:last?'700':'500',f:last?GREEN:INK});
   T(g,x+w/2,bot+17,narrow?"'"+String(d[0]).slice(2):String(d[0]),{a:'middle',s:10.5,f:last?INK:MUTED,w:last?'700':'normal'});});
  if(!real){var i=n-1,x=L+i*bw+bw*.06,w=bw*.88,fy=Y(12.9);g.appendChild(el('line',{x1:x,x2:x+w,y1:fy,y2:fy,stroke:GOLD,'stroke-width':2.5,'stroke-dasharray':'5 3'}));
   T(g,x-6,fy+4,narrow?'Forecast $12.9':'Adobe’s September forecast: $12.9 bil.',{a:'end',s:narrow?10:11.5,f:'#a8751e',w:'700'});}
  else T(g,L+4,top-8,'In October 2026 dollars',{s:11,f:MUTED,w:'700'});}
 [['As reported',0],['Adjusted for inflation',1]].forEach(function(b){var e=document.createElement('button');e.textContent=b[0];e.addEventListener('click',function(){[].forEach.call(btns.children,function(x){x.className='';});e.className='on';draw(b[1]);});btns.appendChild(e);});
 if(btns.children[0])btns.children[0].className='on';
 seen(svg,function(){draw(0);});
 if(!compact)src(box,'Sources: Adobe Analytics Black Friday reports, 2017-2026; Adobe 2026 holiday forecast (September); consumer price index via FRED for the inflation adjustment.');
}
/* Cyber Week, $ billions. 2025 actuals (Adobe); 2026 Black Friday actual, other days Adobe forecasts; Thanksgiving 2026 implied by Adobe's $47.5B five-day forecast */
var WK=[['Thanksgiving','Thu.',6.4,6.8,'imp'],['Black Friday','Fri.',11.8,13.1,'act'],['Saturday','Sat.',null,6.1,'fc'],['Sunday','Sun.',null,6.4,'fc'],['Cyber Monday','Mon.',14.25,15.1,'fc']];
function week(box){
 var narrow=box.clientWidth<520;
 frame(box,'Cyber Monday Is Expected To Be The First $15 Billion Day Of U.S. Online Shopping','Online spending by day of Cyber Week. Adobe has reported Black Friday; the other 2026 days are its forecasts.');
 key(box,[[DARKG,'2025'],[GREEN,'2026, reported'],['#e6f2ec','2026, forecast',GREEN]]);
 var W=narrow?400:760,L=narrow?40:50,R=narrow?10:20,top=24,H=narrow?300:340,bot=H-40,n=WK.length,gw=(W-L-R)/n,hi=16,Y=function(v){return top+(hi-v)/hi*(bot-top);};
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var hp=hatch(svg,'#bfe0d0');var bars=[];
 [0,5,10,15].forEach(function(v){svg.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:v?FAINT:RULE}));T(svg,L-6,Y(v)+4,'$'+v+(narrow?'B':' bil.'),{a:'end',s:10.5,f:MUTED});});
 svg.appendChild(el('line',{x1:L,x2:W-R,y1:Y(15),y2:Y(15),stroke:GOLD,'stroke-dasharray':'4 3'}));
 WK.forEach(function(d,i){var x0=L+i*gw,bw=gw*.34;
  if(d[2]!=null){var a=el('rect',{x:x0+gw*.13,y:bot,width:bw,height:0,rx:3,fill:DARKG});svg.appendChild(a);bars.push([a,Y(d[2]),bot-Y(d[2])]);T(svg,x0+gw*.13+bw/2,Y(d[2])-6,'$'+d[2],{a:'middle',s:narrow?9.5:11.5,f:MUTED});}
  else {T(svg,x0+gw*.13+bw/2,bot-6,narrow?'—':'n/a',{a:'middle',s:10,f:MUTED});}
  var act=d[4]=='act',b=el('rect',{x:x0+gw*.53,y:bot,width:bw,height:0,rx:3,fill:act?GREEN:hp,stroke:act?'none':GREEN,'stroke-width':1.3,'stroke-dasharray':act?'none':'4 2'});svg.appendChild(b);bars.push([b,Y(d[3]),bot-Y(d[3])]);
  T(svg,x0+gw*.53+bw/2,Y(d[3])-6,'$'+d[3],{a:'middle',s:narrow?10:12,w:'700',f:act?GREEN:INK});
  T(svg,x0+gw/2,bot+17,narrow?d[1]:d[0],{a:'middle',s:narrow?11:12,w:i==4||i==1?'700':'normal'});
  if(d[4]=='imp')T(svg,x0+gw/2,bot+31,narrow?'implied':'implied by forecast',{a:'middle',s:narrow?9:10,f:MUTED});});
 T(svg,L+4,Y(15)-6,narrow?'$15B':'$15 billion',{a:'start',s:11,f:'#a8751e',w:'700'});
 T(svg,W-R,top-8,narrow?'2025 Sat. + Sun.: $11.8B combined':'2025: Saturday and Sunday combined were $11.8 billion',{a:'end',s:10.5,f:MUTED});
 seen(svg,function(){bars.forEach(function(b,i){setTimeout(function(){b[0].style.transition='height .6s ease, y .6s ease';b[0].setAttribute('y',b[1]);b[0].setAttribute('height',b[2]);},i*90);});});
 src(box,'Sources: Adobe Analytics 2025 Cyber Week results and 2026 Black Friday result and forecasts, via Adobe and BigGo Finance. Thanksgiving 2026 is the $47.5 billion five-day forecast minus the other four days.');
}
/* year-over-year change, % */
var GR=[['AI-referred shopping traffic, Thanksgiving',163,'ai'],['AI-referred traffic, full season (forecast)',130,'ai'],['Purchase rate of AI-referred visitors',68,'ai'],['Black Friday online spending',11.1,'sp'],['Holiday-season online spending (forecast)',6.7,'sp'],['Inflation, latest reading',3.8,'ref'],['Black Friday store visits',-2.2,'st']];
function growth(box){
 var narrow=box.clientWidth<520;
 frame(box,'Shoppers Arriving From AI Chatbots Grew Far Faster Than Spending, While Store Visits Fell','Change from a year earlier.');
 var W=narrow?400:760,L=narrow?150:290,R=narrow?40:60,rowH=narrow?34:38,top=6,H=top+GR.length*rowH+20;
 var lo=-20,hi=170,X=function(v){return L+(v-lo)/(hi-lo)*(W-L-R);};
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var bars=[];
 [0,50,100,150].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top,y2:H-18,stroke:v?FAINT:MUTED}));T(svg,X(v),H-4,(v>0?'+':'')+v+'%',{a:'middle',s:10.5,f:MUTED});});
 GR.forEach(function(d,i){var y=top+i*rowH,col=d[2]=='ai'?GOLD:d[2]=='sp'?GREEN:d[2]=='st'?RUST:GRAY;
  var lab=narrow?d[0].replace('AI-referred shopping traffic, Thanksgiving','AI traffic, Thanksgiving').replace('AI-referred traffic, full season (forecast)','AI traffic, season (fcst.)').replace('Purchase rate of AI-referred visitors','AI visitors’ purchase rate').replace('Black Friday online spending','Black Friday online').replace('Holiday-season online spending (forecast)','Season online (fcst.)').replace('Inflation, latest reading','Inflation').replace('Black Friday store visits','Store visits, Fri.'):d[0];
  T(svg,L-10,y+rowH/2+4,lab,{a:'end',s:narrow?11:12.5,w:i==0?'700':'normal'});
  var x0=X(0),x1=X(d[1]),r=el('rect',{x:x0,y:y+8,width:0,height:rowH-16,rx:3,fill:col});svg.appendChild(r);bars.push([r,Math.min(x0,x1),Math.abs(x1-x0)]);
  var t=T(svg,(d[1]>=0?x1+6:X(0)+6),y+rowH/2+4,(d[1]>0?'+':'')+d[1]+'%',{a:'start',s:narrow?11:12.5,w:'700',f:col==GRAY?MUTED:col=='#d9a441'?'#a8751e':col});t.style.opacity=0;bars.push([t]);});
 seen(svg,function(){bars.forEach(function(b,i){setTimeout(function(){if(b[1]!=null){b[0].style.transition='width .7s ease, x .7s ease';b[0].setAttribute('x',b[1]);b[0].setAttribute('width',b[2]);}else{b[0].style.transition='opacity .4s';b[0].style.opacity=1;}},i*80);});});
 src(box,'Sources: Adobe Analytics 2026 holiday shopping report (AI traffic and spending); Adobe via BigGo Finance (AI visitors’ purchase rate); PassBy (store visits); BigGo Finance (inflation). The season figures are Adobe forecasts.');
}
function boot(){var m={'nid-bf-year':function(b){year(b,false);},'nid-bf-home':function(b){year(b,true);},'nid-bf-week':week,'nid-bf-growth':growth};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
