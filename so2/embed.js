/* The News in Data: sulfur dioxide emissions, CEDS via Our World in Data (Dec. 1, 2026). Mounts: #nid-so-peaks, #nid-so-six, #nid-so-cross, #nid-so-home */
(function(){
if(window.__nidSo)return;window.__nidSo=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',RULE='#dce5e0',FAINT='#eef3f0',GRAY='#9aaba3',SLATE='#3d5a80',ORANGE='#b5651d';
var SERIF='"Times New Roman",Times,serif';
/* thousand metric tons, CEDS (Hoesly et al. 2024) via Our World in Data; [first year, values to 2022] */
var D={"US":[1900,[7862,8609,9150,10679,10685,11993,12719,14540,12756,14329,15521,15047,15870,16578,14806,15231,17305,18824,19394,15822,17909,13742,13907,18590,16669,16833,18552,18091,18077,19517,17152,14104,11306,12284,13333,14075,16395,17119,13740,15487,17543,19524,21162,21513,22389,20989,19594,22361,22775,17474,18458,19264,18495,18845,17655,19778,20743,20232,19342,19203,20748,21308,21976,22763,23681,24886,26231,25362,27032,28341,29470,28560,29394,31142,29158,27304,28610,28823,27064,27127,25882,24571,22867,22113,23119,22789,22346,22561,23109,23103,22986,22404,22120,21565,21106,18723,18391,18551,18566,17383,16517,15653,14587,14805,14509,14582,12791,12062,10376,8338,7458,6911,5576,5242,4858,3790,3303,3161,2947,2663,1830,2033,2002]],"EU":[1900,[6561,6643,6514,6864,7004,7283,7628,8372,8640,8604,8712,9042,9719,10406,9046,8419,8947,8937,8537,6372,7831,8220,8491,7206,8854,9047,8961,9945,10322,11234,9943,8894,8043,8114,8839,9421,9831,11234,11740,12067,13161,13239,13680,14018,12302,6415,7956,9038,9920,11201,11710,12977,13597,14214,15039,16162,17153,17853,18172,18809,20802,22025,23701,25122,27257,27293,27165,27127,28161,29637,30999,31254,32420,33733,33080,32509,34799,33549,34134,34939,35484,33943,32841,30990,29919,29559,28976,28603,27451,26788,23082,20904,18826,18328,17338,15919,15173,14310,13145,11843,10996,10669,10308,10092,9905,9665,9558,9226,7556,6420,5926,6047,5199,4583,4316,4073,3848,3879,3812,3517,1932,2015,2087]],"CN":[1950,[1044,1281,1532,1569,1822,2082,2316,2725,5378,7131,7660,5548,4487,4411,4361,4642,4997,4228,4498,5337,6865,7553,7926,8085,8054,9355,9450,10871,12053,12303,11668,11756,12292,12903,14079,14533,15216,16234,17355,17503,17721,18157,18770,19810,20696,22364,21884,21652,21352,20393,20988,21860,23236,27026,31872,37033,38107,37677,35589,33377,30737,31925,31197,28252,23278,19736,16247,13367,12396,11482,10416,10328,10382]],"IN":[1950,[460,473,484,482,505,544,560,613,634,664,712,760,833,893,892,973,1031,1025,1154,1184,1224,1283,1345,1385,1458,1504,1568,1600,1562,1710,1818,1915,1997,2119,2301,2369,2500,2679,2833,2998,2976,3161,3328,3445,3606,3803,3938,4091,4224,4501,4508,4672,4865,5099,5357,5742,6496,6979,7258,7580,7957,8021,8493,8772,9693,9995,10175,10821,10889,10547,9650,10794,11285]],"ID":[1950,[72,68,84,83,90,118,122,123,122,130,116,139,122,122,120,128,122,126,136,160,164,176,198,225,231,230,220,265,273,297,329,346,365,369,390,454,527,560,595,626,705,739,760,823,834,949,920,1044,1071,1200,1266,1378,1406,1470,1561,1680,1687,1725,1836,1870,2036,2387,2566,2505,2695,2743,2711,2811,3017,3229,3212,3239,3817]],"UK":[1960,[5554,5560,5780,5920,5859,6018,5891,5861,5801,6057,6323,6278,5789,5914,5506,5060,4927,4979,4970,5249,4667,4246,4054,3736,3587,3604,3737,3708,3653,3546,3609,3547,3458,3141,2833,2563,2188,1808,1796,1368,1295,1219,1090,1073,927,824,801,725,657,557,553,542,556,482,394,313,247,225,223,197,144,140,140]],"WO":[1950,[56139,59797,61524,62541,64218,70006,74861,77293,79369,83218,88252,89437,92294,95480,100436,103309,106137,106799,111811,116486,124130,124511,127945,134238,132412,130736,136609,137498,138321,141004,140288,135795,132663,130620,131849,132363,131558,134190,135298,134940,135487,132929,128397,126380,123285,120812,117480,117210,113980,108479,107801,108487,107365,111728,117096,122965,123619,122383,118846,109400,105691,109038,105988,101403,96665,91237,87833,84855,83259,81435,69563,72360,73467]]};
function S(k){var o=D[k],a=[];for(var i=0;i<o[1].length;i++)a.push([o[0]+i,o[1][i]/1000]);return a;}
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-so-css'))return;var s=document.createElement('style');s.id='nid-so-css';
 s.textContent='.nid-so{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-so .so-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-so .so-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .8em;line-height:1.35}.nid-so svg{width:100%;height:auto;display:block;overflow:visible}.nid-so .so-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}.nid-so .so-tip{position:absolute;pointer-events:none;background:#fff;border:1px solid '+RULE+';border-radius:8px;padding:6px 10px;font:14px '+SERIF+';box-shadow:0 2px 8px rgba(0,0,0,.08);display:none;white-space:nowrap;z-index:5}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-so');var h=document.createElement('p');h.className='so-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='so-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box){var p=document.createElement('p');p.className='so-src';p.innerHTML='Source: Community Emissions Data System (Hoesly et al. 2024) via <a href="https://ourworldindata.org/grapher/air-pollution?pollutant=so2&sector=all_sectors">Our World in Data</a>. EU is today’s 27 members.';hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.25});io.observe(node);}else fn();}
