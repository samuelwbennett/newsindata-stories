/* The News in Data: Pew children ever born by religion (Dec. 11, 2026).
   Mounts: #nid-lds-avg, #nid-lds-dist, #nid-lds-home */
(function(){
if(window.__nidLds)return;window.__nidLds=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-lds-css'))return;var s=document.createElement('style');s.id='nid-lds-css';
 s.textContent='.nid-lds{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-lds .x-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-lds .x-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-lds svg{width:100%;height:auto;display:block;overflow:visible}.nid-lds .x-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-lds');var h=document.createElement('p');h.className='x-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='x-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='x-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}

var A=[['Latter-day Saint',3.1],['Muslim',2.6],['Historically Black Protestant',2.3],['Evangelical Protestant',2.2],['Catholic',2.2],['Mainline Protestant',1.9],['Nothing in particular',1.8],['Jewish',1.7],['Buddhist',1.6],['Hindu',1.5],['Atheist',1.2],['Agnostic',1.2]];
var D=[['All U.S. adults',21,16,30,18,13],['Latter-day Saint',14,10,16,24,35],['Historically Black Protestant',17,18,25,20,19],['Muslim',27,11,20,24,17],['Evangelical Protestant',14,15,32,21,16],['Catholic',16,14,31,21,15],['Nothing in particular',27,17,28,15,11],['Mainline Protestant',18,16,36,17,10],['Jewish',28,17,30,14,8],['Buddhist',29,18,31,14,6],['Atheist',41,17,26,9,4],['Agnostic',41,17,27,9,3],['Hindu',16,30,45,5,2]];
var SRC='Source: <a href="https://www.pewresearch.org/short-reads/2026/12/11/latter-day-saints-tend-to-have-more-children-and-atheists-and-agnostics-fewer-than-americans-overall/">Pew Research Center</a> 2023–24 Religious Landscape Study, 32,794 adults ages 30 and older, July 2023 to March 2024.';
function avg(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Latter-day Saints Average 3.1 Children; Atheists And Agnostics, 1.2',compact?null:'Average number of children ever born to adults 30 and older, by religious group');
 var W=narrow?400:760,L=narrow?150:230,R=40,row=narrow?28:30,top=26,H=top+A.length*row+8;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/3.5*(W-L-R);};
 [0,1,2,3].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top-6,y2:H-4,stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));T(svg,X(v),top-12,v,{a:'middle',s:12,w:'bold',f:BLACK});});
 svg.appendChild(el('line',{x1:X(2),x2:X(2),y1:top-6,y2:H-4,stroke:DGRAY,'stroke-width':1.5,'stroke-dasharray':'4 3'}));
 T(svg,X(2)+5,H+10,'U.S. average: 2.0',{s:12,w:'bold',f:MUTED});
 var bars=[];
 A.forEach(function(r,i){var y=top+i*row,hi=r[0]=='Latter-day Saint',lo=r[1]<=1.2,lab=narrow?r[0].replace('Historically Black Protestant','Hist. Black Protestant'):r[0];
  T(svg,L-10,y+row/2+5,lab,{a:'end',s:narrow?13:14.5,w:hi||lo?'bold':'normal',f:INK});
  var b=el('rect',{x:L,y:y+5,width:0,height:row-10,fill:hi?GREEN:lo?INK:LGREEN});svg.appendChild(b);
  var t=T(svg,X(r[1])+6,y+row/2+5,r[1].toFixed(1),{s:14,w:'bold',f:hi?GREEN:INK});t.setAttribute('opacity',0);bars.push([b,t,X(r[1])-L]);});
 function go(){bars.forEach(function(b,i){setTimeout(function(){b[0].style.transition='width .55s ease';b[0].setAttribute('width',b[2]);b[1].style.transition='opacity .3s ease .45s';b[1].setAttribute('opacity',1);},i*60);});}
 if(compact)go();else seen(svg,go);
 svg.setAttribute('viewBox','0 0 '+W+' '+(H+16));if(!compact)src(box,SRC);
}
function dist(box){
 var narrow=box.clientWidth<520;
 frame(box,'35% Of Latter-day Saints 30 And Older Have Four Or More Children','Share of adults 30 and older by number of children ever born');
 var C=['#d6ddd9','#b5d9c9','#7fbfa3','#3f9c78',GREEN],N=['None','One','Two','Three','Four or more'];
 var W=narrow?400:760,L=narrow?150:230,R=10,row=narrow?30:30,top=44,H=top+D.length*row+6;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};
 var kx=narrow?0:L;N.forEach(function(n,i){var x=kx+i*(narrow?80:104);svg.appendChild(el('rect',{x:x,y:4,width:12,height:12,fill:C[i]}));T(svg,x+16,15,n,{s:12.5,w:'bold',f:INK});});
 var segs=[];
 D.forEach(function(r,i){var y=top+i*row,all=i==0,lab=narrow?r[0].replace('Historically Black Protestant','Hist. Black Protestant'):r[0];
  T(svg,L-10,y+row/2+5,lab,{a:'end',s:narrow?13:14.5,w:all||r[0]=='Latter-day Saint'?'bold':'normal',f:INK});
  var acc=0;for(var k=1;k<=5;k++){var v=r[k],x=X(acc);var s=el('rect',{x:x,y:y+4,width:Math.max(0,X(acc+v)-x-1),height:row-8,fill:C[k-1],opacity:0});svg.appendChild(s);
   if(v>=7){var t=T(svg,x+(X(acc+v)-x)/2,y+row/2+5,v+(i==0&&k==1?'%':''),{a:'middle',s:12.5,w:'bold',f:k>=4?'#fff':INK});t.setAttribute('opacity',0);segs.push(t);}segs.push(s);acc+=v;}
  if(all)svg.appendChild(el('line',{x1:0,x2:W,y1:y+row+1,y2:y+row+1,stroke:BLACK,'stroke-width':1}));});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:H-4,stroke:BLACK,'stroke-width':2}));
 seen(svg,function(){segs.forEach(function(s,i){s.style.transition='opacity .4s ease '+(i*0.012)+'s';s.setAttribute('opacity',1);});});
 src(box,'Rows may not add to 100% because of rounding. '+SRC);
}
function boot(){var m={'nid-lds-avg':function(b){avg(b,false);},'nid-lds-home':function(b){avg(b,true);},'nid-lds-dist':dist};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
