/* The News in Data: chickens killed for egg production (OWID, Nov. 30, 2026). Mounts: #nid-eg-waffle, #nid-eg-trend, #nid-eg-countries, #nid-eg-home */
(function(){
if(window.__nidEg)return;window.__nidEg=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',RULE='#dce5e0',FAINT='#eef3f0',GOLD='#c98a1a',GOLDL='#ecc778',GRAY='#9aaba3',GRAYL='#cbd5d0';
var SERIF='"Times New Roman",Times,serif';
/* world, billions of chickens killed for eggs, 1990-2024 (OWID estimate) */
var WORLD=[5.75,5.88,5.86,5.92,6.46,6.68,6.94,7.15,7.35,7.59,7.92,8.14,8.40,8.55,8.86,9.12,9.43,9.69,9.98,10.12,10.38,10.53,10.85,10.97,11.19,11.33,11.69,11.81,11.94,12.52,12.98,13.07,13.27,13.65,13.83];
var TOP=[['China',5370],['India',1080],['Indonesia',664],['United States',600],['Brazil',444],['Bangladesh',390],['Mexico',357],['Russia',259],['Philippines',227],['Nigeria',219]];
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-eg-css'))return;var s=document.createElement('style');s.id='nid-eg-css';
 s.textContent='.nid-eg{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-eg .eg-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-eg .eg-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-eg svg{width:100%;height:auto;display:block;overflow:visible}.nid-eg .eg-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}.nid-eg .eg-key{display:flex;flex-wrap:wrap;gap:.3em 1.1em;justify-content:center;margin:0 0 .6em;font:13px '+SERIF+';color:'+MUTED+'}.nid-eg .eg-key i{width:11px;height:11px;border-radius:2px;display:inline-block;margin-right:.35em;vertical-align:-1px}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-eg');var h=document.createElement('p');h.className='eg-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='eg-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='eg-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function key(box,items){var k=document.createElement('div');k.className='eg-key';k.innerHTML=items.map(function(i){return '<span><i style="background:'+i[0]+'"></i>'+i[1]+'</span>';}).join('');[].forEach.call(k.querySelectorAll('span'),function(s){hard(s,'13px');});box.appendChild(k);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}
var SRC='Source: <a href="https://ourworldindata.org/egg-production-kills-more-animals-than-beef-pork-and-lamb-combined">Our World in Data</a> estimates of chickens killed for egg production (Rosado, 2026), built from FAO hen counts; FAOSTAT slaughter counts for cattle, pigs and sheep. 2024.';

function waffle(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Eggs Kill 5.5 Times As Many Animals As Beef, Pork And Lamb Combined',compact?null:'Animals killed worldwide in 2024. Each square is 100 million animals');
 if(!compact)key(box,[[GOLD,'Laying hens'],[GOLDL,'Male chicks'],[INK,'Cattle'],[GRAY,'Pigs'],[GRAYL,'Sheep']]);
 var W=narrow?400:760,cols=10,cell=narrow?13:17,gap=narrow?3:4,gw=cols*cell+(cols-1)*gap,rows=14;
 var lx=narrow?18:120,rx=narrow?W-18-gw:W-120-gw,top=compact?44:56,H=top+rows*(cell+gap)+40;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 /* egg: 138 squares, half hens, half male chicks (OWID: about half each) */
 var egg=[];for(var i=0;i<138;i++)egg.push(i<69?GOLD:GOLDL);
 var meat=[];for(i=0;i<3;i++)meat.push(INK);for(i=0;i<15;i++)meat.push(GRAY);for(i=0;i<7;i++)meat.push(GRAYL);
 function block(x,arr,title,sub,big){T(svg,x+gw/2,top-(compact?22:30),title,{a:'middle',s:narrow?13.5:16,w:'bold'});T(svg,x+gw/2,top-(compact?6:12),sub,{a:'middle',s:narrow?11.5:13,f:MUTED});
  var rs=[];arr.forEach(function(c,k){var r=Math.floor(k/cols),cc=k%cols;var rc=el('rect',{x:x+cc*(cell+gap),y:top+(rows-1-r)*(cell+gap),width:cell,height:cell,rx:2.5,fill:FAINT});svg.appendChild(rc);rs.push([rc,c]);});
  T(svg,x+gw/2,top+rows*(cell+gap)+22,big,{a:'middle',s:narrow?15:19,w:'bold',f:arr[0]==GOLD?GOLD:INK});return rs;}
 var a=block(lx,egg,'Egg production',narrow?'hens and male chicks':'laying hens and male chicks','13.8 billion');
 var b=block(rx,meat,'Beef, pork and lamb',narrow?'cattle, pigs, sheep':'cattle, pigs and sheep','2.5 billion');
 if(!narrow){T(svg,W/2,top+rows*(cell+gap)/2,'5.5×',{a:'middle',s:44,w:'bold',f:GOLD});T(svg,W/2,top+rows*(cell+gap)/2+22,'as many',{a:'middle',s:14,f:MUTED});}
 function go(){a.concat(b).forEach(function(o,k){setTimeout(function(){o[0].setAttribute('fill',o[1]);},Math.min(k,170)*9);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,SRC+' Hens and chicks are split evenly here, as Our World in Data estimates about half of each.');
}

function trend(box){
 var narrow=box.clientWidth<520;
 frame(box,'Chickens Killed For Eggs Have More Than Doubled Since 1990','Laying hens and male chicks killed worldwide each year, billions');
 var W=narrow?400:760,H=narrow?280:320,L=narrow?28:36,R=narrow?54:70,top=24,bot=H-30;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var X=function(y){return L+(y-1990)/34*(W-L-R);},Y=function(v){return top+(16-v)/16*(bot-top);};
 [0,4,8,12,16].forEach(function(v){svg.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:v?FAINT:INK,'stroke-width':v?1:2}));T(svg,L-6,Y(v)+4,String(v),{a:'end',s:12,f:v?MUTED:INK,w:v?'normal':'bold'});});
 [1990,2000,2010,2024].forEach(function(y){T(svg,X(y),bot+18,String(y),{a:'middle',s:12,w:'bold'});});
 var pts=WORLD.map(function(v,i){return [1990+i,v];});
 var d=pts.map(function(p,i){return (i?'L':'M')+X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1);}).join('');
 var area=el('path',{d:d+'L'+X(2024)+','+Y(0)+'L'+X(1990)+','+Y(0)+'Z',fill:GOLDL,opacity:0});svg.appendChild(area);
 var ln=el('path',{d:d,fill:'none',stroke:GOLD,'stroke-width':3});svg.appendChild(ln);
 seen(svg,function(){var Lg=ln.getTotalLength();ln.style.strokeDasharray=Lg;ln.style.strokeDashoffset=Lg;ln.getBoundingClientRect();ln.style.transition='stroke-dashoffset 1.8s ease';ln.style.strokeDashoffset=0;area.style.transition='opacity 1.2s ease .8s';area.setAttribute('opacity',.45);
  setTimeout(function(){svg.appendChild(el('circle',{cx:X(1990),cy:Y(5.75),r:4,fill:GOLD}));T(svg,X(1990)+8,Y(5.75)-10,'5.8 billion',{s:narrow?12:13.5,w:'bold'});
   svg.appendChild(el('circle',{cx:X(2024),cy:Y(13.83),r:5,fill:GOLD}));T(svg,X(2024)+8,Y(13.83)+5,'13.8B',{s:narrow?12.5:14,w:'bold',f:GOLD});},1900);});
 src(box,SRC.replace('; FAOSTAT slaughter counts for cattle, pigs and sheep. 2024.','. Our World in Data puts the 2024 range at 12 billion to 15 billion, mostly because of uncertainty about China.'));
}

