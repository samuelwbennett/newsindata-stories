/* The News in Data: Pew religion among Democrats vs Republicans, NPORS 2026 (Dec. 16, 2026).
   Mounts: #nid-rl-dots, #nid-rl-dist, #nid-rl-home */
(function(){
if(window.__nidRl)return;window.__nidRl=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-rl-css'))return;var s=document.createElement('style');s.id='nid-rl-css';
 s.textContent='.nid-rl{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-rl .x-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-rl .x-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-rl svg{width:100%;height:auto;display:block;overflow:visible}.nid-rl .x-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-rl');var h=document.createElement('p');h.className='x-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='x-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='x-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}


var SRC='Source: <a href="https://www.pewresearch.org/short-reads/2026/12/16/the-religious-left-a-look-at-religion-among-democrats/">Pew Research Center</a>, 2026 National Public Opinion Reference Survey, Jan. 30–June 18, 2026, margin of error ±1.8 points for all adults. Democrats and Republicans include those who lean toward each party. White and Black adults are not Hispanic; Hispanics are of any race.';
var M=['Religiously affiliated','Religion is very important','Pray daily','Attend services monthly or more'];
var G=[['Republicans',[79,53,54,41],'#b5443b'],['Black Democrats',[79,66,69,41],'#0d5f40'],['Hispanic Democrats',[69,39,43,30],'#56a683'],['All Democrats',[62,35,39,26],'#2b5c8a'],['White Democrats',[54,23,27,18],'#9fb8cf']];
function dots(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'Black Democrats Match Or Exceed Republicans On Every Measure Of Religion',compact?null:'Share of U.S. adults, by party and, among Democrats, by race and ethnicity');
 var W=narrow?400:760,L=narrow?14:230,R=24,top=narrow?96:64,row=narrow?72:62,H=top+M.length*row+(compact?0:4);
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};
 G.forEach(function(g,i){var x=narrow?14+(i%3)*128:[20,150,300,465,600][i],y=narrow?16+Math.floor(i/3)*22:16;svg.appendChild(el('circle',{cx:x+6,cy:y-4,r:7,fill:g[2]}));T(svg,x+17,y+1,g[0],{s:13,w:'bold',f:INK});});
 [0,25,50,75,100].forEach(function(v){svg.appendChild(el('line',{x1:X(v),x2:X(v),y1:top-10,y2:H-6,stroke:v?FAINT:BLACK,'stroke-width':v?1:2}));if(!narrow||v%50==0)T(svg,X(v),top-16,v+'%',{a:'middle',s:12,w:'bold',f:BLACK});});
 var ds=[];M.forEach(function(m,j){var y=top+j*row+(narrow?38:row/2);if(narrow)T(svg,L,y-20,m,{s:14,w:'bold',f:INK});else T(svg,L-14,y+5,m,{a:'end',s:14.5,w:'bold',f:INK});
  var vs=G.map(function(g){return g[1][j];});svg.appendChild(el('line',{x1:X(Math.min.apply(null,vs)),x2:X(Math.max.apply(null,vs)),y1:y,y2:y,stroke:GRAY,'stroke-width':3}));
  G.slice().reverse().forEach(function(g){var c=el('circle',{cx:X(50),cy:y,r:9,fill:g[2],stroke:'#fff','stroke-width':1.5,opacity:0});c.__x=X(g[1][j]);c.appendChild(el('title',{},g[0]+': '+g[1][j]+'%'));svg.appendChild(c);ds.push(c);});
  var bd=G[1][1][j],rp=G[0][1][j];T(svg,X(Math.max(bd,rp))+14,y+5,(bd===rp?bd+'%':bd+'% vs. '+rp+'%'),{s:12.5,w:'bold',f:'#0d5f40'});});
 function go(){ds.forEach(function(c,i){c.style.transition='all .7s ease '+(i*0.02)+'s';c.setAttribute('cx',c.__x);c.setAttribute('opacity',1);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,'Labels show Black Democrats vs. Republicans. Hover over a dot for its value. Asian Democrats are not shown because the sample is too small. '+SRC);
}
function dist(box){
 var narrow=box.clientWidth<520;
 frame(box,'58% Of Democrats Seldom Or Never Attend Religious Services','How often U.S. adults attend services, pray and value religion, by party');
 var P=[['Attend services',['Monthly or more','A few times a year','Seldom or never'],[[26,15,58],[41,16,42]]],['Pray',['Daily','Weekly or monthly','Seldom or never'],[[39,20,41],[54,22,24]]],['Religion is',['Very important','Somewhat important','Not too or not at all'],[[35,23,42],[53,24,23]]]];
 var C=['#0d5f40','#93c8ae','#d8dedb'];var W=narrow?400:760,L=narrow?100:130,R=8,row=34,block=row*2+66,H=P.length*block+8;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-R);};var segs=[];
 P.forEach(function(p,i){var y0=i*block;T(svg,0,y0+16,p[0].toUpperCase(),{s:12.5,w:'bold',f:MUTED});var lx=0;p[1].forEach(function(n,k){svg.appendChild(el('rect',{x:lx,y:y0+26,width:12,height:12,fill:C[k]}));var t=T(svg,lx+16,y0+36,n,{s:12.5,w:'bold',f:INK});lx+=n.length*6.6+34;});
  ['Democrats','Republicans'].forEach(function(nm,j){var y=y0+46+j*row;T(svg,L-10,y+row/2+3,nm,{a:'end',s:14,w:'bold',f:INK});var acc=0;p[2][j].forEach(function(v,k){var x0=X(acc),x1=X(acc+v);var r=el('rect',{x:x0,y:y+4,width:Math.max(0,x1-x0-2),height:row-8,fill:C[k],opacity:0});svg.appendChild(r);segs.push(r);var t=T(svg,(x0+x1)/2,y+row/2+5,v+'%',{a:'middle',s:14,w:'bold',f:k==0?'#fff':INK});t.setAttribute('opacity',0);segs.push(t);acc+=v;});});});
 seen(svg,function(){segs.forEach(function(s,i){s.style.transition='opacity .35s ease '+(i*0.03)+'s';s.setAttribute('opacity',1);});});
 src(box,'Rows may not add to 100% because of rounding and nonresponse. '+SRC);
}
function boot(){var m={'nid-rl-dots':function(b){dots(b,false);},'nid-rl-home':function(b){dots(b,true);},'nid-rl-dist':dist};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
