/* The News in Data: Maddison U.S. GDP per capita, 1870–2022 (OWID data insight, Dec. 12, 2026).
   Mounts: #nid-gdp-line, #nid-gdp-eras, #nid-gdp-home */
(function(){
if(window.__nidGdp)return;window.__nidGdp=1;
var GREEN='#007a55',INK='#13241b',MUTED='#5f7268',FAINT='#eef1ef',GRAY='#c5cec9',DGRAY='#8a9690',BLACK='#000',LGREEN='#9fcdb9';
var SERIF='"Times New Roman",Times,serif';
function el(t,a,txt){var n=document.createElementNS('http://www.w3.org/2000/svg',t);for(var k in a)n.setAttribute(k,a[k]);if(txt!=null)n.textContent=txt;return n;}
function T(g,x,y,txt,o){o=o||{};var t=el('text',{x:x,y:y,'text-anchor':o.a||'start','font-size':o.s||13,fill:o.f||INK,'font-family':SERIF,'font-weight':o.w||'normal'},txt);g.appendChild(t);return t;}
function hard(n,size,weight){n.style.setProperty('font-family',SERIF,'important');if(size)n.style.setProperty('font-size',size,'important');if(weight)n.style.setProperty('font-weight',weight,'important');}
function css(){if(document.getElementById('nid-gdp-css'))return;var s=document.createElement('style');s.id='nid-gdp-css';
 s.textContent='.nid-gdp{font-family:'+SERIF+';color:'+INK+';max-width:760px;margin:2em auto;position:relative}.nid-gdp .x-h{font-weight:bold;font-size:1.35em;line-height:1.2;text-align:center;margin:0 0 .25em}.nid-gdp .x-d{text-align:center;color:'+MUTED+';font-size:.95em;margin:0 0 .7em;line-height:1.35}.nid-gdp svg{width:100%;height:auto;display:block;overflow:visible}.nid-gdp .x-src{font-size:.78em;color:'+MUTED+';margin:.7em 0 0;line-height:1.4}';document.head.appendChild(s);}
function frame(box,title,dek){css();box.innerHTML='';box.classList.add('nid-gdp');var h=document.createElement('p');h.className='x-h';h.textContent=title;hard(h,'1.35em','bold');box.appendChild(h);if(dek){var d=document.createElement('p');d.className='x-d';d.textContent=dek;hard(d,'.95em');box.appendChild(d);}}
function src(box,html){var p=document.createElement('p');p.className='x-src';p.innerHTML=html;hard(p,'.78em');box.appendChild(p);}
function seen(node,fn){if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){fn();io.disconnect();}},{threshold:.2});io.observe(node);}else fn();}

