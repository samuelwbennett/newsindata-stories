/* The News in Data: WHO Mortality Database suicide rates by sex, via Our World in Data (Dec. 15, 2026).
   Mounts: #nid-sui-scatter, #nid-sui-trend, #nid-sui-ratio, #nid-sui-home */
(function(){
if(window.__nidSui)return;window.__nidSui=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-sui-css'))return;var s=document.createElement('style');s.id='nid-sui-css';
 s.textContent='.nid-sui{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-sui .x-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-sui .x-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-sui svg{width:100%;height:auto;display:block;overflow:visible}.nid-sui .x-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-sui');var h=document.createElement('p');h.className='x-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='x-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='x-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}


var D=[['Argentina',2023,11.72,3.09],['Armenia',2024,1.78,0.56],['Australia',2024,16.56,5.15],['Austria',2024,15.56,4.40],['Belarus',2018,27.85,5.22],['Belgium',2022,16.92,7.35],['Belize',2022,13.01,4.14],['Brazil',2022,11.58,3.13],['Bulgaria',2023,7.72,2.23],['Canada',2024,12.32,4.54],['Chile',2023,14.98,3.83],['Colombia',2023,9.41,2.76],['Costa Rica',2022,13.10,3.35],['Croatia',2021,16.92,3.82],['Cuba',2021,18.02,3.76],['Cyprus',2022,5.52,2.01],['Czechia',2023,15.50,3.43],['Denmark',2022,11.56,3.45],['Dominican Republic',2018,11.52,2.58],['Ecuador',2022,9.97,2.76],['Egypt',2019,0.11,0.04],['El Salvador',2018,6.80,1.31],['Estonia',2024,17.79,3.75],['Finland',2024,17.99,6.53],['France',2023,15.42,4.78],['French Guiana',2016,15.50,3.63],['Georgia',2024,6.60,1.15],['Germany',2022,11.83,3.87],['Greece',2023,5.46,1.26],['Grenada',2023,8.01,3.82],['Guadeloupe',2016,8.86,1.72],['Guatemala',2023,5.50,1.47],['Guyana',2020,40.32,10.23],['Hong Kong',2017,12.16,5.80],['Hungary',2024,19.70,4.61],['Iceland',2024,16.35,4.99],['Iran',2017,6.65,3.24],['Ireland',2022,12.60,3.00],['Israel',2022,5.81,1.69],['Italy',2023,7.28,2.04],['Japan',2023,19.79,9.36],['Jordan',2018,0.19,0.04],['Kazakhstan',2024,13.06,2.21],['Kuwait',2024,2.19,1.06],['Kyrgyzstan',2023,9.50,2.08],['Latvia',2024,18.53,2.87],['Lebanon',2023,0.46,0.12],['Lithuania',2024,25.45,4.98],['Luxembourg',2024,8.57,4.52],['Malaysia',2020,0.10,0.04],['Maldives',2021,1.62,0.46],['Malta',2022,6.61,1.68],['Martinique',2016,8.90,3.22],['Mauritius',2023,17.24,3.20],['Mayotte',2016,3.51,0.82],['Mexico',2022,10.13,2.24],['Moldova',2023,16.87,2.20],['Mongolia',2024,28.72,3.88],['Montenegro',2019,6.07,1.94],['Netherlands',2023,11.93,5.06],['New Zealand',2018,17.41,6.88],['Nicaragua',2022,11.36,3.04],['North Macedonia',2023,6.88,2.00],['Norway',2023,15.62,6.73],['Panama',2022,4.34,0.77],['Paraguay',2021,10.91,4.94],['Peru',2022,2.96,1.41],['Philippines',2019,4.30,1.13],['Poland',2022,17.83,3.15],['Portugal',2022,10.63,3.07],['Puerto Rico',2022,10.75,1.87],['Qatar',2023,1.61,0.79],['Reunion',2016,15.40,3.52],['Romania',2022,11.80,1.90],['Russia',2019,18.38,2.95],['Saudi Arabia',2023,2.27,0.81],['Serbia',2023,11.06,3.23],['Seychelles',2021,13.71,5.16],['Singapore',2022,9.86,5.33],['Slovakia',2023,8.63,1.57],['Slovenia',2023,19.71,4.53],['South Africa',2020,0.58,0.14],['South Korea',2022,26.19,12.27],['Spain',2023,9.28,3.25],['Sri Lanka',2019,20.49,4.88],['Sweden',2023,14.55,6.41],['Switzerland',2023,11.97,4.92],['Tajikistan',2022,2.19,1.51],['Thailand',2023,14.72,3.23],['Trinidad and Tobago',2020,13.14,3.03],['Turkey',2023,6.92,2.31],['Turkmenistan',2015,3.39,1.43],['Ukraine',2019,21.67,3.58],['United Arab Emirates',2023,2.71,1.37],['United Kingdom',2024,12.71,4.10],['United States',2022,20.93,5.57],['Uruguay',2022,34.11,9.68],['Uzbekistan',2023,6.93,3.69],['Venezuela',2016,4.78,1.22]];
var TR=[['United States',[19.2,19.0,18.5,18.7,18.7,18.7,18.0,17.5,17.3,16.4,15.9,16.3,16.5,16.1,16.2,16.1,16.2,16.6,17.2,17.4,17.9,18.1,18.4,18.3,18.7,19.1,19.4,20.5,20.8,20.4,20.0,20.9,20.9],[4.5,4.3,4.2,4.3,4.1,4.0,4.0,4.0,4.0,3.7,3.6,3.7,3.8,3.8,4.2,4.0,4.1,4.3,4.5,4.6,4.7,4.9,5.0,5.1,5.4,5.7,5.7,5.8,5.9,5.6,5.2,5.4,5.6]],['South Korea',[11.1,10.5,11.9,13.9,13.9,15.7,18.8,19.2,27.5,22.0,19.7,21.1,25.5,31.9,32.6,32.5,28.5,30.0,30.5,35.6,36.2,37.2,32.2,32.5,30.9,29.6,28.3,27.0,29.2,28.2,26.7,27.0,26.2],[4.5,4.3,4.8,5.7,6.0,6.6,7.7,7.7,9.8,8.5,7.8,8.0,10.1,12.5,13.1,14.4,12.0,15.6,15.7,18.5,17.2,16.2,14.2,13.5,12.6,11.9,11.6,10.7,11.8,12.7,13.0,13.3,12.3]],['Japan',[17.6,17.5,18.6,18.4,18.9,18.9,19.4,20.5,28.4,28.4,27.1,26.2,26.9,29.4,27.6,28.1,27.1,27.5,27.4,28.3,26.9,25.6,24.0,23.5,22.1,21.0,19.3,19.0,18.4,18.4,18.6,18.7,19.6,19.8],[9.4,8.8,8.7,8.1,7.9,8.2,8.2,8.5,10.5,10.0,9.5,9.2,9.1,9.9,9.4,9.7,10.0,10.2,10.3,10.1,9.9,10.8,9.3,9.2,8.8,8.1,7.5,7.4,7.6,7.3,8.8,9.3,9.3,9.4]]];
var SRC='Source: WHO Mortality Database, via <a href="https://ourworldindata.org/grapher/suicide-rate-male-female-who-mdb">Our World in Data</a> (CC BY). Age-standardized deaths per 100,000 people, latest year available since 2015.';
var LAB={'United States':1,'South Korea':1,'Japan':1,'Uruguay':1,'Guyana':1,'Moldova':1,'Mongolia':1};
function scatter(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Men’s Suicide Rates Are Higher Than Women’s In All 99 Countries Measured',compact?null:'Suicide deaths per 100,000 people, men vs. women, latest year since 2015. Each dot is a country.');
 var W=narrow?400:760,H=narrow?420:520,L=narrow?40:56,B=narrow?40:46,T0=10,R=narrow?16:24;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var X=function(v){return L+v/14*(W-L-R);},Y=function(v){return H-B-v/42*(H-B-T0);};
 [0,10,20,30,40].forEach(function(v){svg.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:FAINT}));T(svg,L-8,Y(v)+4,v,{a:'end',s:12,w:'bold',f:BLACK});});
 [0,2,4,6,8,10,12,14].forEach(function(v){if(narrow&&v%4)return;svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:H-B,y2:H-B+5,stroke:BLACK,'stroke-width':2}));T(svg,X(v),H-B+19,v,{a:'middle',s:12,w:'bold',f:BLACK});});
 svg.appendChild(el('line',{x1:L,x2:L,y1:T0,y2:H-B,stroke:BLACK,'stroke-width':2}));svg.appendChild(el('line',{x1:L,x2:W-R,y1:H-B,y2:H-B,stroke:BLACK,'stroke-width':2}));
 T(svg,(L+W-R)/2,H-4,'WOMEN, DEATHS PER 100,000',{a:'middle',s:12,w:'bold',f:BLACK});
 var yl=T(svg,14,(T0+H-B)/2,'MEN, DEATHS PER 100,000',{a:'middle',s:12,w:'bold',f:BLACK});yl.setAttribute('transform','rotate(-90 14 '+((T0+H-B)/2)+')');
 [[1,'Equal rates'],[2,narrow?'2×':'Men 2× women'],[4,narrow?'4×':'Men 4× women']].forEach(function(r){var x2=Math.min(14,42/r[0]);svg.appendChild(el('line',{x1:X(0),y1:Y(0),x2:X(x2),y2:Y(x2*r[0]),stroke:r[0]==1?INK:DGRAY,'stroke-width':r[0]==1?1.8:1.2,'stroke-dasharray':r[0]==1?'6 4':'2 4'}));
  var lx=r[0]==1?13.6:r[0]==2?13.6:7.6;T(svg,X(lx)-4,Y(lx*r[0])-6,r[1],{a:'end',s:12,w:'bold',f:r[0]==1?INK:MUTED});});
 var dots=[];
 D.forEach(function(d){var us=d[0]=='United States';var c=el('circle',{cx:X(d[3]),cy:Y(d[2]),r:us?7:5,fill:us?GREEN:LGREEN,stroke:us?'#fff':GREEN,'stroke-width':us?1.5:0.8,opacity:0});
  var tt=el('title',{},d[0]+' ('+d[1]+'): men '+d[2]+', women '+d[3]+' per 100,000 ('+(d[2]/d[3]).toFixed(1)+'×)');c.appendChild(tt);svg.appendChild(c);dots.push(c);
  if(LAB[d[0]]&&!(narrow&&(d[0]=='Tajikistan'||d[0]=='Mongolia'))){var right=d[0]!='South Korea'&&d[0]!='Guyana';var t=T(svg,X(d[3])+(right?9:-9),Y(d[2])+4,d[0],{a:right?'start':'end',s:us?14:12.5,w:'bold',f:us?GREEN:INK});dots.push(t);t.setAttribute('opacity',0);}});
 function go(){dots.forEach(function(c,i){c.style.transition='opacity .3s ease '+(i*0.008)+'s';c.setAttribute('opacity',1);});}
 if(compact)go();else seen(svg,go);
 if(compact)return;
 /* interactive: hover or tap anywhere near a dot, or search for a country */
 var pts=[];[].forEach.call(svg.querySelectorAll('circle'),function(c){var t=c.querySelector('title');if(t){pts.push({c:c,name:t.textContent.split(' (')[0],x:+c.getAttribute('cx'),y:+c.getAttribute('cy'),r:+c.getAttribute('r')});t.remove();}});
 D.forEach(function(d,i){pts[i].d=d;});
 var ring=el('circle',{r:11,fill:'none',stroke:INK,'stroke-width':2.5,opacity:0,'pointer-events':'none'});svg.appendChild(ring);
 var tip=document.createElement('div');tip.style.cssText='position:absolute;pointer-events:none;background:#fff;border:1.5px solid '+INK+';padding:7px 10px;font:15px '+SERIF+';line-height:1.35;color:'+INK+';box-shadow:0 2px 8px rgba(0,0,0,.12);opacity:0;transition:opacity .15s;white-space:nowrap;z-index:5';box.appendChild(tip);
 var wrap=document.createElement('div');wrap.style.cssText='display:flex;justify-content:center;margin:0 0 .6em';
 var inp=document.createElement('input');inp.type='search';inp.placeholder='Find a country';inp.setAttribute('list','nid-sui-list');inp.setAttribute('aria-label','Find a country');
 inp.style.cssText='font:16px '+SERIF+';padding:7px 12px;border:1.5px solid '+GRAY+';border-radius:20px;width:min(280px,90%);outline:none';
 var dl=document.createElement('datalist');dl.id='nid-sui-list';D.slice().sort(function(a,b){return a[0]<b[0]?-1:1;}).forEach(function(d){var o=document.createElement('option');o.value=d[0];dl.appendChild(o);});
 wrap.appendChild(inp);wrap.appendChild(dl);box.insertBefore(wrap,svg);
 function show(p){if(!p){ring.setAttribute('opacity',0);tip.style.opacity=0;return;}var d=p.d;
  ring.setAttribute('cx',p.x);ring.setAttribute('cy',p.y);ring.setAttribute('opacity',1);
  tip.innerHTML='<b>'+d[0]+'</b> ('+d[1]+')<br>Men: <b>'+d[2].toFixed(1)+'</b> per 100,000<br>Women: <b>'+d[3].toFixed(1)+'</b> per 100,000<br>Men’s rate is <b style="color:'+GREEN+'">'+(d[2]/d[3]).toFixed(1)+'×</b> women’s';
  var sb=svg.getBoundingClientRect(),bb=box.getBoundingClientRect(),k=sb.width/W;var px=sb.left-bb.left+p.x*k,py=sb.top-bb.top+p.y*k;
  tip.style.opacity=1;var tw=tip.offsetWidth,th=tip.offsetHeight;var lx=px+14;if(lx+tw>bb.width)lx=px-14-tw;var ty=py-th-12;if(ty<0)ty=py+14;tip.style.left=Math.max(0,lx)+'px';tip.style.top=ty+'px';}
 function near(ev){var e=ev.touches?ev.touches[0]:ev;var pt=svg.createSVGPoint();pt.x=e.clientX;pt.y=e.clientY;var q=pt.matrixTransform(svg.getScreenCTM().inverse());var best=null,bd=22*22;
  pts.forEach(function(p){var dx=p.x-q.x,dy=p.y-q.y,dd=dx*dx+dy*dy;if(dd<bd){bd=dd;best=p;}});return best;}
 svg.addEventListener('mousemove',function(e){show(near(e));});var touched=false;svg.addEventListener('touchstart',function(){touched=true;},{passive:true});svg.addEventListener('mouseleave',function(){if(!inp.value&&!touched)show(null);});
 svg.addEventListener('click',function(e){show(near(e));});
 inp.addEventListener('input',function(){var v=inp.value.trim().toLowerCase();if(!v){show(null);return;}var m=pts.filter(function(p){return p.name.toLowerCase()===v;})[0]||pts.filter(function(p){return p.name.toLowerCase().indexOf(v)===0;})[0];show(m||null);});
 src(box,'Dots above the dashed line are countries where men’s rate is higher; all 99 are. Hover, tap or search to see any country. '+SRC);
}
function trend(box){
 var narrow=box.clientWidth<520;
 frame(box,'The U.S. Rate For Men Has Risen Since 2000 While Japan’s Has Fallen','Suicide deaths per 100,000 people, 1990 to latest year');
 var W=narrow?400:760,cols=narrow?1:3,pw=W/cols,ph=narrow?170:240,H=narrow?3*ph+10:ph+30;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var paths=[];
 TR.forEach(function(s,i){var ox=narrow?0:i*pw,oy=narrow?i*ph:0,L=ox+34,R=ox+pw-(narrow?60:48),T0=oy+30,B=oy+ph-26;
  var X=function(k){return L+k/33*(R-L);},Y=function(v){return B-v/40*(B-T0);};
  T(svg,ox+34,oy+16,s[0],{s:16,w:'bold',f:INK});
  [0,20,40].forEach(function(v){svg.appendChild(el('line',{x1:L,x2:R,y1:Y(v),y2:Y(v),stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));T(svg,L-6,Y(v)+4,v,{a:'end',s:11,w:'bold',f:BLACK});});
  svg.appendChild(el('line',{x1:L,x2:L,y1:T0,y2:B,stroke:BLACK,'stroke-width':2}));
  [[0,'1990'],[s[1].length-1,(1990+s[1].length-1)+'']].forEach(function(p){T(svg,X(p[0]),B+16,p[1],{a:'middle',s:11,w:'bold',f:BLACK});});
  [[s[1],INK,'Men'],[s[2],GREEN,'Women']].forEach(function(q){var d=q[0].map(function(v,k){return (k?'L':'M')+X(k).toFixed(1)+' '+Y(v).toFixed(1);}).join('');var p=el('path',{d:d,fill:'none',stroke:q[1],'stroke-width':3});svg.appendChild(p);paths.push(p);
   var lv=q[0][q[0].length-1];T(svg,X(q[0].length-1)+5,Y(lv)+4,lv.toFixed(1)+(narrow?' '+q[2].toLowerCase():''),{s:12.5,w:'bold',f:q[1]});});});
 seen(svg,function(){paths.forEach(function(p){var L2=p.getTotalLength();p.style.strokeDasharray=L2;p.style.strokeDashoffset=L2;p.getBoundingClientRect();p.style.transition='stroke-dashoffset 1.4s ease';p.style.strokeDashoffset=0;});});
 src(box,'Dark lines are men, green lines women. '+SRC);
}
function ratio(box){
 var narrow=box.clientWidth<520;
 frame(box,'Men’s Rates Range From 1.5 To 7.7 Times Women’s','Men’s suicide rate divided by women’s, 99 countries. Each dot is a country.');
 var W=narrow?400:760,L=20,R=20,H=narrow?190:170,base=narrow?140:120;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var X=function(v){return L+(v-1)/7*(W-L-R);};
 svg.appendChild(el('line',{x1:L,x2:W-R,y1:base,y2:base,stroke:BLACK,'stroke-width':2}));
 [1,2,3,4,5,6,7,8].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:base,y2:base+5,stroke:BLACK,'stroke-width':2}));T(svg,X(v),base+20,v+'×',{a:'middle',s:12,w:'bold',f:BLACK});});
 var bins={},dots=[];var srt=D.slice().sort(function(a,b){return a[2]/a[3]-b[2]/b[3];});
 srt.forEach(function(d){var r=d[2]/d[3],bx=Math.round((X(r)-L)/(narrow?8:9));bins[bx]=(bins[bx]||0)+1;var cy=base-8-(bins[bx]-1)*(narrow?8:9);var us=d[0]=='United States';
  var c=el('circle',{cx:X(r),cy:cy,r:us?5.5:4,fill:us?GREEN:LGREEN,stroke:us?'#fff':GREEN,'stroke-width':.8,opacity:0});c.appendChild(el('title',{},d[0]+': '+r.toFixed(1)+'×'));svg.appendChild(c);dots.push(c);
  if(us||d[0]=='Moldova'||d[0]=='South Korea'){var hi=us||d[0]=='South Korea';var t=T(svg,X(r),hi?base-84:cy-12,d[0]+' '+r.toFixed(1)+'×',{a:d[0]=='Moldova'?'end':'middle',s:12.5,w:'bold',f:us?GREEN:INK});if(hi)svg.appendChild(el('line',{x1:X(r),x2:X(r),y1:base-80,y2:cy-6,stroke:us?GREEN:INK,'stroke-width':1}));}});
 T(svg,X(3.57),base+40,'Median: 3.6×',{a:'middle',s:12,w:'bold',f:MUTED});
 seen(svg,function(){dots.forEach(function(c,i){c.style.transition='opacity .25s ease '+(i*0.01)+'s';c.setAttribute('opacity',1);});});
 src(box,SRC);
}
function boot(){var m={'nid-sui-scatter':function(b){scatter(b,false);},'nid-sui-home':function(b){scatter(b,true);},'nid-sui-trend':trend,'nid-sui-ratio':ratio};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
