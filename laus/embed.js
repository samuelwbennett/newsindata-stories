/* The News in Data: BLS state unemployment rates, November 2026 (Dec. 19, 2026). Mounts: #nid-laus-map, #nid-laus-bars, #nid-laus-home */
(function(){
if(window.__nidLaus)return;window.__nidLaus=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-laus-css'))return;var s=document.createElement('style');s.id='nid-laus-css';
 s.textContent='.nid-laus{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-laus .x-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-laus .x-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-laus svg{width:100%;height:auto;display:block;overflow:visible}.nid-laus .x-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-laus');var h=document.createElement('p');h.className='x-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='x-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='x-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}


var RUST='#b5522b',LRUST='#e3b39c';
var D=[['AL','Alabama',2.7,3.6,1],['AK','Alaska',4.8,4.3,1],['AZ','Arizona',4.4,4.9,1],['AR','Arkansas',4.3,3.8,1],['CA','California',5.5,5.0,1],['CO','Colorado',3.8,4.4,1],['CT','Connecticut',4.3,5.1,1],['DE','Delaware',5.3,4.6,1],['DC','D.C.',6.7,5.2,1],['FL','Florida',4.3,4.1,1],['GA','Georgia',3.5,3.4,0],['HI','Hawaii',2.2,2.7,1],['ID','Idaho',3.6,3.7,0],['IL','Illinois',4.7,4.3,1],['IN','Indiana',3.5,3.5,0],['IA','Iowa',3.4,3.3,0],['KS','Kansas',3.8,3.9,0],['KY','Kentucky',4.4,4.3,0],['LA','Louisiana',4.2,3.8,1],['ME','Maine',3.3,3.3,0],['MD','Maryland',4.3,3.7,1],['MA','Massachusetts',4.7,4.1,1],['MI','Michigan',5.0,4.9,0],['MN','Minnesota',4.2,4.7,1],['MS','Mississippi',3.7,3.5,0],['MO','Missouri',3.9,3.6,1],['MT','Montana',3.6,3.0,1],['NE','Nebraska',3.0,2.8,0],['NV','Nevada',5.2,4.6,1],['NH','New Hampshire',3.2,2.3,1],['NJ','New Jersey',5.4,4.1,1],['NM','New Mexico',4.3,4.7,1],['NY','New York',4.6,4.1,1],['NC','North Carolina',3.8,3.4,1],['ND','North Dakota',2.6,2.3,1],['OH','Ohio',4.3,3.4,1],['OK','Oklahoma',3.7,4.0,0],['OR','Oregon',5.3,4.7,1],['PA','Pennsylvania',4.4,3.4,1],['RI','Rhode Island',4.4,3.4,1],['SC','South Carolina',4.8,3.9,1],['SD','South Dakota',2.2,2.0,0],['TN','Tennessee',3.6,3.5,0],['TX','Texas',4.3,4.3,0],['UT','Utah',3.7,3.4,1],['VT','Vermont',2.7,2.6,0],['VA','Virginia',3.6,3.6,0],['WA','Washington',4.9,4.6,0],['WV','West Virginia',4.6,3.9,1],['WI','Wisconsin',3.2,3.3,0],['WY','Wyoming',3.5,3.2,0]];
var POS={AK:[0,0],ME:[11,0],VT:[10,1],NH:[11,1],WA:[1,2],ID:[2,2],MT:[3,2],ND:[4,2],MN:[5,2],IL:[6,2],WI:[7,2],MI:[8,2],NY:[9,2],RI:[10,2],MA:[11,2],OR:[1,3],NV:[2,3],WY:[3,3],SD:[4,3],IA:[5,3],IN:[6,3],OH:[7,3],PA:[8,3],NJ:[9,3],CT:[10,3],CA:[1,4],UT:[2,4],CO:[3,4],NE:[4,4],MO:[5,4],KY:[6,4],WV:[7,4],VA:[8,4],MD:[9,4],DE:[10,4],AZ:[2,5],NM:[3,5],KS:[4,5],AR:[5,5],TN:[6,5],NC:[7,5],SC:[8,5],DC:[9,5],OK:[4,6],LA:[5,6],MS:[6,6],AL:[7,6],GA:[8,6],HI:[0,7],TX:[4,7],FL:[9,7]};
var SRC='Source: <a href="https://www.bls.gov/news.release/archives/laus_12182026.htm">Bureau of Labor Statistics</a>, State Employment and Unemployment, November 2026 (released Dec. 18, 2026). Seasonally adjusted; November 2026 figures are preliminary. U.S. rate 4.0%, down 0.5 point from November 2025.';
function chg(d){return Math.round((d[3]-d[2])*10)/10;}
function sg(v){return (v>0?'+':v<0?'−':'')+Math.abs(v).toFixed(1);}
function cChg(d){var c=chg(d);if(!d[4])return '#e4e8e6';if(c>0)return c>=0.7?RUST:'#d98a66';return c<=-0.9?GREEN:c<=-0.5?'#3d9a77':'#8cc4ad';}
function cRate(v){var t=Math.max(0,Math.min(1,(v-2)/3.2));var a=[232,242,237],b=[0,74,52];return 'rgb('+a.map(function(x,i){return Math.round(x+(b[i]-x)*t);}).join(',')+')';}
function tip(box){var t=document.createElement('div');t.style.cssText='position:absolute;pointer-events:none;background:#fff;border:1.5px solid #000;padding:6px 9px;font-size:14px;line-height:1.35;display:none;z-index:5;max-width:230px;box-shadow:0 2px 6px rgba(0,0,0,.15)';hard(t,'14px');box.appendChild(t);return t;}
function map(box,compact){
 var narrow=box.clientWidth<520,mode='chg';
 frame(box,'Unemployment Fell In 24 States And D.C. And Rose In 7',compact?null:'Change in the unemployment rate, November 2025 to November 2026, percentage points');
 var bar=null;if(!compact){bar=document.createElement('div');bar.style.cssText='text-align:center;margin:0 0 .6em';[['chg','Change over the year'],['rate','Rate, Nov. 2026']].forEach(function(b){var x=document.createElement('button');x.type='button';x.textContent=b[1];x.dataset.m=b[0];x.style.cssText='font:inherit;font-size:14px;padding:5px 12px;margin:0 3px;border:1.5px solid #000;background:#fff;cursor:pointer;border-radius:3px';hard(x,'14px','bold');x.onclick=function(){mode=b[0];draw();};bar.appendChild(x);});box.appendChild(bar);}
 var S=narrow?33:56,G=narrow?2:3,W=12*S,Hh=8*S+(compact?4:52);
 var svg=el('svg',{viewBox:'0 0 '+W+' '+Hh});box.appendChild(svg);var tp=tip(box),cells=[];
 D.forEach(function(d){var p=POS[d[0]],x=p[0]*S,y=p[1]*S;var g=el('g',{style:'cursor:pointer'});var r=el('rect',{x:x+G/2,y:y+G/2,width:S-G,height:S-G,rx:2});g.appendChild(r);
  var a=T(g,x+S/2,y+S*(narrow?.44:.42),d[0],{a:'middle',s:narrow?10.5:15,w:'bold'});var v=T(g,x+S/2,y+S*(narrow?.78:.74),'',{a:'middle',s:narrow?10:14.5,w:'bold'});
  svg.appendChild(g);cells.push([d,r,a,v]);
  function show(e){var b=box.getBoundingClientRect(),c=chg(d);tp.innerHTML='<b>'+d[1]+'</b><br>Nov. 2025: '+d[2].toFixed(1)+'%<br>Nov. 2026: '+d[3].toFixed(1)+'%<br>Change: '+sg(c)+' pts'+(d[4]?'':' <span style="color:'+MUTED+'">(not significant)</span>');tp.style.display='block';var px=(e.touches?e.touches[0].clientX:e.clientX)-b.left,py=(e.touches?e.touches[0].clientY:e.clientY)-b.top;tp.style.left=Math.min(px+12,b.width-200)+'px';tp.style.top=(py+14)+'px';}
  g.addEventListener('mousemove',show);g.addEventListener('mouseleave',function(){if(!box._t)tp.style.display='none';});g.addEventListener('click',function(e){box._t=1;show(e);setTimeout(function(){box._t=0;},50);});});
 document.addEventListener('click',function(e){if(!box.contains(e.target))tp.style.display='none';});
 var lg=el('g',{});svg.appendChild(lg);
 function legend(){lg.innerHTML='';if(compact)return;var y=8*S+14;var items=mode=='chg'?[[GREEN,'Fell 0.9+ pts'],['#3d9a77','Fell 0.5–0.8'],['#8cc4ad','Fell 0.2–0.4'],['#e4e8e6','Little changed'],['#d98a66','Rose 0.4–0.6'],[RUST,'Rose 0.7+']]:[[cRate(2),'2%'],[cRate(3),'3%'],[cRate(4),'4%'],[cRate(5.2),'5%+']];
  var w=W/(narrow?3:items.length);items.forEach(function(it,i){var col=narrow?i%3:i,row=narrow?Math.floor(i/3):0;var x=col*w+4,yy=y+row*18;lg.appendChild(el('rect',{x:x,y:yy-11,width:13,height:13,fill:it[0],stroke:'#999','stroke-width':.5}));T(lg,x+18,yy,it[1],{s:narrow?11:12.5,w:'bold'});});}
 function draw(){cells.forEach(function(c){var d=c[0],v=mode=='chg'?chg(d):d[3],fill=mode=='chg'?cChg(d):cRate(d[3]);c[1].setAttribute('fill',fill);var dark=mode=='chg'?(d[4]&&(Math.abs(chg(d))>=0.5)):d[3]>=3.6;c[2].setAttribute('fill',dark?'#fff':INK);c[3].setAttribute('fill',dark?'#fff':INK);c[3].textContent=mode=='chg'?sg(v):v.toFixed(1)+(narrow?'':'%');});
  if(bar)[].forEach.call(bar.children,function(x){var on=x.dataset.m==mode;x.style.background=on?'#000':'#fff';x.style.color=on?'#fff':'#000';});legend();}
 draw();
 if(!compact)src(box,'Colored states had statistically significant changes. Tap or hover a state for its rates. '+SRC);
}
function bars(box){
 var narrow=box.clientWidth<520;
 frame(box,'Alabama’s Rate Rose The Most; D.C.’s Fell The Most','Change in the unemployment rate, Nov. 2025 to Nov. 2026, percentage points');
 var A=D.slice().sort(function(a,b){return chg(b)-chg(a)||a[1].localeCompare(b[1]);});
 var W=narrow?400:760,L=narrow?112:160,R=narrow?40:60,row=narrow?15:17,top=26,H=top+A.length*row+30;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var mn=-1.6,mx=1.0;var X=function(v){return L+(v-mn)/(mx-mn)*(W-L-R);};
 [-1.5,-1,-0.5,0,0.5,1].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top-6,y2:H-26,stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));T(svg,X(v),H-10,sg(v),{a:'middle',s:12,w:'bold',f:BLACK});});
 T(svg,X(-0.05),14,'← Fell',{a:'end',s:12.5,w:'bold',f:GREEN});T(svg,X(0.05),14,'Rose →',{s:12.5,w:'bold',f:RUST});
 var rs=[];A.forEach(function(d,i){var y=top+i*row,c=chg(d),col=d[4]?(c>0?RUST:GREEN):GRAY;var x0=X(Math.min(0,c)),x1=X(Math.max(0,c));
  T(svg,c>0?X(0)-6:X(0)+6,y+row-4,d[1],{a:c>0?'end':'start',s:narrow?10.5:12,w:d[4]?'bold':'normal',f:d[4]?INK:MUTED});
  var r=el('rect',{x:X(0),y:y+2,width:0,height:row-4,fill:col});svg.appendChild(r);rs.push([r,x0,x1-x0]);
  if(c)T(svg,c>0?x1+4:x0-4,y+row-4,sg(c),{a:c>0?'start':'end',s:narrow?10:11.5,w:'bold',f:d[4]?col:MUTED});});
 seen(svg,function(){rs.forEach(function(r,i){setTimeout(function(){r[0].style.transition='all .4s';r[0].setAttribute('x',r[1]);r[0].setAttribute('width',r[2]);},i*15);});});
 src(box,'Colored bars are statistically significant changes; gray bars are not. '+SRC);
}
function boot(){var m={'nid-laus-map':function(b){map(b,false);},'nid-laus-home':function(b){map(b,true);},'nid-laus-bars':bars};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