function path(a,X,Y){return a.map(function(p,i){return (i?'L':'M')+X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1);}).join('');}
function draw(p){var L=p.getTotalLength();p.style.strokeDasharray=L;p.style.strokeDashoffset=L;p.getBoundingClientRect();p.style.transition='stroke-dashoffset 2.2s ease';p.style.strokeDashoffset=0;}
function tipper(box,svg,W,X0,X1,y0,y1,fn){var tp=document.createElement('div');tp.className='so-tip';box.appendChild(tp);
 svg.addEventListener('mousemove',function(e){var r=svg.getBoundingClientRect(),x=(e.clientX-r.left)*W/r.width,yr=Math.round(y0+(x-X0)/(X1-X0)*(y1-y0));if(yr<y0||yr>y1){tp.style.display='none';return;}tp.innerHTML=fn(yr);tp.style.display='block';var bx=box.getBoundingClientRect();tp.style.left=Math.min(e.clientX-bx.left+12,bx.width-200)+'px';tp.style.top=(e.clientY-bx.top-50)+'px';});
 svg.addEventListener('mouseleave',function(){tp.style.display='none';});}
function val(k,y){var o=D[k],i=y-o[0];return i>=0&&i<o[1].length?o[1][i]/1000:null;}
function f1(v){return v.toFixed(1);}

