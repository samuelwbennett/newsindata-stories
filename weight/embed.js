/* The News in Data: self-reported vs. measured weight, NHANES 2017-March 2020 (Dec. 3, 2026).
   Mounts: #nid-wt-said, #nid-wt-gap, #nid-wt-share, #nid-wt-home */
(function(){
if(window.__nidWt)return;window.__nidWt=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',RULE='#dce5e0',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000';
var SERIF='"Times New Roman",Times,serif';
/* measured weight, rounded to nearest 5 lb, for people who said exactly 150 (women) or 180 (men) */
var W150={lo:'≤135',bins:[[135,3],[140,4],[145,17],[150,47],[155,36],[160,21],[165,9],[170,2],[175,6]],hi:'≥175',said:150,n:145,avg:154.8,more:74,less:24};
var M180={lo:'≤160',bins:[[160,6],[165,7],[170,17],[175,43],[180,40],[185,33],[190,17],[195,7],[200,9]],hi:'≥200',said:180,n:179,avg:180.1,more:66,less:73};
/* average measured minus reported, lb, by measured weight */
var GAP={labels:['Under 130','130–149','150–169','170–189','190–209','210–239','240–279','280+'],men:[-7.3,-3.9,-2.3,0.0,0.2,1.4,4.2,10.2],women:[-1.4,0.5,2.2,3.3,4.3,5.1,6.9,12.4]};
/* shares of all adults: said more than 5 lb too little / within 5 lb / more than 5 lb too much */
var SHARE={women:[24,65,11],men:[20,55,24]};
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-wt-css'))return;var s=document.createElement('style');s.id='nid-wt-css';
 s.textContent='.nid-wt{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-wt .wt-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-wt .wt-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-wt svg{width:100%;height:auto;display:block;overflow:visible}.nid-wt .wt-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}.nid-wt .wt-key{display:flex;flex-wrap:wrap;gap:.3em 1.1em;justify-content:center;margin:0 0 .6em;font:13px '+SERIF+';color:'+MUTED+'}.nid-wt .wt-key i{width:11px;height:11px;border-radius:2px;display:inline-block;margin-right:.35em;vertical-align:-1px}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-wt');var h=document.createElement('p');h.className='wt-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='wt-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='wt-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function key(box,items){var k=document.createElement('div');k.className='wt-key';k.innerHTML=items.map(function(i){return '<span><i style="background:'+i[0]+'"></i>'+i[1]+'</span>';}).join('');[].forEach.call(k.querySelectorAll('span'),function(s){hard(s,'13px');});box.appendChild(k);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}
var SRC='Source: CDC, <a href="https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?Cycle=2017-2020">National Health and Nutrition Examination Survey</a>, 2017–March 2020, adults 18 and older, not pregnant. Weight asked “without clothes or shoes” in a home interview, then measured at the exam.';


function axisY(svg,L,R,W,Y,ticks,lab,fmt){ticks.forEach(function(v){if(v)svg.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:FAINT,'stroke-width':1}));T(svg,L-6,Y(v)+4,fmt?fmt(v):String(v),{a:'end',s:11.5,w:'bold',f:BLACK});});
 svg.appendChild(el('line',{x1:L,x2:L,y1:Y(ticks[ticks.length-1]),y2:Y(ticks[0]),stroke:BLACK,'stroke-width':2}));
 if(lab)T(svg,L,Y(ticks[ticks.length-1])-10,lab,{s:10.5,w:'bold',f:BLACK});}

