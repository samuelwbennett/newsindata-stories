/* The News in Data: OWID/WHO mental health workers by income group (Dec. 10, 2026).
   Mounts: #nid-mh-dots, #nid-mh-spend, #nid-mh-home */
(function(){
if(window.__nidMh)return;window.__nidMh=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-mh-css'))return;var s=document.createElement('style');s.id='nid-mh-css';
 s.textContent='.nid-mh{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-mh .x-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-mh .x-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-mh svg{width:100%;height:auto;display:block;overflow:visible}.nid-mh .x-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-mh');var h=document.createElement('p');h.className='x-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='x-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='x-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}

var G=[['High income',67],['Upper-middle income',19],['Lower-middle income',2.4],['Low income',1.1]];
var SRC='Source: <a href="https://ourworldindata.org/data-insights/low-income-countries-have-just-one-mental-health-worker-for-every-100000-people">Our World in Data</a> (Hannah Ritchie), from the WHO Mental Health Atlas 2024.';
function dots(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Rich Countries Have 60 Times As Many Mental Health Workers Per Person',compact?null:'Mental health workers per 100,000 people, by World Bank income group. Each dot is one worker.');
 var per=narrow?14:20,r=narrow?7.5:8,sp=narrow?19:21,L=narrow?10:190,W=narrow?400:760;
 var y=narrow?6:10,rowsH=[];var svg=el('svg',{viewBox:'0 0 '+W+' 10'});box.appendChild(svg);var all=[];
 G.forEach(function(g,gi){var hi=gi==0,lo=gi==3,col=lo?GREEN:hi?INK:DGRAY;
  if(narrow){T(svg,L,y+14,g[0]+': '+g[1],{s:15,w:'bold',f:col});y+=26;}else{T(svg,L-14,y+r+5,g[0],{a:'end',s:15,w:'bold',f:col});T(svg,L-14,y+r+23,g[1]+' per 100,000',{a:'end',s:13,f:MUTED});}
  var n=Math.ceil(g[1]);for(var i=0;i<n;i++){var cx=L+r+(i%per)*sp,cy=y+r+Math.floor(i/per)*sp,frac=Math.min(1,g[1]-i);
   if(frac>=1){var c=el('circle',{cx:cx,cy:cy,r:r,fill:col,opacity:0});svg.appendChild(c);all.push(c);}
   else{var cp='mhc'+gi;var d=el('clipPath',{id:cp});d.appendChild(el('rect',{x:cx-r,y:cy-r,width:2*r*frac,height:2*r}));svg.appendChild(d);svg.appendChild(el('circle',{cx:cx,cy:cy,r:r-0.75,fill:'none',stroke:col,'stroke-width':1.5}));var c2=el('circle',{cx:cx,cy:cy,r:r,fill:col,'clip-path':'url(#'+cp+')',opacity:0});svg.appendChild(c2);all.push(c2);}}
  y+=Math.max(narrow?0:40,Math.ceil(n/per)*sp)+(narrow?14:22);});
 svg.setAttribute('viewBox','0 0 '+W+' '+(y-4));
 function go(){all.forEach(function(c,i){c.style.transition='opacity .25s ease '+(i*0.012)+'s';c.setAttribute('opacity',1);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,'Partial dots show fractions. Workers are those counted by the WHO Mental Health Atlas, such as psychiatrists, psychologists and other trained mental health staff. '+SRC);
}
function spend(box){
 var narrow=box.clientWidth<520;
 frame(box,'$66 Vs. 4 Cents A Person For Mental Health Care','Mental health spending per person per year, by income group');
 var W=narrow?400:760,H=narrow?250:230,L=narrow?10:190;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var side=narrow?170:180,sx=narrow?W/2-side/2:L;var big=el('rect',{x:sx,y:10,width:0,height:0,fill:INK});svg.appendChild(big);
 var s2=side*Math.sqrt(0.04/66);var small=el('rect',{x:sx+side+14,y:10+side-Math.max(s2,1.2),width:Math.max(s2,1.2),height:Math.max(s2,1.2),fill:GREEN,opacity:0});
 svg.appendChild(small);
 var t1=T(svg,narrow?W/2:sx+side+40,narrow?side+40:60,'$66 · High income',{a:narrow?'middle':'start',s:17,w:'bold',f:INK});
 var t2=T(svg,narrow?W/2:sx+side+40,narrow?side+64:side+5,'$0.04 · Low income (the green speck)',{a:narrow?'middle':'start',s:17,w:'bold',f:GREEN});
 
 T(svg,narrow?W/2:sx+side+40,narrow?side+86:90,'Square areas are to scale: 1,650 to 1',{a:narrow?'middle':'start',s:13,f:MUTED});
 seen(svg,function(){big.style.transition='all .8s ease';big.setAttribute('width',side);big.setAttribute('height',side);small.style.transition='opacity .4s ease .9s';small.setAttribute('opacity',1);});
 src(box,SRC);
}
function boot(){var m={'nid-mh-dots':function(b){dots(b,false);},'nid-mh-home':function(b){dots(b,true);},'nid-mh-spend':spend};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
