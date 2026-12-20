/* The News in Data: YouGov: tech kids ask for vs. what parents plan to give (Dec. 19, 2026). Mounts: #nid-kt-gap, #nid-kt-worry, #nid-kt-hear, #nid-kt-home */
(function(){
if(window.__nidKt)return;window.__nidKt=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-kt-css'))return;var s=document.createElement('style');s.id='nid-kt-css';
 s.textContent='.nid-kt{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-kt .x-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-kt .x-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-kt svg{width:100%;height:auto;display:block;overflow:visible}.nid-kt .x-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-kt');var h=document.createElement('p');h.className='x-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='x-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='x-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}


var SRC='Source: <a href="https://yougov.com/en-us/articles/56190-what-tech-do-kids-want-this-holiday-season-and-what-do-parents-plan-to-give">YouGov</a>, online survey of 550 U.S. parents of children under 18, Dec. 13–14, 2026. YouGov did not report a margin of error.';
var I=[['Smartphone',33,18],['Earbuds or headphones',31,27],['Tablet',31,23],['Home gaming console',29,20],['Handheld gaming device',26,19],['Laptop or desktop',26,18],['Robot toy',21,16],['Smartwatch or fitness tracker',19,15],['VR or mixed-reality headset',19,8],['Digital or instant camera',18,14],['3D printer',17,11],['Smart speaker',17,13],['Coding or robotics kit',15,16],['E-reader',13,12],['Drone',12,9]];
function gap(box,compact){
 var narrow=box.clientWidth<520,rows=compact?I.slice(0,9):I;
 frame(box,'Kids Ask For More Tech Than Parents Plan To Give',compact?null:'Share of parents whose child asked for each item, and share who plan to give it');
 var W=narrow?400:760,L=narrow?170:230,R=narrow?52:60,row=narrow?27:30,top=34,H=top+rows.length*row+28;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/40*(W-L-R);};
 svg.appendChild(el('circle',{cx:L+6,cy:12,r:6,fill:GRAY,stroke:DGRAY}));T(svg,L+16,17,narrow?'Asked for':'Child asked for it',{s:13.5,w:'bold',f:MUTED});svg.appendChild(el('circle',{cx:L+(narrow?100:170),cy:12,r:6,fill:GREEN}));T(svg,L+(narrow?110:180),17,narrow?'Plan to give':'Parent plans to give it',{s:13.5,w:'bold',f:GREEN});
 [0,10,20,30,40].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top-4,y2:H-24,stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));T(svg,X(v),H-8,v+'%',{a:'middle',s:12,w:'bold',f:BLACK});});
 var an=[];rows.forEach(function(d,i){var y=top+i*row+row/2,vr=d[0].indexOf('VR')==0;T(svg,L-10,y+5,narrow?d[0].replace('VR or mixed-reality headset','VR/mixed-reality headset').replace('Smartwatch or fitness tracker','Smartwatch/fitness tracker'):d[0],{a:'end',s:narrow?11.5:14,w:vr?'bold':'normal'});
  var ln=el('line',{x1:X(d[1]),x2:X(d[1]),y1:y,y2:y,stroke:vr?GREEN:GRAY,'stroke-width':vr?4:3});svg.appendChild(ln);svg.appendChild(el('circle',{cx:X(d[1]),cy:y,r:6,fill:GRAY,stroke:DGRAY}));var g=el('circle',{cx:X(d[1]),cy:y,r:6.5,fill:GREEN});svg.appendChild(g);
  var lo=Math.min(d[1],d[2]),hi=Math.max(d[1],d[2]);var t1=T(svg,X(hi)+10,y+5,d[1]+'% / '+d[2]+'%',{s:narrow?11:12.5,w:'bold',f:vr?GREEN:INK});t1.setAttribute('opacity',0);an.push([ln,g,X(d[2]),t1]);});
 function go(){an.forEach(function(a,i){setTimeout(function(){a[0].style.transition='all .5s';a[0].setAttribute('x2',a[2]);a[1].style.transition='all .5s';a[1].setAttribute('cx',a[2]);a[3].style.transition='opacity .3s .4s';a[3].setAttribute('opacity',1);},i*50);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,'Labels show asked for / plan to give. “Plan to give” includes items the child did not ask for. 15% of parents said their child asked for no tech items. '+SRC);
}
function simple(box,title,dek,rows,note){
 frame(box,title,dek);var narrow=box.clientWidth<520,W=narrow?400:760,L=narrow?205:250,R=46,row=30,H=rows.length*row+10;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/70*(W-L-R);};var bs=[];
 rows.forEach(function(r,i){var y=4+i*row;T(svg,L-10,y+row/2+5,r[0],{a:'end',s:narrow?11.5:14.5,w:i==0?'bold':'normal'});var b=el('rect',{x:L,y:y+5,width:0,height:row-10,fill:i==0?GREEN:LGREEN});svg.appendChild(b);var t=T(svg,X(r[1])+6,y+row/2+5,r[1]+'%',{s:14,w:'bold',f:i==0?GREEN:INK});t.setAttribute('opacity',0);bs.push([b,t,X(r[1])-L]);});
 svg.appendChild(el('line',{x1:L,x2:L,y1:2,y2:H-4,stroke:BLACK,'stroke-width':2}));
 seen(svg,function(){bs.forEach(function(b,i){setTimeout(function(){b[0].style.transition='width .5s';b[0].setAttribute('width',b[2]);b[1].style.transition='opacity .3s .4s';b[1].setAttribute('opacity',1);},i*50);});});
 src(box,(note||'')+SRC);
}
function worry(box){simple(box,'Screen Time Tops Parents’ Worries About Tech Gifts','Share of parents with each concern about giving tech',[['Too much screen time',61],['Cost',48],['Online safety',46],['Privacy or data',40],['Not age-appropriate',39],['Distraction from school or activities',38],['Child already has something similar',26],['Child may lose interest',20]]);}
function hear(box){simple(box,'Kids Hear About Gifts From Friends More Than From YouTube','Where parents say their child heard about the items they want',[['Friends or classmates',46],['YouTube',35],['School',27],['TV or online ads',24],['Siblings or other family',21],['TikTok, Instagram or other social media',21],['TV shows, films or streaming',19],['Video games or gaming platforms',18],['Online shopping sites or apps',15],['Stores',14]],'10% were not sure. ');}
function boot(){var m={'nid-kt-gap':function(b){gap(b,false);},'nid-kt-home':function(b){gap(b,true);},'nid-kt-worry':worry,'nid-kt-hear':hear};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