function said(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'What People Who Name A Round Weight Actually Weigh',compact?null:'Measured weight, in pounds, of adults who told a CDC survey a round number; green is within 2.5 pounds of it');
 var W=narrow?400:760,gapX=narrow?0:48,pw=narrow?W:(W-gapX)/2,H1=narrow?250:280,H=narrow?H1*2+24:H1;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var bars=[];
 [[W150,'Women who said 150'],[M180,'Men who said 180']].forEach(function(P,k){
  var D=P[0],ox=narrow?0:k*(pw+gapX),oy=narrow?k*(H1+24):0,L=ox+34,top=oy+66,bot=oy+H1-28,n=D.bins.length,bw=(ox+pw-L)/n;
  var Y=function(v){return bot-v/58*(bot-top);};
  T(svg,ox+pw/2,oy+16,P[1],{a:'middle',s:narrow?16:17,w:'bold'});
  T(svg,ox+pw/2,oy+36,D.n+' people',{a:'middle',s:narrow?13:14,f:MUTED});
  axisY(svg,L,0,ox+pw,Y,[0,25,50],null);
  D.bins.forEach(function(b,i){var x=L+i*bw,hit=b[0]==D.said;
   var r=el('rect',{x:x+1.5,y:bot,width:bw-3,height:0,fill:hit?GREEN:GRAY});svg.appendChild(r);bars.push([r,b[1],Y]);
   var lab=i==0?D.lo:(i==n-1?D.hi:String(b[0]));T(svg,x+bw/2,bot+16,lab,{a:'middle',s:narrow?10.5:11.5,w:'bold',f:BLACK});
});
  svg.appendChild(el('line',{x1:L,x2:ox+pw,y1:bot,y2:bot,stroke:BLACK,'stroke-width':2}));
  var pl=T(svg,0,0,'PEOPLE',{a:'middle',s:10.5,w:'bold',f:BLACK});pl.setAttribute('transform','translate('+(ox+6)+','+Y(25)+') rotate(-90)');
  var mid=D.bins.findIndex(function(b){return b[0]==D.said;}),sx=L+(mid+0.5)*bw,ax=sx+(D.avg-D.said)/5*bw,ly=Y(54);
  T(svg,L+6,Y(30),D.less+' lighter',{s:narrow?12:13,f:MUTED});
  T(svg,ox+pw-2,Y(30),D.more+' heavier',{a:'end',s:narrow?12:13,f:MUTED});
  var mk=[el('line',{x1:sx,x2:sx,y1:ly+6,y2:bot,stroke:BLACK,'stroke-width':1.6})];
  if(Math.abs(ax-sx)>8){mk.push(el('line',{x1:ax,x2:ax,y1:ly+6,y2:bot,stroke:BLACK,'stroke-width':1.6,'stroke-dasharray':'4 3'}));
   mk.push(T(svg,sx-4,ly,'Said '+D.said,{a:'end',s:narrow?12:13,w:'bold',f:BLACK}));mk.push(T(svg,ax+4,ly,'Scale average '+D.avg.toFixed(1),{a:'start',s:narrow?12:13,w:'bold',f:BLACK}));}
  else mk.push(T(svg,sx,ly,'Said '+D.said+', scale average '+D.avg.toFixed(1),{a:'middle',s:narrow?12:13,w:'bold',f:BLACK}));
  mk.forEach(function(m){svg.appendChild(m);m.setAttribute('opacity',0);bars.push([m]);});});
 function go(){bars.forEach(function(b,i){setTimeout(function(){if(b.length==1){b[0].style.transition='opacity .4s';b[0].setAttribute('opacity',1);return;}var Y=b[2];b[0].style.transition='all .6s ease';b[0].setAttribute('y',Y(b[1]));b[0].setAttribute('height',Y(0)-Y(b[1]));},i*35);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,SRC);
}

function gap(box){
 var narrow=box.clientWidth<520;
 frame(box,'The Heavier People Are, The More Pounds They Leave Off','Average pounds the scale showed above (or below) the weight people reported, by measured weight');
 var W=narrow?400:760,H=narrow?330:350,L=narrow?52:62,R=narrow?62:80,top=34,bot=H-50;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var n=GAP.labels.length,Y=function(v){return top+(14-v)/22*(bot-top);},X=function(i){return L+14+i*(W-L-R-28)/(n-1);};
 axisY(svg,L,R,W,Y,[-8,-4,0,4,8,12],null,function(v){return (v>0?'+':'')+v;});
 var yl=T(svg,0,0,'GAP (POUNDS)',{a:'middle',s:10.5,w:'bold',f:BLACK});yl.setAttribute('transform','translate(11,'+((top+bot)/2)+') rotate(-90)');
 svg.appendChild(el('line',{x1:L,x2:W-R,y1:Y(0),y2:Y(0),stroke:BLACK,'stroke-width':1.5}));
 svg.appendChild(el('line',{x1:L,x2:W-R,y1:bot,y2:bot,stroke:BLACK,'stroke-width':2}));
 T(svg,(L+W-R)/2,bot+44,'MEASURED WEIGHT (POUNDS)',{a:'middle',s:10.5,w:'bold',f:BLACK});
 T(svg,X(4.5),Y(11),'↑ Said less than the scale',{a:'middle',s:12,f:MUTED});T(svg,X(4.5),Y(-5.5),'↓ Said more than the scale',{a:'middle',s:12,f:MUTED});
 GAP.labels.forEach(function(lb,i){svg.appendChild(el('line',{x1:X(i),x2:X(i),y1:bot,y2:bot+5,stroke:BLACK,'stroke-width':2}));T(svg,X(i),bot+20,lb=='Under 130'?'<130':lb,{a:'middle',s:narrow?10:11.5,w:'bold',f:BLACK});});
 var lines=[];
 [['men',DGRAY,'Men'],['women',GREEN,'Women']].forEach(function(s){var v=GAP[s[0]],d=v.map(function(y,i){return (i?'L':'M')+X(i)+' '+Y(y);}).join(' ');
  var pth=el('path',{d:d,fill:'none',stroke:s[1],'stroke-width':s[0]=='women'?3.5:3,'stroke-linejoin':'round','stroke-linecap':'round'});svg.appendChild(pth);lines.push(pth);
  v.forEach(function(y,i){svg.appendChild(el('circle',{cx:X(i),cy:Y(y),r:i==0||i==n-1?4.5:3,fill:s[1]}));});
  var ly=Y(v[n-1])+(s[0]=='women'?-2:12);T(svg,X(n-1)+10,ly,s[2],{s:14,w:'bold',f:s[1]});T(svg,X(n-1)+10,ly+15,(v[n-1]>0?'+':'')+v[n-1],{s:12,f:s[1]});
  if(s[0]=='men')T(svg,X(0)+10,Y(v[0])+4,String(v[0]),{s:12,w:'bold',f:s[1]});else T(svg,X(0)+10,Y(v[0])+16,String(v[0]),{s:12,w:'bold',f:s[1]});});
 lines.forEach(function(p){var len=p.getTotalLength?p.getTotalLength():1000;p.style.strokeDasharray=len;p.style.strokeDashoffset=len;});
 seen(svg,function(){lines.forEach(function(p){p.style.transition='stroke-dashoffset 1.2s ease';p.style.strokeDashoffset=0;});});
 src(box,SRC+' 4,180 women and 4,104 men.');
}

function share(box){
 var narrow=box.clientWidth<520;
 frame(box,'Women Were Closer To The Scale; Men Missed Both Ways','Share of U.S. adults whose reported weight was within 5 pounds of the scale');
 var W=narrow?400:760,L=narrow?60:72,R=6,row=narrow?50:54,top=34,H=top+2*row;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};var segs=[];
 var cols=[DGRAY,GREEN,GRAY],names=['Said 5+ lb too little','Within 5 lb','Said 5+ lb too much'];
 [['Women',SHARE.women],['Men',SHARE.men]].forEach(function(r,i){var y=top+i*row;T(svg,L-10,y+row/2+3,r[0],{a:'end',s:15,w:'bold',f:BLACK});
  var acc=0;r[1].forEach(function(v,j){if(i==0)T(svg,j==0?X(0):(j==1?X(acc+v/2):X(100)),top-10,names[j],{a:j==0?'start':(j==1?'middle':'end'),s:narrow?10.5:12,w:'bold',f:j==1?GREEN:DGRAY});
   var rc=el('rect',{x:X(acc)+1,y:y+6,width:0,height:row-14,fill:cols[j]});svg.appendChild(rc);
   var t=T(svg,X(acc+v/2),y+row/2+4,v+'%',{a:'middle',s:narrow?14:16,w:'bold',f:j==2?INK:'#fff'});t.setAttribute('opacity',0);segs.push([rc,t,X(acc+v)-X(acc)-2]);acc+=v;});});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:H-8,stroke:BLACK,'stroke-width':2}));
 seen(svg,function(){segs.forEach(function(s,i){setTimeout(function(){s[0].style.transition='width .7s ease';s[0].setAttribute('width',s[2]);s[1].style.transition='opacity .4s ease .5s';s[1].setAttribute('opacity',1);},i*110);});});
 src(box,SRC);
}

function boot(){var m={'nid-wt-said':function(b){said(b,false);},'nid-wt-home':function(b){said(b,true);},'nid-wt-gap':gap,'nid-wt-share':share};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
