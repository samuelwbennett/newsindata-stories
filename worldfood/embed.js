/* The News in Data: Pew, how Americans rate other countries (food angle), Dec. 8, 2026.
   Mounts: #nid-wf-food, #nid-wf-grid, #nid-wf-home */
(function(){
if(window.__nidWf)return;window.__nidWf=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
/* positive, negative by attribute: food, athletes, music, quality of life, political system */
var D={'Italy':[[81,1],[29,2],[29,1],[52,4],[19,8]],'Mexico':[[77,3],[31,4],[41,9],[12,42],[11,40]],'Japan':[[63,3],[40,1],[26,6],[58,6],[33,8]],'China':[[61,6],[21,11],[12,11],[14,40],[5,58]],'France':[[49,3],[30,3],[25,2],[46,8],[23,15]],'South Korea':[[39,6],[22,4],[22,7],[33,14],[21,17]],'Germany':[[39,7],[31,3],[21,4],[45,6],[23,13]],'India':[[39,16],[11,8],[20,12],[6,47],[5,25]],'Brazil':[[36,2],[35,2],[29,3],[14,17],[6,17]],'Canada':[[33,4],[42,3],[38,3],[59,8],[41,15]],'Argentina':[[24,4],[22,7],[16,4],[11,17],[5,23]],'Turkey':[[23,7],[11,4],[9,5],[10,20],[4,27]],'U.K.':[[23,20],[34,3],[42,4],[45,13],[25,22]],'Indonesia':[[22,5],[10,3],[8,4],[8,21],[3,13]],'Australia':[[18,3],[32,2],[21,2],[52,3],[28,9]],'South Africa':[[12,5],[24,4],[13,4],[6,32],[4,29]],'Saudi Arabia':[[12,8],[7,8],[5,10],[9,38],[3,48]],'Russia':[[11,11],[18,18],[12,10],[4,55],[3,69]]};
var ATTR=['Food','Athletes','Music','Quality of life','Political system'];
function net(c,k){return D[c][k][0]-D[c][k][1];}
function sorted(k){return Object.keys(D).sort(function(a,b){return net(b,k)-net(a,k)||D[b][k][0]-D[a][k][0];});}
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-wf-css'))return;var s=document.createElement('style');s.id='nid-wf-css';
 s.textContent='.nid-wf{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-wf .wf-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-wf .wf-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-wf svg{width:100%;height:auto;display:block;overflow:visible}.nid-wf .wf-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}.nid-wf .wf-key{display:flex;flex-wrap:wrap;gap:.3em 1.1em;justify-content:center;margin:0 0 .6em;font:13px '+SERIF+';color:'+MUTED+'}.nid-wf .wf-key i{width:11px;height:11px;border-radius:2px;display:inline-block;margin-right:.35em;vertical-align:-1px}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-wf');var h=document.createElement('p');h.className='wf-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='wf-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='wf-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function key(box,items){var k=document.createElement('div');k.className='wf-key';k.innerHTML=items.map(function(i){return '<span><i style="background:'+i[0]+'"></i>'+i[1]+'</span>';}).join('');[].forEach.call(k.querySelectorAll('span'),function(s){hard(s,'13px');});box.appendChild(k);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}
var SRC='Source: <a href="https://www.pewresearch.org/global/2026/12/07/americans-like-other-countries-food-athletes-and-music-more-than-their-politics/">Pew Research Center</a> survey of 5,193 U.S. adults, Sept. 14–20, 2026.';

function diverge(box,k,title,dek,compact,note){
 var narrow=box.clientWidth<520;frame(box,title,compact?null:dek);
 var C=sorted(k),W=narrow?400:760,L=narrow?92:120,R=narrow?40:50,row=compact?(narrow?17:19):(narrow?22:24),top=compact?6:34,H=top+C.length*row+4;
 var mx=0;C.forEach(function(c){mx=Math.max(mx,D[c][k][0],D[c][k][1]*1.0);});
 var negMax=0;C.forEach(function(c){negMax=Math.max(negMax,D[c][k][1]);});
 var span=W-L-R,Z=L+span*(negMax/(negMax+mx+4)),S=(W-R-Z)/(mx+4);
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var bars=[];
 if(!compact){T(svg,Z+6,top-12,'Positive →',{s:12,w:'bold',f:GREEN});T(svg,Z-6,top-12,'← Negative',{a:'end',s:12,w:'bold',f:DGRAY});}
 C.forEach(function(c,i){var y=top+i*row,h=row-5,p=D[c][k][0],n=D[c][k][1],nt=p-n;
  T(svg,L-8,y+h/2+4.5,c,{a:'end',s:narrow?11.5:13,f:INK,w:'normal'});
  var g=el('rect',{x:Z,y:y,width:0,height:h,fill:nt>=0?GREEN:LGREEN});var b=el('rect',{x:Z,y:y,width:0,height:h,fill:nt<0?'#5f6b65':GRAY});svg.appendChild(g);svg.appendChild(b);
  var t=T(svg,W-4,y+h/2+4.5,(nt>0?'+':nt<0?'−':'')+Math.abs(nt),{a:'end',s:narrow?11.5:13,w:'bold',f:nt>=0?GREEN:'#5f6b65'});t.setAttribute('opacity',0);
  bars.push([g,b,t,p*S,n*S]);});
 svg.appendChild(el('line',{x1:Z,x2:Z,y1:top-4,y2:H-2,stroke:BLACK,'stroke-width':2}));
 if(!compact)T(svg,W-4,top-12,'Net',{a:'end',s:12,w:'bold',f:BLACK});
 function go(){bars.forEach(function(o,i){setTimeout(function(){o[0].style.transition=o[1].style.transition='all .6s ease';o[0].setAttribute('width',o[3]);o[1].setAttribute('x',Z-o[4]);o[1].setAttribute('width',o[4]);o[2].style.transition='opacity .4s ease .4s';o[2].setAttribute('opacity',1);},i*35);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,(note||'')+'Net is the positive share minus the negative share; the rest were neutral or said they didn’t know. '+SRC);
}

function grid(box){
 var narrow=box.clientWidth<520;frame(box,'Americans Rate 16 Of 18 Countries’ Food Above Their Politics','Net rating from U.S. adults (positive minus negative), by country and trait');
 var avg=function(c){var s=0;for(var k=0;k<5;k++)s+=net(c,k);return s/5;};
 var C=Object.keys(D).sort(function(a,b){return avg(b)-avg(a);});
 var W=narrow?400:760,L=narrow?84:120,top=narrow?46:40,row=narrow?24:25,cw=(W-L-4)/5,H=top+C.length*row+4;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var cells=[];
 var hd=narrow?['Food','Athletes','Music','Quality\nof life','Political\nsystem']:ATTR;
 hd.forEach(function(a,k){var x=L+k*cw+cw/2,ps=a.split('\n');ps.forEach(function(p,j){T(svg,x,top-10-(ps.length-1-j)*13,p,{a:'middle',s:narrow?11:13,w:'bold',f:BLACK});});});
 function col(v){if(v>=0){var t=Math.min(1,v/80);return 'rgba(0,122,85,'+(0.12+0.88*t).toFixed(2)+')';}var t2=Math.min(1,-v/66);return 'rgba(70,82,76,'+(0.12+0.85*t2).toFixed(2)+')';}
 C.forEach(function(c,i){var y=top+i*row;
  T(svg,L-8,y+row/2+4,c,{a:'end',s:narrow?11.5:13,w:c=='Canada'?'bold':'normal',f:INK});
  for(var k=0;k<5;k++){var v=net(c,k),x=L+k*cw;var r=el('rect',{x:x+1.5,y:y+1.5,width:cw-3,height:row-3,rx:2,fill:col(v),opacity:0});svg.appendChild(r);
   var dark=Math.abs(v)>=35;var t=T(svg,x+cw/2,y+row/2+4.5,(v>0?'+':v<0?'−':'')+Math.abs(v),{a:'middle',s:narrow?11:12.5,w:'bold',f:dark?'#fff':INK});t.setAttribute('opacity',0);cells.push(r,t);}
  if(c=='Canada')svg.appendChild(el('rect',{x:L,y:y,width:5*cw,height:row,fill:'none',stroke:BLACK,'stroke-width':1.6,rx:3}));});
 seen(svg,function(){cells.forEach(function(e,i){setTimeout(function(){e.style.transition='opacity .4s ease';e.setAttribute('opacity',1);},Math.floor(i/10)*60);});});
 src(box,'Countries are sorted by their average net score across the five traits. Canada is the only one at +25 or better on all five. Net scores not printed in Pew’s text were computed from its chart data. '+SRC);
}
function boot(){var m={'nid-wf-food':function(b){diverge(b,0,'Italian Food Tops The List; Russian Food Splits Evenly','Share of U.S. adults with a positive or negative view of each country’s food',false,'');},'nid-wf-home':function(b){diverge(b,0,'How Americans Rate Each Country’s Food','',true);},'nid-wf-grid':grid};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
