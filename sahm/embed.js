/* The News in Data: Pew stay-at-home moms (Dec. 10, 2026).
   Mounts: #nid-sah-tiers, #nid-sah-trend, #nid-sah-find, #nid-sah-home */
(function(){
if(window.__nidSah)return;window.__nidSah=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
var Y=[1990,1991,1992,1993,1994,1995,1996,1997,1998,1999,2000,2001,2002,2003,2004,2005,2006,2007,2008,2009,2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024,2025,2026];
var HOME=[24,23,22,23,21,21,21,21,21,22,21,22,23,23,24,24,25,23,23,22,22,23,23,23,24,24,23,23,24,23,22,22,22,21,22,22,22];
var FT=[48,48,49,49,48,49,50,51,52,52,52,52,51,50,49,49,50,52,52,52,51,50,50,50,51,52,53,53,54,55,56,57,57,58,57,58,58];
var PT=[25,24,25,24,25,25,25,23,23,23,23,22,22,22,22,22,21,21,20,20,20,20,20,19,19,19,18,18,17,17,17,16,15,16,17,17,16];
var FIND=[['Number of children',[['One child',18],['Two',21],['Three',27],['Four or more',39]]],
 ['Age of youngest child',[['0 to 5',27],['6 to 12',19],['13 to 17',15]]],
 ['Education (ages 25–64)',[['High school or less',34],['Some college',20],['Bachelor’s or more',15]]],
 ['Household income',[['Lower income',43],['Middle income',17],['Upper income',10]]],
 ['Race and ethnicity',[['Hispanic',29],['Asian',26],['White',19],['Black',16]]],
 ['Nativity',[['Foreign-born',31],['U.S.-born',18]]]];
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-sah-css'))return;var s=document.createElement('style');s.id='nid-sah-css';
 s.textContent='.nid-sah{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-sah .sh-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-sah .sh-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-sah svg{width:100%;height:auto;display:block;overflow:visible}.nid-sah .sh-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-sah');var h=document.createElement('p');h.className='sh-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='sh-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='sh-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}
var SRC='Source: <a href="https://www.pewresearch.org/social-trends/2026/12/10/about-1-in-5-u-s-mothers-living-with-a-partner-are-stay-at-home-moms/">Pew Research Center</a> analysis of Current Population Survey (ASEC) data via IPUMS. Mothers ages 18–64 living with a child under 18 and a working spouse or partner.';

/* slope chart, 1990 vs 2026 */
function tiers(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Lower-Income Moms Now Stay Home At Four Times The Upper-Income Rate',compact?null:'Share of partnered mothers who stay at home, by household income');
 var W=narrow?400:760,top=26,H=narrow?330:360,bot=H-34,x0=narrow?118:250,x1=narrow?282:510;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var Yv=function(v){return bot-(v/50)*(bot-top);};
 [0,10,20,30,40,50].forEach(function(v){svg.appendChild(el('line',{x1:x0,x2:x1,y1:Yv(v),y2:Yv(v),stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));});
 [[x0,'1990'],[x1,'2026']].forEach(function(p){svg.appendChild(el('line',{x1:p[0],x2:p[0],y1:top-4,y2:bot,stroke:BLACK,'stroke-width':2}));T(svg,p[0],bot+22,p[1],{a:'middle',s:15,w:'bold',f:BLACK});});
 var S=[['Lower income',35,43,GREEN,4],['All partnered moms',24,22,DGRAY,2.5],['Upper income',19,10,INK,4]];
 var anim=[];
 S.forEach(function(s){var ln=el('line',{x1:x0,y1:Yv(s[1]),x2:x0,y2:Yv(s[1]),stroke:s[3],'stroke-width':s[4],'stroke-linecap':'round'});svg.appendChild(ln);
  svg.appendChild(el('circle',{cx:x0,cy:Yv(s[1]),r:6,fill:s[3]}));var c2=el('circle',{cx:x1,cy:Yv(s[2]),r:6,fill:s[3],opacity:0});svg.appendChild(c2);
  var dy=s[0]=='All partnered moms'?-2:0;
  T(svg,x0-12,Yv(s[1])+5+(s[0]=='All partnered moms'?2:0),s[1]+'%',{a:'end',s:15,w:'bold',f:s[3]});
  if(!narrow)T(svg,x0-52,Yv(s[1])+5+(s[0]=='All partnered moms'?2:0),s[0],{a:'end',s:14.5,f:s[3]});
  var lab=T(svg,x1+12,Yv(s[2])+5+dy,s[2]+'%'+(narrow?'':'  '+s[0]),{s:15,w:'bold',f:s[3]});lab.setAttribute('opacity',0);
  if(narrow){var l2=T(svg,x1+12,Yv(s[2])+21+dy,s[0],{s:12,f:s[3]});l2.setAttribute('opacity',0);anim.push([null,null,l2,0]);}
  anim.push([ln,c2,lab,Yv(s[2])]);});
 var mid=T(svg,x1+12,Yv(17)+5,'',{s:1});
 function go(){anim.forEach(function(a,i){setTimeout(function(){if(a[0]){a[0].style.transition='all .8s ease';a[0].setAttribute('x2',x1);a[0].setAttribute('y2',a[3]);a[1].style.transition='opacity .3s ease .7s';a[1].setAttribute('opacity',1);}a[2].style.transition='opacity .4s ease .8s';a[2].setAttribute('opacity',1);},i*120);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,'Middle-income moms were at 17% in 2026; Pew did not publish their 1990 share. Before 2007 the data cover married mothers only. '+SRC);
}

function trend(box){
 var narrow=box.clientWidth<520;
 frame(box,'More Moms Work Full Time, While About 1 In 5 Still Stay Home','Share of partnered mothers by work status, 1990–2026');
 var W=narrow?400:760,L=narrow?34:44,R=narrow?92:150,top=16,H=narrow?300:340,bot=H-30;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var X=function(y){return L+(y-1990)/36*(W-L-R);},Yv=function(v){return bot-v/70*(bot-top);};
 [0,10,20,30,40,50,60,70].forEach(function(v){svg.appendChild(el('line',{x1:L,x2:W-R,y1:Yv(v),y2:Yv(v),stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));if(v%20==0||!narrow)T(svg,L-8,Yv(v)+4,v+(v==70?'%':''),{a:'end',s:12,w:'bold',f:BLACK});});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:bot,stroke:BLACK,'stroke-width':2}));
 [1990,2000,2010,2020,2026].forEach(function(y){svg.appendChild(el('line',{x1:X(y),x2:X(y),y1:bot,y2:bot+5,stroke:BLACK,'stroke-width':2}));T(svg,X(y),bot+20,y,{a:'middle',s:12,w:'bold',f:BLACK});});
 svg.appendChild(el('line',{x1:X(2007),x2:X(2007),y1:top,y2:bot,stroke:GRAY,'stroke-dasharray':'3 3'}));
 T(svg,X(2007)+5,top+10,narrow?'Partners added':'Unmarried partners counted from 2007',{s:11,f:MUTED});
 var S=[['Work full time',FT,INK,2.5],['Work part time',PT,DGRAY,2.5],['Stay at home',HOME,GREEN,4]];var paths=[];
 S.forEach(function(s){var d=s[1].map(function(v,i){return (i?'L':'M')+X(Y[i]).toFixed(1)+' '+Yv(v).toFixed(1);}).join('');var p=el('path',{d:d,fill:'none',stroke:s[2],'stroke-width':s[3],'stroke-linejoin':'round'});svg.appendChild(p);paths.push(p);
  var v=s[1][s[1].length-1];T(svg,X(2026)+8,Yv(v)+5,v+'%'+(narrow?'':' '+s[0].toLowerCase()),{s:14,w:'bold',f:s[2]});if(narrow)T(svg,X(2026)+8,Yv(v)+19,s[0].replace('Work ','').replace('Stay at home','at home'),{s:11,f:s[2]});});
 seen(svg,function(){paths.forEach(function(p){var L2=p.getTotalLength();p.style.strokeDasharray=L2;p.style.strokeDashoffset=L2;p.getBoundingClientRect();p.style.transition='stroke-dashoffset 1.4s ease';p.style.strokeDashoffset=0;});});
 src(box,'2021 is interpolated. Shares may not add to 100% because of rounding and other work arrangements. '+SRC);
}

function find(box){
 var narrow=box.clientWidth<520;
 frame(box,'Moms Of Four Or More Stay Home At Twice The One-Child Rate','Share of partnered mothers who stay at home, 2026. Find your group.');
 var W=narrow?400:760,L=narrow?150:230,R=46,row=26,gap=30,top=6;var n=0;FIND.forEach(function(g){n+=g[1].length;});var H=top+n*row+FIND.length*gap+6;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/50*(W-L-R);};var bars=[];var y=top;
 svg.appendChild(el('line',{x1:X(22),x2:X(22),y1:top,y2:H-4,stroke:DGRAY,'stroke-dasharray':'4 3'}));
 FIND.forEach(function(g){T(svg,narrow?4:L-10,y+gap-10,g[0].toUpperCase(),{a:narrow?'start':'end',s:11.5,w:'bold',f:MUTED});y+=gap;
  var mx=Math.max.apply(null,g[1].map(function(r){return r[1];}));
  g[1].forEach(function(r){var hi=r[1]==mx;T(svg,L-10,y+row/2+5,r[0],{a:'end',s:narrow?13:14,f:INK,w:hi?'bold':'normal'});
   var b=el('rect',{x:L,y:y+4,width:0,height:row-8,fill:hi?GREEN:LGREEN});svg.appendChild(b);var t=T(svg,X(r[1])+6,y+row/2+5,r[1]+'%',{s:13.5,w:'bold',f:hi?GREEN:INK});t.setAttribute('opacity',0);bars.push([b,t,X(r[1])-L]);y+=row;});});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top+gap-4,y2:H-4,stroke:BLACK,'stroke-width':2}));
 T(svg,X(22)+4,H-2,'All: 22%',{s:11,f:MUTED});
 seen(svg,function(){bars.forEach(function(b,i){setTimeout(function(){b[0].style.transition='width .5s ease';b[0].setAttribute('width',b[2]);b[1].style.transition='opacity .3s ease .4s';b[1].setAttribute('opacity',1);},i*40);});});
 src(box,'Race groups: White, Black and Asian adults are single-race and not Hispanic; Hispanics are of any race. '+SRC);
}

function boot(){var m={'nid-sah-tiers':function(b){tiers(b,false);},'nid-sah-home':function(b){tiers(b,true);},'nid-sah-trend':trend,'nid-sah-find':find};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
