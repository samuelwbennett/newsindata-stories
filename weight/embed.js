/* The News in Data: self-reported vs. measured weight, NHANES 2017-March 2020 (Dec. 3, 2026).
   Mounts: #nid-wt-said, #nid-wt-gap, #nid-wt-share, #nid-wt-home */
(function(){
if(window.__nidWt)return;window.__nidWt=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',RULE='#dce5e0',FAINT='#eef3f0',RUST='#b8483a',GRAY='#b9c6bf',WOMEN='#007a55',MEN='#3d5a80';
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

function said(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Women Who Say 150 Pounds Weigh 155; Men Who Say 180 Weigh 180',compact?null:'Measured weight of U.S. adults who told a health survey an exact number, rounded to the nearest 5 pounds');
 if(!compact)key(box,[[GRAY,'Weighed less than they said'],[GREEN,'Within 2.5 pounds'],[RUST,'Weighed more than they said']]);
 var W=narrow?400:760,pw=narrow?W:(W-40)/2,H1=narrow?250:290;var H=narrow?H1*2+20:H1;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var bars=[];
 [[W150,'Women who said 150 pounds',WOMEN],[M180,'Men who said 180 pounds',MEN]].forEach(function(P,k){
  var D=P[0],ox=narrow?0:k*(pw+40),oy=narrow?k*(H1+20):0,top=oy+62,bot=oy+H1-34,n=D.bins.length,bw=(pw-8)/n,mx=50;
  var Y=function(v){return bot-v/mx*(bot-top);};
  T(svg,ox+pw/2,oy+16,P[1],{a:'middle',s:narrow?15:16.5,w:'bold',f:P[2]});
  T(svg,ox+pw/2,oy+36,D.n+' people · average measured: '+D.avg.toFixed(1)+' lb',{a:'middle',s:narrow?12:13,f:MUTED});
  svg.appendChild(el('line',{x1:ox,x2:ox+pw,y1:bot,y2:bot,stroke:INK,'stroke-width':2}));
  D.bins.forEach(function(b,i){var x=ox+4+i*bw,c=b[0]<D.said?GRAY:(b[0]==D.said?GREEN:RUST);
   var r=el('rect',{x:x+2,y:bot,width:bw-4,height:0,rx:2,fill:c});svg.appendChild(r);
   var lab=i==0?D.lo:(i==n-1?D.hi:String(b[0]));T(svg,x+bw/2,bot+16,lab,{a:'middle',s:narrow?10.5:11.5,w:b[0]==D.said?'bold':'normal',f:b[0]==D.said?INK:MUTED});
   var t=T(svg,x+bw/2,bot-4,String(b[1]),{a:'middle',s:narrow?11:12,w:'bold',f:c==GRAY?MUTED:c});t.setAttribute('opacity',0);bars.push([r,t,b[1],Y]);
   if(b[0]==D.said){svg.appendChild(el('rect',{x:x,y:top-6,width:bw,height:bot-top+6,fill:'none',stroke:INK,'stroke-width':1.2,'stroke-dasharray':'4 3'}));}});
  T(svg,ox+pw/2,bot+30,'Measured weight, pounds',{a:'middle',s:11,f:MUTED});
  var pm=Math.round(D.more/D.n*100),pl=Math.round(D.less/D.n*100);
  T(svg,ox+pw-4,top+8,D.more+' heavier ('+pm+'%)',{a:'end',s:narrow?12:13,w:'bold',f:RUST});
  T(svg,ox+4,top+8,D.less+' lighter ('+pl+'%)',{a:'start',s:narrow?12:13,w:'bold',f:MUTED});});
 function go(){bars.forEach(function(b,i){setTimeout(function(){var Y=b[3];b[0].style.transition='all .6s ease';b[0].setAttribute('y',Y(b[2]));b[0].setAttribute('height',Y(0)-Y(b[2]));b[1].setAttribute('y',Y(b[2])-5);b[1].style.transition='opacity .4s ease .4s';b[1].setAttribute('opacity',1);},i*40);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,SRC+' The center bin is the stated weight plus or minus 2.5 pounds; edge bins include everyone beyond them.');
}

function gap(box){
 var narrow=box.clientWidth<520;
 frame(box,'The Heavier People Are, The More Pounds They Leave Off','Average measured weight minus the weight people reported, by measured weight in pounds');
 key(box,[[WOMEN,'Women'],[MEN,'Men']]);
 var W=narrow?400:760,H=narrow?330:340,L=narrow?40:50,R=10,top=20,bot=H-52;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var n=GAP.labels.length,gw=(W-L-R)/n,Y=function(v){return top+(14-v)/(14+9)*(bot-top);};
 [-8,-4,0,4,8,12].forEach(function(v){svg.appendChild(el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:v?FAINT:INK,'stroke-width':v?1:2}));T(svg,L-6,Y(v)+4,(v>0?'+':'')+v,{a:'end',s:11.5,f:v?MUTED:INK,w:v?'normal':'bold'});});
 T(svg,L+4,Y(13),'Weighed more than they said',{s:12,f:MUTED});T(svg,W-R-4,Y(-6.5),'Weighed less than they said',{a:'end',s:12,f:MUTED});
 var rs=[];GAP.labels.forEach(function(lb,i){var x=L+i*gw,bw=gw*.34;
  [['women',WOMEN,0],['men',MEN,1]].forEach(function(s){var v=GAP[s[0]][i],bx=x+gw*.14+s[2]*bw;var r=el('rect',{x:bx,y:Y(0),width:bw-2,height:0,fill:s[1],rx:2});svg.appendChild(r);
   var t=T(svg,bx+(bw-2)/2,v>=0?Y(v)-4:Y(v)+13,(v>0?'+':'')+v.toFixed(v%1?1:0),{a:'middle',s:narrow?9.5:11,w:'bold',f:s[1]});t.setAttribute('opacity',0);rs.push([r,t,v]);});
  var parts=lb.split(' ');T(svg,x+gw/2,bot+18,narrow&&parts.length>1?parts[0]:lb,{a:'middle',s:narrow?10:11.5,f:INK});if(narrow&&parts.length>1)T(svg,x+gw/2,bot+30,parts[1],{a:'middle',s:10,f:INK});});
 T(svg,(L+W-R)/2,bot+(narrow?46:38),'Measured weight, pounds',{a:'middle',s:11,f:MUTED});
 seen(svg,function(){rs.forEach(function(o,i){setTimeout(function(){var v=o[2];o[0].style.transition='all .6s ease';o[0].setAttribute('y',v>=0?Y(v):Y(0));o[0].setAttribute('height',Math.abs(Y(v)-Y(0)));o[1].style.transition='opacity .4s ease .4s';o[1].setAttribute('opacity',1);},i*50);});});
 src(box,SRC+' 4,180 women and 4,104 men; averages are unweighted.');
}

function share(box){
 var narrow=box.clientWidth<520;
 frame(box,'Women Were Closer To The Scale; Men Missed Both Ways','Share of all adults whose reported weight was within 5 pounds of their measured weight');
 key(box,[[RUST,'Weighed 5+ lb more than they said'],[GREEN,'Within 5 lb'],[GRAY,'Weighed 5+ lb less than they said']]);
 var W=narrow?400:760,L=narrow?64:80,R=10,row=narrow?52:56,top=6,H=top+2*row+6;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};var segs=[];
 [['Women',SHARE.women,WOMEN,'Typical miss: 5.9 lb'],['Men',SHARE.men,MEN,'Typical miss: 6.9 lb']].forEach(function(r,i){var y=top+i*row;T(svg,L-10,y+row/2-2,r[0],{a:'end',s:15,w:'bold',f:r[2]});T(svg,L-10,y+row/2+13,r[3].replace('Typical miss: ','miss '),{a:'end',s:10.5,f:MUTED});
  var acc=0;[[r[1][0],RUST],[r[1][1],GREEN],[r[1][2],GRAY]].forEach(function(p){var rc=el('rect',{x:X(acc)+1,y:y+8,width:0,height:row-18,fill:p[1]});svg.appendChild(rc);var t=T(svg,X(acc+p[0]/2),y+row/2+4,p[0]+'%',{a:'middle',s:narrow?13:15,w:'bold',f:p[1]==GRAY?INK:'#fff'});t.setAttribute('opacity',0);segs.push([rc,t,X(acc)+1,X(acc+p[0])-X(acc)-2]);acc+=p[0];});});
 
 seen(svg,function(){segs.forEach(function(s,i){setTimeout(function(){s[0].style.transition='width .7s ease';s[0].setAttribute('width',s[3]);s[1].style.transition='opacity .4s ease .5s';s[1].setAttribute('opacity',1);},i*120);});});
 src(box,'“Miss” is the average distance between reported and measured weight, in either direction. '+SRC);
}

function boot(){var m={'nid-wt-said':function(b){said(b,false);},'nid-wt-home':function(b){said(b,true);},'nid-wt-gap':gap,'nid-wt-share':share};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