var V=[4803, 4919, 4992, 5117, 4965, 5105, 5050, 5099, 5199, 5716, 6256, 6317, 6558, 6559, 6523, 6424, 6472, 6617, 6447, 6706, 6665, 6811, 7324, 6834, 6510, 7160, 6886, 7406, 7427, 7959, 8038, 8770, 8684, 8941, 8664, 9121, 9980, 9951, 8976, 9798, 9637, 9736, 9977, 10108, 9096, 9164, 10222, 9769, 10471, 10450, 10153, 9675, 10010, 11071, 11127, 11150, 11648, 11532, 11451, 11954, 10695, 9931, 8381, 8048, 8667, 9681, 10568, 11295, 10526, 11171, 12005, 13553, 14870, 16050, 16999, 16478, 14822, 14312, 14734, 14197, 15240, 16125, 16444, 16917, 16512, 17370, 17397, 17406, 16946, 17900, 18057, 18175, 18976, 19514, 20360, 21390, 22529, 22842, 23691, 24195, 23958, 24394, 25414, 26602, 26286, 25956, 27058, 28001, 29286, 29949, 29611, 30056, 29210, 30158, 32076, 33023, 33850, 34730, 35863, 36756, 36982, 36464, 37240, 37762, 38807, 39391, 40413, 41723, 43073, 44576, 45886, 45878, 46266, 47158, 48493, 49655, 50490, 50902, 50276, 48453, 49267, 49675, 50436, 51011, 51797, 52808, 53301, 54152, 55455, 56469, 54379, 57523, 58487];var B=0.016735,A0=-22.870802;
var SRC='Source: <a href="https://www.rug.nl/ggdc/historicaldevelopment/maddison/">Maddison Project Database</a> (Bolt and van Zanden, 2024), via <a href="https://ourworldindata.org/data-insights/economic-growth-in-the-united-states-has-been-surprisingly-steady-for-150-years">Our World in Data</a>. GDP per person, adjusted for inflation and price differences, in 2011 international dollars.';
function fmt(v){return '$'+Math.round(v).toLocaleString('en-US');}
function line(box,compact){
 var narrow=box.clientWidth<520;
 frame(box,'U.S. Income Per Person Has Grown About 1.7% A Year Since 1870',compact?null:'GDP per person, adjusted for inflation, on a ratio scale where each step up is a doubling');
 var W=narrow?400:760,L=narrow?50:64,R=narrow?20:30,top=14,H=narrow?330:400,bot=H-30;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);
 var X=function(yr){return L+(yr-1870)/152*(W-L-R);},lo=Math.log(3000),hi=Math.log(72000),Yv=function(v){return bot-(Math.log(v)-lo)/(hi-lo)*(bot-top);};
 [4000,8000,16000,32000,64000].forEach(function(v){svg.appendChild(el('line',{x1:L,x2:W-R,y1:Yv(v),y2:Yv(v),stroke:FAINT,'stroke-width':1}));T(svg,L-8,Yv(v)+4,'$'+(v/1000)+'k',{a:'end',s:12,w:'bold',f:BLACK});});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:bot,stroke:BLACK,'stroke-width':2}));svg.appendChild(el('line',{x1:L,x2:W-R,y1:bot,y2:bot,stroke:BLACK,'stroke-width':2}));
 [1870,1900,1925,1950,1975,2000,2022].forEach(function(yr){if(narrow&&(yr==1925||yr==1975))return;svg.appendChild(el('line',{x1:X(yr),x2:X(yr),y1:bot,y2:bot+5,stroke:BLACK,'stroke-width':2}));T(svg,X(yr),bot+20,yr,{a:'middle',s:12,w:'bold',f:BLACK});});
 var tr=el('line',{x1:X(1870),y1:Yv(Math.exp(A0+B*1870)),x2:X(2022),y2:Yv(Math.exp(A0+B*2022)),stroke:DGRAY,'stroke-width':2,'stroke-dasharray':'6 4'});svg.appendChild(tr);
 var d=V.map(function(v,i){return (i?'L':'M')+X(1870+i).toFixed(1)+' '+Yv(v).toFixed(1);}).join('');var p=el('path',{d:d,fill:'none',stroke:GREEN,'stroke-width':3,'stroke-linejoin':'round'});svg.appendChild(p);
 svg.appendChild(el('circle',{cx:X(1870),cy:Yv(V[0]),r:5,fill:GREEN}));svg.appendChild(el('circle',{cx:X(2022),cy:Yv(V[152]),r:5,fill:GREEN}));
 T(svg,X(1870)+10,Yv(V[0])+22,fmt(V[0])+' in 1870',{s:14,w:'bold',f:GREEN});
 T(svg,X(2022)-4,Yv(V[152])-14,fmt(V[152])+' in 2022',{a:'end',s:14,w:'bold',f:GREEN});
 svg.appendChild(el('line',{x1:W-R-(narrow?150:170),x2:W-R-(narrow?126:146),y1:bot-16,y2:bot-16,stroke:DGRAY,'stroke-width':2,'stroke-dasharray':'6 4'}));T(svg,W-R,bot-12,'1.7% a year trend',{a:'end',s:13,w:'bold',f:DGRAY});
 if(!compact){T(svg,X(1933),Yv(V[63])+20,narrow?'1933: −33%':'1933: 33% below 1929',{a:'middle',s:12.5,f:INK});}
 function go(){var L2=p.getTotalLength();p.style.strokeDasharray=L2;p.style.strokeDashoffset=L2;p.getBoundingClientRect();p.style.transition='stroke-dashoffset 1.8s ease';p.style.strokeDashoffset=0;}
 if(compact)go();else seen(svg,go);
 if(!compact)src(box,'The trend line is a least-squares fit of the log series, 1870–2022. '+SRC);
}
var E=[['1870–1900',1.73],['1900–1929',1.38],['1929–1950',1.16],['1950–1973',2.45],['1973–2000',2.04],['2000–2022',1.11]];
function eras(box){
 var narrow=box.clientWidth<520;
 frame(box,'Growth Was Fastest From 1950 To 1973 And Slowest Since 2000','Average yearly growth in GDP per person, adjusted for inflation, by period');
 var W=narrow?400:760,L=narrow?92:150,R=50,row=40,top=10,H=top+E.length*row+10;
 var svg=el('svg',{viewBox:'0 0 '+W+' '+H});box.appendChild(svg);var X=function(v){return L+v/2.8*(W-L-R);};var bars=[];
 E.forEach(function(r,i){var y=top+i*row,hi=r[1]==2.45;T(svg,L-10,y+row/2+5,r[0],{a:'end',s:14.5,w:hi?'bold':'normal',f:INK});
  var b=el('rect',{x:L,y:y+7,width:0,height:row-14,fill:hi?GREEN:LGREEN});svg.appendChild(b);var t=T(svg,X(r[1])+6,y+row/2+5,r[1].toFixed(1)+'%',{s:14,w:'bold',f:hi?GREEN:INK});t.setAttribute('opacity',0);bars.push([b,t,X(r[1])-L]);});
 svg.appendChild(el('line',{x1:L,x2:L,y1:top,y2:H-8,stroke:BLACK,'stroke-width':2}));
 svg.appendChild(el('line',{x1:X(1.66),x2:X(1.66),y1:top,y2:H-8,stroke:DGRAY,'stroke-dasharray':'4 3','stroke-width':1.5}));T(svg,X(1.66),H+6,'1870–2022: 1.7%',{a:'middle',s:12,w:'bold',f:MUTED});
 seen(svg,function(){bars.forEach(function(b,i){setTimeout(function(){b[0].style.transition='width .55s ease';b[0].setAttribute('width',b[2]);b[1].style.transition='opacity .3s ease .45s';b[1].setAttribute('opacity',1);},i*80);});});
 src(box,'Compound annual growth between the first and last year of each period. '+SRC);
}
function boot(){var m={'nid-gdp-line':function(b){line(b,false);},'nid-gdp-home':function(b){line(b,true);},'nid-gdp-eras':eras};Object.keys(m).forEach(function(id){var b=document.getElementById(id);if(b&&!b.dataset.done){b.dataset.done=1;m[id](b);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();setTimeout(boot,1500);
})();