function peaks(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'The U.S. And EU Have Cut Sulfur Dioxide Emissions 94% Since Their Peaks',compact?null:'Sulfur dioxide emissions, million metric tons a year, 1900-2022');
 var W=narrow?400:760,H=narrow?320:380,L=narrow?30:40,R=narrow?58:96,top=compact?30:34,bot=H-30;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var g=el('g');svg.appendChild(g);
 var X=function(y){return L+(y-1900)/122*(W-L-R);},Y=function(v){return top+(40-v)/40*(bot-top);};
 [0,10,20,30,40].forEach(function(v){g.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:v?FAINT:INK,'stroke-width':v?1:2}));T(g,L-6,Y(v)+4,String(v),{a:'end',s:12,f:v?MUTED:INK,w:v?'normal':'bold'});});
 g.appendChild(el('line',{x1:L,x2:L,y1:top-6,y2:bot,stroke:INK,'stroke-width':2}));
 if(!compact)T(g,L-6,top-14,'MILLION METRIC TONS',{s:10.5,f:INK,w:'bold'});
 (narrow?[1900,1950,2000]:[1900,1925,1950,1975,2000,2022]).forEach(function(y){T(g,X(y),bot+18,String(y),{a:'middle',s:12,w:'bold'});});
 var series=[['EU',GREEN,'EU'],['US',SLATE,'U.S.']];var lines=[];
 series.forEach(function(s){var a=S(s[0]);var area=el('path',{d:path(a,X,Y)+'L'+X(2022)+','+Y(0)+'L'+X(1900)+','+Y(0)+'Z',fill:s[1],opacity:0});g.appendChild(area);
  var p=el('path',{d:path(a,X,Y),fill:'none',stroke:s[1],'stroke-width':narrow?2.2:2.8,'stroke-linejoin':'round'});g.appendChild(p);lines.push([p,area,s,a]);});
 function labels(){
  var us=[1973,31.142],eu=[1980,35.484];
  g.appendChild(el('circle',{cx:X(eu[0]),cy:Y(eu[1]),r:4.5,fill:GREEN}));g.appendChild(el('circle',{cx:X(us[0]),cy:Y(us[1]),r:4.5,fill:SLATE}));
  T(g,X(eu[0])+8,Y(eu[1])-4,narrow?'EU: 35.5M, 1980':'EU peak: 35.5 million, 1980',{s:narrow?11.5:13,w:'bold',f:GREEN});
  T(g,X(us[0])-10,Y(us[1])-16,narrow?'U.S.: 31.1M, 1973':'U.S. peak: 31.1 million, 1973',{a:'end',s:narrow?11.5:13,w:'bold',f:SLATE});
  T(g,X(2022)+6,Y(2.09)-6,'EU 2.1M',{s:narrow?11:12.5,w:'bold',f:GREEN});T(g,X(2022)+6,Y(2.0)+12,'U.S. 2.0M',{s:narrow?11:12.5,w:'bold',f:SLATE});
  if(!narrow)T(g,X(2022)+6,Y(2.09)-22,'both −94%',{s:narrow?11:12.5,f:INK,w:'bold'});}
 function go(){lines.forEach(function(o){draw(o[0]);o[1].style.transition='opacity 1.6s ease 1s';o[1].setAttribute('opacity',.08);});setTimeout(labels,2100);}
 if(compact){lines.forEach(function(o){o[1].setAttribute('opacity',.08);});labels();}else seen(svg,go);
 if(!compact){tipper(box,svg,W,X(1900),X(2022),1900,2022,function(y){return '<b>'+y+'</b><br>U.S.: '+f1(val('US',y))+' million<br>EU: '+f1(val('EU',y))+' million';});src(box);}
}

function six(box){
 var narrow=box.clientWidth<520;
 frame(box,'India And Indonesia Haven’t Reached Their Peaks Yet','Sulfur dioxide emissions, million metric tons a year, 1950-2022, on the same scale in every panel');
 var P=[['US','United States',SLATE],['EU','European Union',GREEN],['UK','United Kingdom',GRAY],['CN','China',INK],['IN','India',ORANGE],['ID','Indonesia',ORANGE]];
 var cols=narrow?2:3,W=narrow?400:760,pw=(W-14-(cols-1)*18)/cols,ph=narrow?130:150,rows=Math.ceil(P.length/cols),H=rows*(ph+48);
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var paths=[];
 P.forEach(function(p,i){var c=i%cols,r=Math.floor(i/cols),ox=c*(pw+18),oy=r*(ph+48)+22;var g=el('g');svg.appendChild(g);
  var X=function(y){return ox+(y-1950)/72*pw;},Y=function(v){return oy+(40-v)/40*ph;};
  T(g,ox,oy-6,p[1],{s:14.5,w:'bold',f:p[2]==GRAY?INK:p[2]});
  g.appendChild(el('line',{x1:ox,x2:ox+pw,y1:Y(0),y2:Y(0),stroke:INK,'stroke-width':1.6}));
  [20,40].forEach(function(v){g.appendChild(el('line',{x1:ox,x2:ox+pw,y1:Y(v),y2:Y(v),stroke:FAINT}));if(c==cols-1)T(g,ox+pw+3,Y(v)+4,v+'M',{s:10.5,f:MUTED});});
  var a=S(p[0]).filter(function(q){return q[0]>=1950;});var pk=a.reduce(function(m,q){return q[1]>m[1]?q:m;},a[0]),last=a[a.length-1];
  var area=el('path',{d:path(a,X,Y)+'L'+X(last[0])+','+Y(0)+'L'+X(a[0][0])+','+Y(0)+'Z',fill:p[2],opacity:.13});g.appendChild(area);
  var ln=el('path',{d:path(a,X,Y),fill:'none',stroke:p[2],'stroke-width':2.2});g.appendChild(ln);paths.push(ln);
  var rising=pk[0]==2022,isUK=p[0]=='UK';
  if(!rising){g.appendChild(el('circle',{cx:X(pk[0]),cy:Y(pk[1]),r:3.2,fill:p[2]}));T(g,X(pk[0])+(pk[0]>2000?-5:5),Y(pk[1])-6,(isUK?'1970: ':'Peak ')+f1(pk[1])+'M'+(isUK?'':', '+pk[0]),{a:pk[0]>2000?'end':'start',s:11.5,f:INK});}
  var ch=rising?'record high':(Math.round((last[1]/pk[1]-1)*100))+'%'+(isUK?' since 1970':'');
  g.appendChild(el('circle',{cx:X(2022),cy:Y(last[1]),r:3.4,fill:rising?ORANGE:'#fff',stroke:p[2],'stroke-width':1.6}));
  T(g,ox+pw,oy+ph+18,'2022: '+f1(last[1])+'M, '+ch.replace('-','−'),{a:'end',s:12,w:'bold',f:rising?ORANGE:INK});});
 seen(svg,function(){paths.forEach(draw);});
 src(box);
}