function countries(box){
 var narrow=box.clientWidth<520;
 frame(box,'China Accounts For About 4 In 10 Of The Chickens Killed For Eggs','Laying hens and male chicks killed in 2024, millions, top 10 countries');
 var W=narrow?400:760,row=narrow?28:31,L=narrow?98:130,R=narrow?52:64,top=6,H=top+TOP.length*row+8;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/5370*(W-L-R);};
 var bars=[];TOP.forEach(function(c,i){var y=top+i*row;T(svg,L-10,y+row/2+5,c[0],{a:'end',s:narrow?13:14.5,w:c[0]=='United States'?'bold':'normal'});
  var r=el('rect',{x:L,y:y+5,width:0,height:row-10,rx:3,fill:i==0?GOLD:(c[0]=='United States'?INK:GOLDL)});svg.appendChild(r);
  var t=T(svg,L+6,y+row/2+5,c[1].toLocaleString(),{s:13,w:'bold'});bars.push([r,t,c[1]]);});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:top+TOP.length*row,stroke:INK,'stroke-width':2}));
 seen(svg,function(){bars.forEach(function(b,i){setTimeout(function(){b[0].style.transition='width 1s ease';b[0].setAttribute('width',X(b[2])-L);b[1].setAttribute('x',X(b[2])+6);},i*70);});});
 src(box,'Source: <a href="https://ourworldindata.org/grapher/chickens-killed-for-eggs">Our World in Data</a> estimates, 2024. China’s figure is the least certain.');
}

function boot(){var m={'nid-eg-waffle':function(b){waffle(b,false);},'nid-eg-home':function(b){waffle(b,true);},'nid-eg-trend':trend,'nid-eg-countries':countries};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
