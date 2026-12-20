/* The News in Data: YouGov: is a cancer cure likely in your lifetime (Dec. 19, 2026). Mounts: #nid-cure-trend, #nid-cure-age, #nid-cure-ai, #nid-cure-test, #nid-cure-home */
(function(){
if(window.__nidCure)return;window.__nidCure=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-cure-css'))return;var s=document.createElement('style');s.id='nid-cure-css';
 s.textContent='.nid-cure{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-cure .x-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-cure .x-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-cure svg{width:100%;height:auto;display:block;overflow:visible}.nid-cure .x-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-cure');var h=document.createElement('p');h.className='x-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='x-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='x-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}


var SRC='Source: <a href="https://yougov.com/en-us/articles/56211-nearly-half-of-americans-say-a-cure-for-cancer-is-likely-in-their-lifetime">YouGov</a>, online survey of 5,814 U.S. adults, Dec. 16–17, 2026, margin of error ±1.6 points; subgroups have larger margins.';
function hbars(box,rows,opt){
 var narrow=box.clientWidth<520,W=narrow?400:760,L=narrow?132:190,R=46,row=opt.row||34,gap=opt.gap||0,top=6;var n=rows.length,hd=rows.filter(function(r){return r.h;}).length;var H=top+n*row+hd*gap+8;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/opt.max*(W-L-R);};var bs=[],y=top;
 rows.forEach(function(r){if(r.h){T(svg,4,y+gap-8,r.h.toUpperCase(),{s:11.5,w:'bold',f:MUTED});y+=gap;}
  T(svg,L-10,y+row/2+5,r[0],{a:'end',s:narrow?13.5:15,w:r.b?'bold':'normal'});svg.appendChild(el('line',{x1:L,x2:L,y1:y,y2:y+row,stroke:BLACK,'stroke-width':2}));var b=el('rect',{x:L,y:y+5,width:0,height:row-10,fill:r.c||GREEN});svg.appendChild(b);var t=T(svg,X(r[1])+6,y+row/2+5,r[1]+'%',{s:14.5,w:'bold',f:r.c==LGREEN?INK:(r.c||GREEN)});t.setAttribute('opacity',0);bs.push([b,t,X(r[1])-L]);y+=row;});
 seen(svg,function(){bs.forEach(function(b,i){setTimeout(function(){b[0].style.transition='width .5s';b[0].setAttribute('width',b[2]);b[1].style.transition='opacity .3s .4s';b[1].setAttribute('opacity',1);},i*60);});});
}
function trend(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'47% Expect A Cancer Cure In Their Lifetime, Up From 36% In 2021',compact?null:'Share of U.S. adults who say a cure for cancer is very or somewhat likely in their lifetime');
 var P=[['June 2019*',55,1],['March 2021',36,0],['Dec. 2026',47,0]];
 var W=narrow?400:760,H=narrow?260:310,top=30,bot=H-30,L=20,R=20;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var defs=el('defs',{});var pt=el('pattern',{id:'nidcure-h',width:7,height:7,patternUnits:'userSpaceOnUse',patternTransform:'rotate(45)'});pt.appendChild(el('rect',{width:7,height:7,fill:'#cfe6dc'}));pt.appendChild(el('line',{x1:0,y1:0,x2:0,y2:7,stroke:GREEN,'stroke-width':2.5}));defs.appendChild(pt);svg.appendChild(defs);
 var cw=(W-L-R)/3,bw=cw*(narrow?.56:.46),Y=function(v){return bot-v/60*(bot-top);};var bs=[];
 P.forEach(function(p,i){var cx=L+cw*i+cw/2;var r=el('rect',{x:cx-bw/2,y:bot,width:bw,height:0,fill:p[2]?'url(#nidcure-h)':(i==2?GREEN:LGREEN)});svg.appendChild(r);var t=T(svg,cx,Y(p[1])-9,p[1]+'%',{a:'middle',s:narrow?22:26,w:'bold',f:i==2?GREEN:INK});t.setAttribute('opacity',0);bs.push([r,t,Y(p[1])]);T(svg,cx,bot+22,p[0],{a:'middle',s:narrow?14:16,w:'bold',f:BLACK});});
 svg.appendChild(el('line',{x1:L,x2:W-R,y1:bot,y2:bot,stroke:BLACK,'stroke-width':2}));
 function go(){bs.forEach(function(b,i){setTimeout(function(){b[0].style.transition='all .6s ease';b[0].setAttribute('y',b[2]);b[0].setAttribute('height',bot-b[2]);b[1].style.transition='opacity .3s .5s';b[1].setAttribute('opacity',1);},i*200);});}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,'“Likely” combines very and somewhat likely. *The June 2019 poll used slightly different wording and ran the day after Joe Biden, then a candidate, promised to cure cancer. '+SRC+' Earlier results from YouGov polls in June 2019 and March 2021.');
}
function age(box){
 var narrow=box.clientWidth<520;
 frame(box,'Most Adults Under 50 Expect A Cure; Most 50 And Older Don’t','Is a cure for cancer likely in your lifetime? Dec. 2026');
 var C=[['Likely',GREEN],['Unlikely',DGRAY],['Not sure',GRAY]],R=[['All adults',47,40,13],['Under 50',53,31,16],['50 and older',41,50,9]];
 var W=narrow?400:760,L=narrow?96:130,Rr=10,top=36,row=56,H=top+R.length*row+4;var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/100*(W-L-Rr);};
 C.forEach(function(c,i){var x=L+i*(narrow?92:120);svg.appendChild(el('rect',{x:x,y:4,width:14,height:14,fill:c[1]}));T(svg,x+20,16,c[0],{s:13.5,w:'bold'});});var segs=[];
 R.forEach(function(d,i){var y=top+i*row;T(svg,L-10,y+row/2+3,d[0],{a:'end',s:narrow?13.5:15,w:'bold',f:BLACK});var acc=0;for(var k=1;k<=3;k++){var v=d[k],x0=X(acc),x1=X(acc+v);var r=el('rect',{x:x0,y:y+8,width:Math.max(0,x1-x0-2),height:row-18,fill:C[k-1][1],opacity:0});svg.appendChild(r);segs.push(r);if(v>=8){var t=T(svg,(x0+x1)/2,y+row/2+5,v+'%',{a:'middle',s:narrow?14:16,w:'bold',f:k<3?'#fff':INK});t.setAttribute('opacity',0);segs.push(t);}acc+=v;}});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:H-2,stroke:BLACK,'stroke-width':2}));
 seen(svg,function(){segs.forEach(function(s,i){s.style.transition='opacity .4s ease '+(i*0.05)+'s';s.setAttribute('opacity',1);});});
 src(box,'“Likely” combines very and somewhat likely; “unlikely” combines not very and not at all likely. “Not sure” is the remainder. '+SRC);
}
function ai(box){
 frame(box,'Men And College Graduates Are Likelier To Say AI Will Help','Share who say AI makes a cure for cancer more likely');
 hbars(box,[{0:'All adults',1:35,b:1,c:GREEN,h:'Overall'},{0:'Men',1:42,c:GREEN,h:'Gender'},{0:'Women',1:28,c:LGREEN},{0:'College graduates',1:44,c:GREEN,h:'Education'},{0:'No college degree',1:30,c:LGREEN}],{max:60,row:32,gap:26});
 src(box,'Overall, 34% say AI makes a cure neither more nor less likely and 12% say less likely. '+SRC);
}
function test(box){
 frame(box,'77% Would Take A Cancer Screening Blood Test If Offered','Share of U.S. adults, by age');
 hbars(box,[{0:'All adults',1:77,b:1,h:'Would take the test'},{0:'50 and older',1:81,c:LGREEN},{0:'Under 50',1:73,c:LGREEN},{0:'All adults',1:77,b:1,h:'Insurers should be required to cover it'},{0:'50 and older',1:84,c:LGREEN},{0:'Under 50',1:69,c:LGREEN}],{max:100,row:32,gap:30});
 src(box,'The question described a cancer screening blood test approved by the FDA for adults 50 and older. 11% would not take it; 7% say insurers should not be required to cover it. '+SRC);
}
function boot(){var m={'nid-cure-trend':function(b){trend(b,false);},'nid-cure-home':function(b){trend(b,true);},'nid-cure-age':age,'nid-cure-ai':ai,'nid-cure-test':test};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
