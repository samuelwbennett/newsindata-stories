/* The News in Data: Gallup/West Health self-rated mental and physical health, 2001–2026 (Dec. 16, 2026).
   Mounts: #nid-gmh-trend, #nid-gmh-groups, #nid-gmh-dist, #nid-gmh-home */
(function(){
if(window.__nidGmh)return;window.__nidGmh=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-gmh-css'))return;var s=document.createElement('style');s.id='nid-gmh-css';
 s.textContent='.nid-gmh{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-gmh .x-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-gmh .x-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-gmh svg{width:100%;height:auto;display:block;overflow:visible}.nid-gmh .x-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-gmh');var h=document.createElement('p');h.className='x-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='x-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='x-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}


var MH=[43, 43, 43, 51, 42, 45, 45, 45, 43, 45, 46, 48, 47, 45, 43, 44, 45, 43, 43, 34, 34, 31, 33, 31, 29, 31],PH=[29, 34, 32, 32, 28, 28, 31, 32, 30, 30, 32, 32, 31, 29, 29, 31, 29, 28, 28, 29, 27, 26, 24, 24, 25, 25];
var SRC='Source: <a href="https://news.gallup.com/poll/1000166/us-mental-health-continues-post-covid-slump">Gallup</a> (West Health-Gallup Health and Healthcare survey), telephone survey of 1,002 U.S. adults, Nov. 4–19, 2026, margin of error ±4 points; earlier years from Gallup’s November surveys.';
function trend(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Excellent Mental Health Ratings Fell After 2019 And Haven’t Recovered',compact?null:'Share of U.S. adults who rate their own health as excellent, 2001–2026');
 var W=narrow?400:760,L=narrow?34:44,R=narrow?70:110,top=14,H=narrow?300:360,bot=H-30;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(i){return L+i/25*(W-L-R);},Y=function(v){return bot-(v-15)/40*(bot-top);};
 svg.appendChild(el('rect',{x:X(19),y:top,width:X(25)-X(19),height:bot-top,fill:'#f2f5f3'}));T(svg,X(19)+6,top+14,'Since 2020',{s:12.5,w:'bold',f:MUTED});
 [20,30,40,50].forEach(function(v){svg.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:FAINT}));T(svg,L-8,Y(v)+4,v+(v==50?'%':''),{a:'end',s:12,w:'bold',f:BLACK});});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:bot,stroke:BLACK,'stroke-width':2}));svg.appendChild(el('line',{x1:L,x2:W-R,y1:bot,y2:bot,stroke:BLACK,'stroke-width':2}));
 [2001,2005,2010,2015,2019,2026].forEach(function(y){if(narrow&&(y==2005||y==2015))return;var i=y-2001;svg.appendChild(el('line',{x1:X(i),x2:X(i),y1:bot,y2:bot+5,stroke:BLACK,'stroke-width':2}));T(svg,X(i),bot+20,y,{a:'middle',s:12,w:'bold',f:BLACK});});
 var ps=[];[[MH,GREEN,'Mental'],[PH,DGRAY,'Physical']].forEach(function(s){var d=s[0].map(function(v,i){return (i?'L':'M')+X(i).toFixed(1)+' '+Y(v).toFixed(1);}).join('');var p=el('path',{d:d,fill:'none',stroke:s[1],'stroke-width':s[2]=='Mental'?4:3,'stroke-linejoin':'round'});svg.appendChild(p);ps.push(p);
  svg.appendChild(el('circle',{cx:X(25),cy:Y(s[0][25]),r:5,fill:s[1]}));T(svg,X(25)+9,Y(s[0][25])+5,s[0][25]+'%'+(narrow?'':' '+s[2].toLowerCase()),{s:15,w:'bold',f:s[1]});if(narrow)T(svg,X(25)+9,Y(s[0][25])+20,s[2].toLowerCase(),{s:12,f:s[1]});});
 svg.appendChild(el('circle',{cx:X(18),cy:Y(43),r:5,fill:GREEN}));T(svg,X(18)+2,Y(43)+24,'43% in 2019',{a:'end',s:14,w:'bold',f:GREEN});
 function go(){ps.forEach(function(p){var L2=p.getTotalLength();p.style.strokeDasharray=L2;p.style.strokeDashoffset=L2;p.getBoundingClientRect();p.style.transition='stroke-dashoffset 1.6s ease';p.style.strokeDashoffset=0;});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,'Question: How would you describe your own mental (physical) health at this time — excellent, good, only fair or poor? '+SRC);
}
var GRP=[['Age',[['18–34',19],['35–54',33],['55 and older',38]]],['Household income',[['Under $50,000',21],['$50,000–$99,999',31],['$100,000 or more',46]]],['Gender',[['Women',27],['Men',35]]],['Marital status',[['Not married',25],['Married',40]]],['Party',[['Democrats',20],['Independents',33],['Republicans',46]]],['Race',[['People of color',24],['White',35]]],['Education',[['No college degree',30],['College graduate',33]]]];
function groups(box){
 var narrow=box.clientWidth<520;
 frame(box,'Only 19% Of Adults Under 35 Rate Their Mental Health Excellent','Share rating their mental health excellent, 2026. Find your group.');
 var W=narrow?400:760,L=narrow?150:230,R=46,row=26,gap=30,n=0;GRP.forEach(function(g){n+=g[1].length;});var H=n*row+GRP.length*gap+20;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/50*(W-L-R);};var bars=[],y=4;
 svg.appendChild(el('line',{x1:X(31),x2:X(31),y1:0,y2:H-14,stroke:DGRAY,'stroke-dasharray':'4 3'}));
 GRP.forEach(function(g){T(svg,narrow?4:L-10,y+gap-10,g[0].toUpperCase(),{a:narrow?'start':'end',s:11.5,w:'bold',f:MUTED});y+=gap;var mn=Math.min.apply(null,g[1].map(function(r){return r[1];}));
  g[1].forEach(function(r){var lo=r[1]==mn;T(svg,L-10,y+row/2+5,r[0],{a:'end',s:narrow?13:14,w:lo?'bold':'normal',f:INK});var b=el('rect',{x:L,y:y+4,width:0,height:row-8,fill:lo?GREEN:LGREEN});svg.appendChild(b);var t=T(svg,X(r[1])+6,y+row/2+5,r[1]+'%',{s:13.5,w:'bold',f:lo?GREEN:INK});t.setAttribute('opacity',0);bars.push([b,t,X(r[1])-L]);y+=row;});});
 svg.appendChild(el('line',{x1:L,x2:L,y1:gap-6,y2:H-14,stroke:BLACK,'stroke-width':2}));T(svg,X(31)+4,H-2,'All adults: 31%',{s:11.5,f:MUTED});
 seen(svg,function(){bars.forEach(function(b,i){setTimeout(function(){b[0].style.transition='width .5s';b[0].setAttribute('width',b[2]);b[1].style.transition='opacity .3s .4s';b[1].setAttribute('opacity',1);},i*40);});});
 src(box,'Lowest group in each category highlighted. Subgroup margins of error are larger than ±4 points. '+SRC);
}
function dist(box){
 var narrow=box.clientWidth<520;
 frame(box,'Three In Four Rate Their Mental Health Good Or Excellent','How U.S. adults rate their own health, 2026');
 var C=[['Excellent',GREEN],['Good',LGREEN],['Only fair',GRAY],['Poor',DGRAY]],D=[['Mental health',31,43,20,6],['Physical health',25,50,19,7]];
 var W=narrow?400:760,L=narrow?110:140,R=10,top=36,row=66,H=top+D.length*row+6;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};
 C.forEach(function(c,i){var x=narrow?[0,88,150,240][i]:L+i*110;svg.appendChild(el('rect',{x:x,y:4,width:14,height:14,fill:c[1]}));T(svg,x+20,16,c[0],{s:13.5,w:'bold',f:INK});});var segs=[];
 D.forEach(function(d,i){var y=top+i*row;T(svg,L-10,y+row/2+2,d[0],{a:'end',s:15,w:'bold',f:BLACK});var acc=0;for(var k=1;k<=4;k++){var v=d[k],x0=X(acc),x1=X(acc+v);var r=el('rect',{x:x0,y:y+8,width:Math.max(0,x1-x0-2),height:row-20,fill:C[k-1][1],opacity:0});svg.appendChild(r);segs.push(r);if(v>=(narrow?9:6)){var t=T(svg,(x0+x1)/2,y+row/2+4,v+'%',{a:'middle',s:narrow?15:17,w:'bold',f:k==1||k==4?'#fff':INK});t.setAttribute('opacity',0);segs.push(t);}acc+=v;}});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:H-4,stroke:BLACK,'stroke-width':2}));
 seen(svg,function(){segs.forEach(function(s,i){s.style.transition='opacity .4s ease '+(i*0.05)+'s';s.setAttribute('opacity',1);});});
 src(box,SRC);
}
function boot(){var m={'nid-gmh-trend':function(b){trend(b,false);},'nid-gmh-home':function(b){trend(b,true);},'nid-gmh-groups':groups,'nid-gmh-dist':dist};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
