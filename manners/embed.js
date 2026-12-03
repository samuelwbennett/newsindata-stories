/* The News in Data: YouGov public behavior poll (Dec. 3, 2026).
   Mounts: #nid-mn-list, #nid-mn-mirror, #nid-mn-age, #nid-mn-home */
(function(){
if(window.__nidMn)return;window.__nidMn=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
var LIST=[['Phone use around others',74],['How political opponents treat each other',74],['How people talk to each other online',70],['How children behave in public',65],['How people drive',63],['How customers treat workers',60],['How airline passengers behave',56],['How fans behave at sporting events',47],['How neighbors treat each other',39],['How audiences behave at movie theaters',30]];
var SHORT=['Phone use around others','Political opponents','How people talk online','Children in public','Driving','Customers toward workers','Airline passengers','Sports fans','Neighbors','Movie audiences'];
/* worse, same, better (rest not sure) */
var MIRROR=[['Other people’s behavior in public',74,12,8],['Their own manners',14,48,33]];
var AGE=[['Public behavior has gotten worse',57,86],['How people drive has gotten worse',43,78],['Airline passengers have gotten worse',37,67],['Movie audiences have gotten worse',34,20],['Their own manners have gotten better',48,25]];
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-mn-css'))return;var s=document.createElement('style');s.id='nid-mn-css';
 s.textContent='.nid-mn{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-mn .mn-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-mn .mn-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-mn svg{width:100%;height:auto;display:block;overflow:visible}.nid-mn .mn-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}.nid-mn .mn-key{display:flex;flex-wrap:wrap;gap:.3em 1.1em;justify-content:center;margin:0 0 .6em;font:13px '+SERIF+';color:'+MUTED+'}.nid-mn .mn-key i{width:11px;height:11px;border-radius:2px;display:inline-block;margin-right:.35em;vertical-align:-1px}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-mn');var h=document.createElement('p');h.className='mn-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='mn-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='mn-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function key(box,items){var k=document.createElement('div');k.className='mn-key';k.innerHTML=items.map(function(i){return '<span><i style="background:'+i[0]+'"></i>'+i[1]+'</span>';}).join('');[].forEach.call(k.querySelectorAll('span'),function(s){hard(s,'13px');});box.appendChild(k);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}
var SRC='Source: CDC, <a href="https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?Cycle=2017-2020">National Health and Nutrition Examination Survey</a>, 2017–March 2020, adults 18 and older, not pregnant. Weight asked “without clothes or shoes” in a home interview, then measured at the exam.';
var SRC='Source: <a href="https://yougov.com/en-us/articles/56113-most-americans-say-public-behavior-has-gotten-worse-especially-with-phones-and-political-disagreements">YouGov</a> poll of 1,100 U.S. adult citizens, Nov. 25–28, 2026, compared with 10 years ago; margin of error about ±4 points.';

function list(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Phones And Politics Top The List Of Slipping Manners',compact?null:'Share of U.S. adults who say each behavior has gotten worse over the past 10 years');
 var labs=narrow||compact?SHORT:LIST.map(function(r){return r[0];});
 var W=narrow?400:760,L=narrow?150:330,R=46,row=narrow?30:32,top=24,H=top+LIST.length*row+6;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};var bars=[];
 [0,25,50,75,100].forEach(function(v){if(v)svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top-4,y2:H-6,stroke:FAINT}));T(svg,X(v),top-10,v+(v==100?'%':''),{a:'middle',s:11,w:'bold',f:BLACK});});
 LIST.forEach(function(r,i){var y=top+i*row,hi=r[1]>=70;
  T(svg,L-10,y+row/2+4,labs[i],{a:'end',s:narrow?12:13.5,f:INK,w:hi?'bold':'normal'});
  var b=el('rect',{x:L,y:y+5,width:0,height:row-10,fill:hi?GREEN:GRAY});svg.appendChild(b);
  var t=T(svg,X(r[1])+6,y+row/2+5,r[1]+'%',{s:narrow?12.5:14,w:'bold',f:hi?GREEN:DGRAY});t.setAttribute('opacity',0);bars.push([b,t,X(r[1])-L]);});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top-4,y2:H-6,stroke:BLACK,'stroke-width':2}));
 function go(){bars.forEach(function(b,i){setTimeout(function(){b[0].style.transition='width .6s ease';b[0].setAttribute('width',b[2]);b[1].style.transition='opacity .4s ease .4s';b[1].setAttribute('opacity',1);},i*60);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,'No more than 10% said any of these had gotten better. '+SRC);
}

function mirror(box){
 var narrow=box.clientWidth<520;
 frame(box,'Most Say Other People Got Ruder; Few Say They Did','Compared with 10 years ago, share of U.S. adults who say each has gotten…');
 var W=narrow?400:760,L=6,R=6,row=narrow?78:72,top=10,H=top+2*row;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};var segs=[];
 var cols=[GREEN,GRAY,DGRAY],names=['worse','about the same','better'];
 MIRROR.forEach(function(r,i){var y=top+i*row;T(svg,L,y+16,r[0],{s:narrow?14:15.5,w:'bold',f:BLACK});
  var acc=0;[r[1],r[2],r[3]].forEach(function(v,j){var rc=el('rect',{x:X(acc)+(j?1:0),y:y+24,width:0,height:narrow?34:32,fill:cols[j]});svg.appendChild(rc);
   var lab=v>=25?(v+'% '+names[j]):(v>=12&&!narrow?v+'% '+(j==1?'same':names[j]):v+'%');var t=T(svg,X(acc+v/2),y+24+(narrow?22:21),lab,{a:'middle',s:narrow?12.5:14,w:'bold',f:j==1?INK:'#fff'});t.setAttribute('opacity',0);
   segs.push([rc,t,X(acc+v)-X(acc)-(j?1:0)]);acc+=v;});
  T(svg,X(100),y+16,(100-r[1]-r[2]-r[3])+'% not sure',{a:'end',s:12,f:MUTED});});
 seen(svg,function(){segs.forEach(function(s,i){setTimeout(function(){s[0].style.transition='width .7s ease';s[0].setAttribute('width',s[2]);s[1].style.transition='opacity .4s ease .5s';s[1].setAttribute('opacity',1);},i*120);});});
 src(box,SRC);
}

