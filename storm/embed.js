/* The News in Data: Southern California storm, Dec. 1, 2026. Live data from NWS (api.weather.gov) and USGS (waterservices.usgs.gov).
   Mounts: #nid-sm-gauge, #nid-sm-stations, #nid-sm-river, #nid-sm-home */
(function(){
if(window.__nidSm)return;window.__nidSm=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',RULE='#dce5e0',FAINT='#eef3f0',WATER='#2f7fb5',WLIGHT='#cfe4f2',WDARK='#1d5a85';
var SERIF='"Times New Roman",Times,serif';
var START='2026-12-01T06:00:00Z'; /* 10 p.m. PT Monday, Nov. 30 */
var GAL_PER_INCH=70.52e9; /* 1 inch over L.A. County's 4,057.88 sq mi of land */
var LADWP_YR=146e9, POOL=660430;
var STATIONS=[['KLAX','LAX','LA'],['KSMO','Santa Monica','LA'],['KHHR','Hawthorne','LA'],['KLGB','Long Beach','LA'],['KBUR','Burbank','LA'],['KVNY','Van Nuys','LA'],['KCMA','Camarillo','VEN'],['KOXR','Oxnard','VEN'],['KSBA','Santa Barbara','SB'],['KSNA','Santa Ana','OC'],['KFUL','Fullerton','OC'],['KONT','Ontario','IE'],['KSAN','San Diego','SD']];
var RIVERS=[['11092450','Los Angeles River at Sepulveda Dam'],['11098000','Arroyo Seco near Pasadena']];
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-sm-css'))return;var s=document.createElement('style');s.id='nid-sm-css';
 s.textContent='.nid-sm{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-sm .sm-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-sm .sm-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .6em;line-height:1.35}.nid-sm svg{width:100%;height:auto;display:block;overflow:visible}.nid-sm .sm-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}.nid-sm .sm-live{display:flex;justify-content:center;align-items:center;gap:.45em;font:13px '+SERIF+';color:'+MUTED+';margin:0 0 .6em}.nid-sm .sm-dot{width:9px;height:9px;border-radius:50%;background:#c0392b;display:inline-block;animation:nidsmp 1.6s infinite}@keyframes nidsmp{0%{opacity:1}50%{opacity:.25}100%{opacity:1}}.nid-sm .sm-alert{display:flex;flex-wrap:wrap;gap:.5em;justify-content:center;margin:.2em 0 .9em}.nid-sm .sm-alert span{border:1px solid '+RULE+';border-radius:999px;padding:.25em .8em;font:14px '+SERIF+';background:#fff}.nid-sm .sm-alert b{color:#b03a2e}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-sm');var h=document.createElement('p');h.className='sm-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='sm-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function live(box,txt){var p=document.createElement('div');p.className='sm-live';p.innerHTML='<i class="sm-dot"></i><span>'+txt+'</span>';hard(p,'13px');box.appendChild(p);return p.querySelector('span');}
function src(box,html){var p=document.createElement('p');p.className='sm-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function clock(d){try{return d.toLocaleTimeString('en-US',{hour:'numeric',minute:'2-digit',timeZone:'America/Los_Angeles'}).replace('AM','a.m.').replace('PM','p.m.')+' PT';}catch(e){return d.toISOString().slice(11,16)+' UTC';}}
function cache(key,ms,fn){try{var c=JSON.parse(sessionStorage.getItem(key)||'null');if(c&&Date.now()-c.t<ms)return Promise.resolve(c.v);}catch(e){}
 return fn().then(function(v){try{sessionStorage.setItem(key,JSON.stringify({t:Date.now(),v:v}));}catch(e){}return v;});}

/* ---- live data ---- */
function stationTotal(id){return fetch('https://api.weather.gov/stations/'+id+'/observations?start='+START).then(function(r){return r.json();}).then(function(j){
  var by={},last=null;(j.features||[]).forEach(function(f){var p=f.properties,v=p.precipitationLastHour&&p.precipitationLastHour.value;var t=Date.parse(p.timestamp);if(!last||t>last)last=t;if(v==null)return;var key=Math.ceil((t/60000-53)/60);if(by[key]==null||v>by[key])by[key]=v;});
  var mm=0;for(var k in by)mm+=by[k];return {id:id,inches:mm/25.4,last:last};}).catch(function(){return {id:id,inches:null,last:null};});}
function rain(){return cache('nid-sm-rain-v1',5*60000,function(){return Promise.all(STATIONS.map(function(s){return stationTotal(s[0]);}));});}
function rivers(){return cache('nid-sm-river-v1',10*60000,function(){return fetch('https://waterservices.usgs.gov/nwis/iv/?format=json&sites='+RIVERS.map(function(r){return r[0];}).join(',')+'&parameterCd=00060&period=P3D').then(function(r){return r.json();}).then(function(j){
  var out={};j.value.timeSeries.forEach(function(t){out[t.sourceInfo.siteCode[0].value]=t.values[0].value.filter(function(v,i,a){return i%2==0||i==a.length-1;}).map(function(v){return [Date.parse(v.dateTime),+v.value];});});return out;});});}
function alerts(){return cache('nid-sm-alerts-v1',5*60000,function(){return fetch('https://api.weather.gov/alerts/active?area=CA').then(function(r){return r.json();}).then(function(j){
  var c={ffw:0,ffe:0,fa:0,fw:0};(j.features||[]).forEach(function(f){var e=f.properties.event;if(e=='Flash Flood Warning'){c.ffw++;if(/EMERGENCY/i.test((f.properties.parameters&&f.properties.parameters.flashFloodDamageThreat||[]).join(' '))||/emergency/i.test(f.properties.headline||''))c.ffe++;}else if(e=='Flood Advisory')c.fa++;else if(e=='Flood Watch')c.fw++;});return c;});});}
function laAvg(rs){var v=rs.filter(function(r,i){return STATIONS[i][2]=='LA'&&r.inches!=null;});if(!v.length)return null;return v.reduce(function(a,r){return a+r.inches;},0)/v.length;}
function lastTime(rs){var t=0;rs.forEach(function(r){if(r.last&&r.last>t)t=r.last;});return t?new Date(t):new Date();}

/* ---- 1. the gauge: forecast vs. what has fallen ---- */
function gauge(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'This Storm Could Drop Up To 3 Years Of L.A.’s Tap Water On The County',compact?null:'Rain on L.A. County’s 4,058 square miles of land, compared with what the city’s taps use in a year');
 var lv=live(box,'Loading rain gauges…');
 var W=narrow?400:760,L=narrow?12:20,R=narrow?12:20,MAX=6.5;
 var X=function(v){return L+v/MAX*(W-L-R);};
 var by=36,bh=narrow?52:70,ty=by+bh,yb=ty+(compact?30:50),yh=narrow?26:30,H=compact?ty+40:yb+yh+(narrow?34:30);
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var defs=el('defs');defs.innerHTML='<pattern id="nid-sm-hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#e6f1f9"/><line x1="0" y1="0" x2="0" y2="8" stroke="#bcd8ec" stroke-width="3.5"/></pattern><clipPath id="nid-sm-bar"><rect x="'+X(0)+'" y="'+by+'" width="'+(X(MAX)-X(0))+'" height="'+bh+'" rx="10"/></clipPath><linearGradient id="nid-sm-wg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3b8fc7"/><stop offset="1" stop-color="'+WDARK+'"/></linearGradient>';svg.appendChild(defs);
 var g=el('g');svg.appendChild(g);
 g.appendChild(el('rect',{x:X(0),y:by,width:X(MAX)-X(0),height:bh,rx:10,fill:'#f4f7f6'}));
 var cg=el('g',{'clip-path':'url(#nid-sm-bar)'});g.appendChild(cg);
 cg.appendChild(el('rect',{x:X(3),y:by,width:X(6)-X(3),height:bh,fill:'url(#nid-sm-hatch)'}));
 var water=el('rect',{x:X(0),y:by,width:0,height:bh,fill:'url(#nid-sm-wg)'});cg.appendChild(water);
 for(var i=1;i<=6;i++)cg.appendChild(el('line',{x1:X(i),x2:X(i),y1:by,y2:by+bh,stroke:'#fff','stroke-width':1.5}));
 g.appendChild(el('rect',{x:X(0),y:by,width:X(MAX)-X(0),height:bh,rx:10,fill:'none',stroke:INK,'stroke-width':1.6}));
 for(var i=0;i<=6;i++){var x=X(i);T(g,x,ty+17,i?(i+(i==1?' inch':' in.')):'0',{a:i?'middle':'start',s:narrow?11.5:13,w:'bold'});
  if(!compact&&i&&(!narrow||i%3==0))T(g,x,ty+32,Math.round(i*GAL_PER_INCH/1e9)+' billion gal.',{a:i==6&&narrow?'end':'middle',s:narrow?10.5:11.5,f:MUTED});}
 g.appendChild(el('path',{d:'M'+X(3)+','+(by-4)+'V'+(by-10)+'H'+X(6)+'V'+(by-4),fill:'none',stroke:WDARK,'stroke-width':1.5}));
 T(g,(X(3)+X(6))/2,by-15,narrow?'Forecast: 3 to 6 inches':'Forecast for most of L.A. County: 3 to 6 inches',{a:'middle',s:narrow?12:13.5,w:'bold',f:WDARK});
 if(!compact){var yr=LADWP_YR/GAL_PER_INCH;for(var k=0;k<3;k++){var x0=X(k*yr),x1=X(Math.min((k+1)*yr,MAX));
   g.appendChild(el('rect',{x:x0+1,y:yb,width:x1-x0-2,height:yh,rx:4,fill:k%2?'#dbe9df':'#c6dfcf'}));
   var full=(k+1)*yr<=MAX;T(g,(x0+x1)/2,yb+yh/2+5,'Year '+(k+1)+(narrow||k?'':' of L.A. tap water'),{a:'middle',s:narrow?12:13.5,w:'bold',f:'#0b4f37'});}
  T(g,X(0),yb+yh+18,narrow?'Each block: a year of L.A. tap water, 146 billion gallons':'Each green block is one year of water deliveries in Los Angeles, about 146 billion gallons, or '+yr.toFixed(1)+' inches across the county',{s:narrow?10.5:12,f:MUTED});}
 var mk=el('g',{opacity:0});g.appendChild(mk);var mline=el('line',{x1:0,x2:0,y1:by-3,y2:by+bh+3,stroke:INK,'stroke-width':2.2});mk.appendChild(mline);
 var mt=T(mk,0,by+bh/2+6,'',{a:'start',s:narrow?14:17,w:'bold',f:'#fff'});
 rain().then(function(rs){var a=laAvg(rs);if(a==null){lv.textContent='Live gauges unavailable right now';return;}
  var x=X(Math.min(a,MAX));water.style.transition='width 1.8s ease';requestAnimationFrame(function(){water.setAttribute('width',Math.max(0,x-X(0)));});
  var gal=a*GAL_PER_INCH,mo=gal/LADWP_YR*12;
  mt.textContent=a.toFixed(2)+' in. so far';var inside=x-X(0)>(narrow?130:170);
  if(inside){mt.setAttribute('x',x-10);mt.setAttribute('text-anchor','end');}else{mt.setAttribute('x',x+10);mt.setAttribute('fill',WDARK);}
  mline.setAttribute('x1',x);mline.setAttribute('x2',x);setTimeout(function(){mk.style.transition='opacity .6s';mk.setAttribute('opacity',1);},1500);
  lv.textContent='Live: '+a.toFixed(2)+' in. so far, about '+Math.round(gal/1e9)+' billion gallons or '+(mo<12?mo.toFixed(1)+' months':(mo/12).toFixed(1)+' years')+' of L.A. tap water · updated '+clock(lastTime(rs));});
 if(!compact)src(box,'Forecast: National Weather Service, Los Angeles; south-facing foothills could get 6 to 12 inches. Gallons: rainfall depth times 4,057.88 square miles of land (Census Bureau). Tap water: LADWP delivers about 146 billion gallons a year. Live rain: average of NWS observations at LAX, Santa Monica, Hawthorne, Long Beach, Burbank and Van Nuys since 10 p.m. Monday, provisional.');
}

/* ---- 2. rain so far at each gauge ---- */
function stations(box){
 var narrow=box.clientWidth<520;
 frame(box,'How Much Rain Has Fallen So Far','Inches since 10 p.m. Monday at airport weather stations across Southern California, updated every few minutes');
 var lv=live(box,'Loading…');var al=document.createElement('div');al.className='sm-alert';box.appendChild(al);
 var W=narrow?400:760,row=narrow?28:30,top=8,H=top+STATIONS.length*row+30,L=narrow?120:160,R=narrow?56:70;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 rain().then(function(rs){
  var data=rs.map(function(r,i){return {n:STATIONS[i][1],c:STATIONS[i][2],v:r.inches};}).filter(function(d){return d.v!=null;}).sort(function(a,b){return b.v-a.v;});
  var mx=Math.max(3,Math.ceil(Math.max.apply(null,data.map(function(d){return d.v;}))));var X=function(v){return L+v/mx*(W-L-R);};
  for(var t=0;t<=mx;t++){svg.appendChild(el('line',{x1:X(t),x2:X(t),y1:top,y2:top+data.length*row,stroke:t?FAINT:INK,'stroke-width':t?1:2}));T(svg,X(t),top+data.length*row+18,t+(t==1?' inch':t?'':''),{a:'middle',s:12,w:'bold'});}
  var CN={LA:'L.A. Co.',VEN:'Ventura Co.',SB:'Santa Barbara Co.',OC:'Orange Co.',IE:'San Bernardino Co.',SD:'San Diego Co.'};
  data.forEach(function(d,i){var y=top+i*row;T(svg,L-10,y+row/2+1,d.n,{a:'end',s:narrow?13:14,w:'bold'});if(!narrow)T(svg,L-10,y+row/2+13,CN[d.c],{a:'end',s:10.5,f:MUTED});
   var b=el('rect',{x:L,y:y+5,width:0,height:row-10,rx:3,fill:d.c=='LA'?WATER:WLIGHT});svg.appendChild(b);
   var tl=T(svg,L+4,y+row/2+5,d.v.toFixed(2),{s:13,w:'bold',f:WDARK});
   setTimeout(function(){b.style.transition='width 1.2s ease';b.setAttribute('width',Math.max(1,X(d.v)-L));tl.setAttribute('x',X(d.v)+6);},60*i);});
  svg.setAttribute('viewBox','0 0 '+W+' '+(top+data.length*row+30));
  lv.textContent='Live · updated '+clock(lastTime(rs))+' · dark bars are L.A. County';});
 alerts().then(function(c){al.innerHTML='<span><b>'+c.ffw+'</b> flash flood warning'+(c.ffw==1?'':'s')+' in effect in California</span><span><b>'+c.fa+'</b> flood advisor'+(c.fa==1?'y':'ies')+'</span><span><b>'+c.fw+'</b> flood watch'+(c.fw==1?'':'es')+'</span>';[].forEach.call(al.querySelectorAll('span'),function(s){hard(s,'14px');});}).catch(function(){al.textContent='';});
 src(box,'Source: National Weather Service observations via <a href="https://api.weather.gov">api.weather.gov</a>, summed from hourly reports; provisional and can differ from official storm totals. Alerts: active NWS alerts for California.');
}

/* ---- 3. the river ---- */
function river(box){
 var narrow=box.clientWidth<520;
 frame(box,'The Los Angeles River Right Now, In Olympic Pools','Flow at Sepulveda Dam in the San Fernando Valley over the past three days, cubic feet per second');
 var lv=live(box,'Loading USGS river gauges…');
 var W=narrow?400:760,H=narrow?300:320,L=narrow?44:56,R=narrow?12:20,top=26,bot=H-30;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 rivers().then(function(d){var s=d[RIVERS[0][0]];if(!s||!s.length){lv.textContent='River gauge unavailable right now';return;}
  var t0=s[0][0],t1=s[s.length-1][0],mx=Math.max(1000,Math.max.apply(null,s.map(function(p){return p[1];})));var step=mx>20000?10000:mx>8000?4000:mx>4000?2000:1000;mx=Math.ceil(mx/step)*step;
  var X=function(t){return L+(t-t0)/(t1-t0)*(W-L-R);},Y=function(v){return top+(mx-v)/mx*(bot-top);};
  for(var v=0;v<=mx;v+=step){svg.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:v?FAINT:INK,'stroke-width':v?1:2}));T(svg,L-6,Y(v)+4,v.toLocaleString(),{a:'end',s:11.5,f:v?MUTED:INK,w:v?'normal':'bold'});}
  var day=new Date(t0);day.setUTCHours(8,0,0,0);for(var t=day.getTime();t<=t1;t+=86400000){if(t<t0)continue;svg.appendChild(el('line',{x1:X(t),x2:X(t),y1:bot,y2:bot+5,stroke:INK}));T(svg,X(t),bot+18,new Date(t).toLocaleDateString('en-US',{month:'short',day:'numeric',timeZone:'America/Los_Angeles'}),{a:'middle',s:12,w:'bold'});}
  var dA='M'+X(t0)+','+Y(0)+s.map(function(p){return 'L'+X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1);}).join('')+'L'+X(t1)+','+Y(0)+'Z';
  svg.appendChild(el('path',{d:dA,fill:WLIGHT}));svg.appendChild(el('path',{d:s.map(function(p,i){return (i?'L':'M')+X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1);}).join(''),fill:'none',stroke:WATER,'stroke-width':2.4}));
  var last=s[s.length-1],pk=s.reduce(function(m,p){return p[1]>m[1]?p:m;},s[0]);var pools=function(c){return c*3600*7.48052/POOL;};
  svg.appendChild(el('circle',{cx:X(last[0]),cy:Y(last[1]),r:5,fill:WDARK}));
  T(svg,X(last[0])-10,Math.min(bot-8,Y(last[1])+22),last[1].toLocaleString()+' cu. ft./sec. ≈ '+Math.round(pools(last[1])).toLocaleString()+' Olympic pools an hour',{a:'end',s:narrow?11.5:13.5,w:'bold',f:WDARK});
  if(pk[0]!=last[0]&&pk[1]>last[1]*1.05){svg.appendChild(el('circle',{cx:X(pk[0]),cy:Y(pk[1]),r:4,fill:WATER}));T(svg,X(pk[0]),Y(pk[1])-10,'Peak '+pk[1].toLocaleString(),{a:'middle',s:12,f:WDARK,w:'bold'});}
  var a2=d[RIVERS[1][0]];lv.textContent='Live · USGS reading at '+clock(new Date(last[0]))+(a2&&a2.length?' · Arroyo Seco near Pasadena: '+a2[a2.length-1][1].toLocaleString()+' cu. ft./sec.':'');});
 src(box,'Source: U.S. Geological Survey gauges 11092450 (Los Angeles River at Sepulveda Dam) and 11098000 (Arroyo Seco near Pasadena), <a href="https://waterservices.usgs.gov">waterservices.usgs.gov</a>; provisional data. An Olympic pool holds about 660,000 gallons.');
}

function stats(){var a=document.getElementById('nid-sm-sofar'),f=document.getElementById('nid-sm-ffw');
 if(a)rain().then(function(rs){var v=laAvg(rs);if(v!=null)a.textContent=v.toFixed(2)+' in.';});
 if(f)alerts().then(function(c){f.textContent=String(c.ffw);});}
function boot(){var m={'nid-sm-gauge':function(b){gauge(b,false);},'nid-sm-home':function(b){gauge(b,true);},'nid-sm-stations':stations,'nid-sm-river':river};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});stats();}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
/* refresh live charts every 10 minutes while the page is open */
setInterval(function(){try{['nid-sm-rain-v1','nid-sm-river-v1','nid-sm-alerts-v1'].forEach(function(k){sessionStorage.removeItem(k);});}catch(e){}['nid-sm-gauge','nid-sm-home','nid-sm-stations','nid-sm-river'].forEach(function(id){var b=document.getElementById(id);if(b){b.dataset.done='';}});boot();},10*60000);
})();
