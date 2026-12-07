/* The News in Data: Pew holiday feelings survey (Dec. 7, 2026).
   Mounts: #nid-hd-feel, #nid-hd-faith, #nid-hd-xmas, #nid-hd-home */
(function(){
if(window.__nidHd)return;window.__nidHd=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
var PAIRS=[['Joyful',89,'Stressful',59],['Peaceful',70,'Wasteful',41],['Holy',65,'Sad',25]];
/* Christian, Jewish, religiously unaffiliated */
var FAITH=[['Joyful',92,87,84],['Peaceful',75,65,62],['Holy',83,40,32],['Stressful',57,46,66],['Wasteful',36,43,51],['Sad',22,16,32]];
/* religious, both, cultural, does not celebrate */
var XMAS=[['All U.S. adults',23,39,28,10],['Christians',34,50,12,4],['White evangelicals',56,39,4,2],['Catholics',29,55,13,2],['Religiously unaffiliated',3,22,60,14],['Jewish Americans',1,5,27,66]];
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-hd-css'))return;var s=document.createElement('style');s.id='nid-hd-css';
 s.textContent='.nid-hd{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-hd .hd-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-hd .hd-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-hd svg{width:100%;height:auto;display:block;overflow:visible}.nid-hd .hd-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}.nid-hd .hd-key{display:flex;flex-wrap:wrap;gap:.3em 1.1em;justify-content:center;margin:0 0 .6em;font:13px '+SERIF+';color:'+MUTED+'}.nid-hd .hd-key i{width:11px;height:11px;border-radius:2px;display:inline-block;margin-right:.35em;vertical-align:-1px}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-hd');var h=document.createElement('p');h.className='hd-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='hd-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='hd-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function key(box,items){var k=document.createElement('div');k.className='hd-key';k.innerHTML=items.map(function(i){return '<span><i style="background:'+i[0]+'"></i>'+i[1]+'</span>';}).join('');[].forEach.call(k.querySelectorAll('span'),function(s){hard(s,'13px');});box.appendChild(k);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}
var SRC='Source: <a href="https://www.pewresearch.org/religion/2026/12/03/how-americans-feel-about-the-holidays/">Pew Research Center</a> survey of 5,193 U.S. adults, Sept. 14–20, 2026.';

function feel(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'How Americans Describe The Holiday Season',compact?null:'Share of U.S. adults who say each word describes how they feel about the holidays');
 var W=narrow?400:760,C=W/2,row=narrow?58:60,top=compact?8:30,H=top+PAIRS.length*row+(compact?4:50),M=narrow?14:40;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var S=(C-M)/100,bars=[];
 if(!compact){T(svg,C+8,top-10,'Positive',{s:12,w:'bold',f:GREEN});T(svg,C-8,top-10,'Negative',{a:'end',s:12,w:'bold',f:DGRAY});}
 PAIRS.forEach(function(p,i){var y=top+i*row,h=row-16;
  var g=el('rect',{x:C,y:y,width:0,height:h,fill:GREEN});svg.appendChild(g);
  var b=el('rect',{x:C,y:y,width:0,height:h,fill:GRAY});svg.appendChild(b);
  var t1=T(svg,C+8,y+h/2+5,p[0]+' '+p[1]+'%',{s:narrow?14:16,w:'bold',f:'#fff'});var t2=T(svg,C-8,y+h/2+5,p[2]+' '+p[3]+'%',{a:'end',s:narrow?14:16,w:'bold',f:INK});
  [t1,t2].forEach(function(t){t.setAttribute('opacity',0);});bars.push([g,b,t1,t2,p[1]*S,p[3]*S]);});
 svg.appendChild(el('line',{x1:C,x2:C,y1:top-4,y2:top+PAIRS.length*row-12,stroke:BLACK,'stroke-width':2}));
 if(!compact){var yb=top+PAIRS.length*row+12;T(svg,C,yb+14,'67% picked at least one word from each side',{a:'middle',s:narrow?14:16,w:'bold',f:INK});}
 function go(){bars.forEach(function(o,i){setTimeout(function(){o[0].style.transition=o[1].style.transition='all .7s ease';o[0].setAttribute('width',o[4]);o[1].setAttribute('x',C-o[5]);o[1].setAttribute('width',o[5]);o[2].style.transition=o[3].style.transition='opacity .4s ease .5s';o[2].setAttribute('opacity',1);o[3].setAttribute('opacity',1);},i*140);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,'94% picked at least one positive word and 72% at least one negative word. '+SRC);
}

function faith(box){
 var narrow=box.clientWidth<520;
 frame(box,'Christians Are Far More Likely To Call The Season Holy','Share of each group who say each word describes how they feel about the holidays');
 var W=narrow?400:760,L=narrow?82:110,R=20,row=narrow?40:42,top=44,H=top+FAITH.length*row+6;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};var dots=[];
 [0,25,50,75,100].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top-6,y2:H-6,stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));T(svg,X(v),top-12,v+(v==100?'%':''),{a:'middle',s:11,w:'bold',f:BLACK});});
 var styles=[[GREEN,GREEN,'Christian'],[INK,'#fff','Jewish'],[DGRAY,DGRAY,'Unaffiliated']];
 FAITH.forEach(function(r,i){var y=top+i*row+row/2;
  T(svg,L-12,y+5,r[0],{a:'end',s:narrow?13.5:15,w:'bold',f:INK});
  var vs=[r[1],r[2],r[3]],lo=Math.min.apply(0,vs),hi=Math.max.apply(0,vs);
  svg.appendChild(el('line',{x1:X(lo),x2:X(hi),y1:y,y2:y,stroke:GRAY,'stroke-width':3}));
  vs.forEach(function(v,j){var c=el('circle',{cx:X(v),cy:y,r:0,fill:styles[j][1],stroke:styles[j][0],'stroke-width':2.5});svg.appendChild(c);dots.push(c);});
  if(r[0]=='Holy'){T(svg,X(r[1]),y-12,'83',{a:'middle',s:12,w:'bold',f:GREEN});T(svg,X(r[2]),y-12,'40',{a:'middle',s:12,w:'bold',f:INK});T(svg,X(r[3]),y-12,'32',{a:'middle',s:12,w:'bold',f:DGRAY});}});
 var ky=16;var kx=narrow?6:L;styles.forEach(function(s,j){var x=kx+j*(narrow?120:150);svg.appendChild(el('circle',{cx:x+6,cy:ky-4,r:6,fill:s[1],stroke:s[0],'stroke-width':2.5}));T(svg,x+16,ky+1,s[2],{s:13,w:'bold',f:s[0]==INK?INK:s[0]});});
 seen(svg,function(){dots.forEach(function(d,i){setTimeout(function(){d.style.transition='r .4s ease';d.setAttribute('r',7);},i*40);});});
 src(box,'"Unaffiliated" is people who describe their religion as atheist, agnostic or nothing in particular. '+SRC);
}