function age(box){
 var narrow=box.clientWidth<520;
 frame(box,'Older Americans Are More Likely To See Decline','Share of U.S. adults under 30 and 65 and older who say…');
 var W=narrow?400:760,L=narrow?10:300,R=24,row=narrow?58:42,top=30,H=top+AGE.length*row+4;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};var anim=[];
 [0,25,50,75,100].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top-6,y2:H-4,stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));T(svg,X(v),top-12,v+(v==100?'%':''),{a:'middle',s:11,w:'bold',f:BLACK});});
 AGE.forEach(function(r,i){var y=top+i*row+(narrow?row-16:row/2),ly=narrow?top+i*row+16:y+4;
  T(svg,narrow?X(0)+4:L-12,ly,r[0],{a:narrow?'start':'end',s:narrow?12.5:13.5,f:INK});
  var a=X(r[1]),b=X(r[2]);var ln=el('line',{x1:a,x2:a,y1:y,y2:y,stroke:GRAY,'stroke-width':4,'stroke-linecap':'round'});svg.appendChild(ln);
  var c1=el('circle',{cx:a,cy:y,r:7,fill:LGREEN,stroke:GREEN,'stroke-width':1.5});var c2=el('circle',{cx:b,cy:y,r:7,fill:GREEN});svg.appendChild(c1);svg.appendChild(c2);
  var left=r[1]<r[2];T(svg,a+(left?-12:12),y+4,r[1]+'%',{a:left?'end':'start',s:12,w:'bold',f:GREEN});T(svg,b+(left?12:-12),y+4,r[2]+'%',{a:left?'start':'end',s:12,w:'bold',f:GREEN});
  if(i==0){T(svg,a,y-12,'Under 30',{a:'middle',s:11.5,w:'bold',f:MUTED});T(svg,b,y-12,'65+',{a:'middle',s:11.5,w:'bold',f:GREEN});}
  c2.setAttribute('cx',a);anim.push([ln,c2,b]);});
 seen(svg,function(){anim.forEach(function(o,i){setTimeout(function(){o[0].style.transition='all .7s ease';o[1].style.transition='all .7s ease';o[0].setAttribute('x2',o[2]);o[1].setAttribute('cx',o[2]);},i*90);});});
 src(box,SRC+' YouGov did not publish the size of each age group.');
}

function boot(){var m={'nid-mn-list':function(b){list(b,false);},'nid-mn-home':function(b){list(b,true);},'nid-mn-mirror':mirror,'nid-mn-age':age};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