function cross(box){
 var narrow=box.clientWidth<520;
 frame(box,'India Has Emitted More Sulfur Dioxide Than China Since 2021','Sulfur dioxide emissions, million metric tons a year, 1990-2022');
 var W=narrow?400:760,H=narrow?290:330,L=narrow?30:40,R=narrow?70:110,top=26,bot=H-30;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var g=el('g');svg.appendChild(g);
 var X=function(y){return L+(y-1990)/32*(W-L-R);},Y=function(v){return top+(40-v)/40*(bot-top);};
 [0,10,20,30,40].forEach(function(v){g.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:v?FAINT:INK,'stroke-width':v?1:2}));T(g,L-6,Y(v)+4,String(v),{a:'end',s:12,f:v?MUTED:INK,w:v?'normal':'bold'});});
 g.appendChild(el('line',{x1:L,x2:L,y1:top-6,y2:bot,stroke:INK,'stroke-width':2}));
 [1990,2000,2010,2022].forEach(function(y){T(g,X(y),bot+18,String(y),{a:'middle',s:12,w:'bold'});});
 var cn=S('CN').filter(function(q){return q[0]>=1990;}),ind=S('IN').filter(function(q){return q[0]>=1990;});
 var pc=el('path',{d:path(cn,X,Y),fill:'none',stroke:INK,'stroke-width':2.6});g.appendChild(pc);
 var pi=el('path',{d:path(ind,X,Y),fill:'none',stroke:ORANGE,'stroke-width':2.8});g.appendChild(pi);
 seen(svg,function(){draw(pc);draw(pi);setTimeout(function(){
  g.appendChild(el('circle',{cx:X(2006),cy:Y(38.107),r:4,fill:INK}));T(g,X(2006)-9,Y(38.107)+4,'China peak: 38.1M, 2006',{a:'end',s:narrow?11.5:13,w:'bold'});void(0,{s:narrow?11.5:13,w:'bold'});
  g.appendChild(el('circle',{cx:X(2021),cy:Y(10.6),r:6,fill:'none',stroke:ORANGE,'stroke-width':2}));
  T(g,X(2021)-10,Y(10.6)+30,narrow?'India passes China':'India passes China in 2021',{a:'end',s:narrow?11.5:13,w:'bold',f:ORANGE});
  T(g,X(2022)+6,Y(11.285)-4,'India 11.3M',{s:narrow?11:12.5,w:'bold',f:ORANGE});T(g,X(2022)+6,Y(10.382)+12,'China 10.4M',{s:narrow?11:12.5,w:'bold'});},2200);});
 tipper(box,svg,W,X(1990),X(2022),1990,2022,function(y){return '<b>'+y+'</b><br>China: '+f1(val('CN',y))+' million<br>India: '+f1(val('IN',y))+' million';});
 src(box);
}

function boot(){var m={'nid-so-peaks':function(b){peaks(b,false);},'nid-so-home':function(b){peaks(b,true);},'nid-so-six':six,'nid-so-cross':cross};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