function xmas(box){
 var narrow=box.clientWidth<520;
 frame(box,'For Most Christians, Christmas Is Both Religious And Cultural','How each group celebrates Christmas');
 var W=narrow?400:760,L=narrow?6:200,R=6,row=narrow?62:44,top=34,H=top+XMAS.length*row+4;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};var segs=[];
 var cols=[GREEN,LGREEN,GRAY,'#e9edeb'],names=['Religious holiday','Both','Cultural holiday','Doesn’t celebrate'],tc=['#fff',INK,INK,MUTED];
 var kx=L;names.forEach(function(n,j){svg.appendChild(el('rect',{x:kx,y:8,width:12,height:12,fill:cols[j],stroke:j==3?GRAY:'none'}));T(svg,kx+16,18,n,{s:narrow?11:12.5,w:'bold',f:INK});kx+=(narrow?[104,50,104,0]:[140,64,128,0])[j];});
 XMAS.forEach(function(r,i){var y=top+i*row,bh=narrow?28:30,by=narrow?y+22:y+(row-bh)/2;
  T(svg,narrow?L:L-12,narrow?y+16:by+bh/2+5,r[0],{a:narrow?'start':'end',s:narrow?13:14.5,w:i==0?'bold':'normal',f:INK});
  var acc=0;[r[1],r[2],r[3],r[4]].forEach(function(v,j){var rc=el('rect',{x:X(acc)+(j?1:0),y:by,width:0,height:bh,fill:cols[j]});svg.appendChild(rc);
   var t=v>=8?T(svg,X(acc+v/2),by+bh/2+5,v+'%',{a:'middle',s:narrow?12:13.5,w:'bold',f:tc[j]}):null;if(t)t.setAttribute('opacity',0);
   segs.push([rc,t,X(acc+v)-X(acc)-(j?1:0)]);acc+=v;});});
 seen(svg,function(){segs.forEach(function(s,i){setTimeout(function(){s[0].style.transition='width .6s ease';s[0].setAttribute('width',Math.max(0,s[2]));if(s[1]){s[1].style.transition='opacity .4s ease .4s';s[1].setAttribute('opacity',1);}},i*35);});});
 src(box,'Shares may not add to 100% because of rounding. '+SRC);
}

function boot(){var m={'nid-hd-feel':function(b){feel(b,false);},'nid-hd-home':function(b){feel(b,true);},'nid-hd-faith':faith,'nid-hd-xmas':xmas};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
