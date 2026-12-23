/* Breaking-news banner (site-wide, temporary): Election 2026 live hub. Hidden on the hub itself,
   dismissible for the session, and switches itself off after Nov. 8, 2026. */
(function(){
  try{
    return; /* turned off Nov. 7, 2026 at Samuel's request */
    if(Date.now()>Date.UTC(2026,10,8,7))return;
    if(/^\/election-2026/.test(location.pathname))return;
    if(window.top!==window.self)return;            /* not inside the Squarespace editor preview */
    try{if(sessionStorage.getItem('nidElecBanner')==='x')return;}catch(e){}
    var css='#nid-breaking{position:relative;z-index:99999;pointer-events:auto;background:rgba(19,36,27,.84);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);color:#f4f7f5;font:500 14.5px/1.4 system-ui,-apple-system,"Segoe UI",sans-serif;text-align:center;padding:9px 44px;border-bottom:1px solid rgba(255,255,255,.12)}'+
      '#nid-breaking a{color:#f4f7f5;text-decoration:none}#nid-breaking a:hover u{text-decoration-thickness:2px}#nid-breaking u{text-underline-offset:3px;text-decoration-color:rgba(244,247,245,.55)}'+
      '#nid-breaking .k{display:inline-flex;align-items:center;gap:6px;border:1px solid rgba(255,255,255,.45);color:#fff;font-weight:700;font-size:11.5px;letter-spacing:.1em;padding:2px 8px 2px 7px;border-radius:999px;margin-right:9px;vertical-align:1px}'+
      '#nid-breaking .dot{width:7px;height:7px;border-radius:50%;background:#ef4444;box-shadow:0 0 0 0 rgba(239,68,68,.6);animation:nidbp 1.6s ease-in-out infinite}'+
      '@keyframes nidbp{0%,100%{opacity:1;box-shadow:0 0 0 0 rgba(239,68,68,.55)}50%{opacity:.35;box-shadow:0 0 0 4px rgba(239,68,68,0)}}'+
      '#nid-breaking .d{position:absolute;right:10px;top:50%;transform:translateY(-50%);background:none;border:0;color:rgba(244,247,245,.75);font-size:20px;line-height:1;cursor:pointer;padding:4px 8px}#nid-breaking .d:hover{color:#fff}'+
      '#nid-breaking .lg{display:inline}#nid-breaking .sm{display:none}@media(max-width:640px){#nid-breaking{font-size:13.5px;padding:8px 40px 8px 12px;text-align:left}#nid-breaking .lg{display:none}#nid-breaking .sm{display:inline}}'+
      '@media(prefers-reduced-motion:reduce){#nid-breaking .dot{animation:none}}';
    var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
    var b=document.createElement('div');b.id='nid-breaking';b.setAttribute('role','region');b.setAttribute('aria-label','Breaking news');
    b.innerHTML='<a href="/election-2026"><span class="k"><span class="dot"></span>LIVE</span>'+
      '<span class="lg">Election 2026: Democrats win the House and Senate. See every Senate race and 145 ballot measures. <u>See the data →</u></span>'+
      '<span class="sm">Democrats win the House and Senate <u>→</u></span></a>'+
      '<button class="d" aria-label="Dismiss">×</button>';
    b.querySelector('.d').onclick=function(){b.remove();try{sessionStorage.setItem('nidElecBanner','x');}catch(e){}};
    function put(){if(document.getElementById('nid-breaking'))return;var h=document.querySelector('header#header, header.header, header');if(h){h.insertBefore(b,h.firstChild);}else{document.body.insertBefore(b,document.body.firstChild);}setTimeout(function(){try{window.dispatchEvent(new Event('resize'));}catch(e){}},50);}
    if(document.body)put();else document.addEventListener('DOMContentLoaded',put);
  }catch(e){}
})();
/* Daily top story (added Dec. 8, 2026). The home page hero changes on its own:
   - a story published in the last 24 hours that has a <folder>/home-lead.html becomes the hero;
   - otherwise the hero rotates once a day (Mountain time) through the 7 newest stories that have one.
   Stories are matched to repo folders through more/stories.json (the folder in each story's image URL).
   The hand-built lead in the home page Code Block is the fallback if anything fails.
   To hold a story as the hero, set "pin" in more/stories.json (see PIN below).
   EDIT HERE: SKIP (folders never to rotate in, e.g. live stories that went stale) and POOL. */
(function(){
if(location.pathname!=='/'&&location.pathname!=='')return;
var BASE='https://stories.thenewsindata.com/',POOL=7,SKIP=['storm','groundstop','outages'];
var lead=document.querySelector('.nid .lead')||document.querySelector('.lead');
if(!lead){window.__nidHero=Promise.resolve();return;}
var st=document.createElement('style');st.textContent='.nid .lead,.lead{transition:opacity .35s ease}';document.head.appendChild(st);
lead.style.opacity='0';var shown=false;function show(el){if(shown)return;shown=true;(el||lead).style.opacity='1';}
setTimeout(function(){show(document.querySelector('.nid .lead')||lead);},2500);
function dayKey(){try{var f=new Intl.DateTimeFormat('en-CA',{timeZone:'America/Denver',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date());return Math.floor(Date.parse(f+'T00:00:00Z')/864e5);}catch(e){return Math.floor(Date.now()/864e5);}}
function getJSON(u,o){return fetch(u,o).then(function(r){if(!r.ok)throw 0;return r.json();});}
window.__nidHero=Promise.all([getJSON('/stories?format=json',{credentials:'same-origin'}),getJSON(BASE+'more/stories.json?d='+dayKey(),{cache:'no-store'})]).then(function(a){
  var items=a[0].items||[],map={};
  (a[1].stories||[]).forEach(function(x){var m=(x.image||'').match(/stories\.thenewsindata\.com\/([^\/]+)\//);if(m)map[x.slug]=m[1];});
  var cands=items.filter(function(i){return map[i.urlId]&&SKIP.indexOf(map[i.urlId])<0;}).slice(0,POOL+3);
  if(!cands.length)throw 0;
  var pick=(Date.now()-cands[0].publishOn<864e5)?0:(dayKey()%Math.min(POOL,cands.length));
  /* PIN: set "pin":{"slug":"...","until":"YYYY-MM-DDTHH:MM:SS-07:00"} in more/stories.json to hold a story as the hero.
     It can also be a list of those; the first one that is published and hasn't expired is used, so pins can follow one another. */
  var pin=[].concat(a[1].pin||[]).filter(function(p){return p&&p.slug&&map[p.slug]&&(!p.until||Date.now()<Date.parse(p.until))&&items.some(function(i){return i.urlId===p.slug;});})[0];if(pin){
    var pi=-1;cands.forEach(function(c,k){if(c.urlId===pin.slug)pi=k;});
    if(pi<0){var it=items.filter(function(i){return i.urlId===pin.slug;})[0];if(it){cands.unshift(it);pi=0;}}
    if(pi>=0)pick=pi;}
  function tryAt(k,n){if(n>=cands.length)throw 0;var c=cands[k%cands.length];
    return fetch(BASE+map[c.urlId]+'/home-lead.html?d='+dayKey(),{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.text();}).then(function(h){
      if(h.indexOf(c.urlId)<0)throw 0;return h;}).catch(function(){return tryAt(k+1,n+1);});}
  return tryAt(pick,0);
}).then(function(h){
  var cur=lead.querySelector('a[href*="/stories/"]'),wrap=document.createElement('div');wrap.innerHTML=h;
  var nl=wrap.querySelector('.lead');if(!nl)throw 0;
  var nh=(nl.querySelector('a[href*="/stories/"]')||{}).getAttribute&&nl.querySelector('a[href*="/stories/"]').getAttribute('href');
  if(cur&&nh&&cur.getAttribute('href')===nh){show();return;}
  nl.style.opacity='0';lead.parentNode.replaceChild(nl,lead);
  [].forEach.call(wrap.querySelectorAll('script[src]'),function(s){var n=document.createElement('script');n.src=s.src;document.body.appendChild(n);});
  /* drop the old hero's script tag so it doesn't mount into nothing */
  requestAnimationFrame(function(){show(nl);});
}).catch(function(){show();});
})();
/* Home page "Latest" grid: fills the cards with the newest published stories,
   so every new story lands on the home page automatically. The hand-built cards
   in the home page Code Block stay as the fallback if the feed can't load.
   Loaded site-wide (Settings > Developer tools > Code injection > Footer); runs on the home page only. */
(function(){
if(location.pathname!=='/'&&location.pathname!=='')return;
var N=4;
function strip(h){var d=document.createElement('div');d.innerHTML=h||'';return (d.textContent||'').replace(/\s+/g,' ').trim();}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function run(){
  var first=document.querySelector('.grid a.story');
  if(!first)return;
  var grid=first.parentElement;
  /* The top story (hero) is the first link on the page that points to a story. */
  var hero=null;
  [].some.call(document.querySelectorAll('a[href*="/stories/"]'),function(a){
    if(grid.contains(a))return false; hero=a.getAttribute('href').split('?')[0].replace(/\/$/,'').split('/').pop(); return true;});
  fetch('/stories?format=json',{credentials:'same-origin'}).then(function(r){return r.json();}).then(function(j){
    var items=(j.items||[]).filter(function(i){return i.urlId&&i.urlId!==hero&&i.assetUrl;}).slice(0,N);
    if(items.length<N)return;
    grid.innerHTML=items.map(function(i){
      var cat=(i.categories&&i.categories[0])||'Stories';
      var dek=strip(i.excerpt);
      return '<a class="story" href="/stories/'+esc(i.urlId)+'"><div class="viz"><img src="'+esc(i.assetUrl)+'?format=750w" alt="Chart: '+esc(i.title)+'" loading="lazy"></div>'+
        '<p class="cat">'+esc(cat)+'</p><h3>'+esc(i.title)+'</h3>'+(dek?'<p>'+esc(dek)+'</p>':'')+'</a>';
    }).join('');
  }).catch(function(){});
}
function go(){(window.__nidHero||Promise.resolve()).then(run,run);}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
/* Hero spacing guard: when the top story stacks (button above the chart),
   keep a clear gap between "Read the story" and the chart card. */
(function(){
if(location.pathname!=='/'&&location.pathname!=='')return;
function fix(){var l=document.querySelector('.nid .lead');if(!l)return;
  var a=l.querySelector('a.more'),p=l.querySelector('.poster');if(!a||!p)return;
  var gap=p.getBoundingClientRect().top-a.getBoundingClientRect().bottom;
  if(gap>=-200&&gap<24){p.style.marginTop=(parseFloat(getComputedStyle(p).marginTop)||0)+(28-Math.max(gap,0))+'px';}}
function run(){fix();setTimeout(fix,800);setTimeout(fix,2500);}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
window.addEventListener('resize',function(){var l=document.querySelector('.nid .lead .poster');if(l){l.style.marginTop='';}fix();});
})();
/* Instagram follow band (home page) and follow card (end of every story): social/ig.js */
(function(){
  if(window.top!==window.self)return;
  var s=document.createElement('script');s.src='https://stories.thenewsindata.com/social/ig.js';s.defer=true;
  (document.body||document.head).appendChild(s);
})();
/* YouTube: home section, story card, Videos page section and the Videos nav link: social/yt.js */
(function(){
  if(window.top!==window.self)return;
  var s=document.createElement('script');s.src='https://stories.thenewsindata.com/social/yt.js?v=2';s.defer=true;
  (document.body||document.head).appendChild(s);
})();
/* Play band (home page, under the top story): play/home-band.js */
(function(){
  if(window.top!==window.self)return;
  var s=document.createElement('script');s.src='https://stories.thenewsindata.com/play/home-band.js?v=2';s.defer=true;
  (document.body||document.head).appendChild(s);
})();
/* Play card on every story page, after the first chart: play/story-card.js */
(function(){
  if(window.top!==window.self)return;
  if(!/^\/stories\/[^\/]+/.test(location.pathname))return;
  var s=document.createElement('script');s.src='https://stories.thenewsindata.com/play/story-card.js?v=2';s.defer=true;
  (document.body||document.head).appendChild(s);
})();

/* Phone menu (all pages): more/mobile-nav.js — full-screen section menu replacing the broken Squarespace overlay */
(function(){
  if(window.top!==window.self)return;
  var s=document.createElement('script');s.src='https://stories.thenewsindata.com/more/mobile-nav.js?v=1';s.defer=true;
  (document.body||document.head).appendChild(s);
})();

/* Email signup links (all pages): "Get it by email" (vote widget) and "Get new charts by email" (phone menu)
   point at /#get-in-touch, which didn't exist. Tag the footer newsletter block with that id and scroll to it
   on the current page instead of jumping to the home page. */
(function(){
  if(window.top!==window.self)return;
  function blk(){var f=document.querySelector('footer .newsletter-form')||document.querySelector('.newsletter-form');
    if(!f)return null;var b=f.closest('.sqs-block')||f;if(!document.getElementById('get-in-touch'))b.id='get-in-touch';return b;}
  function go(){var b=blk();if(!b)return false;b.scrollIntoView({behavior:'smooth',block:'center'});
    var i=b.querySelector('input[type=email],input');if(i)setTimeout(function(){try{i.focus({preventScroll:true})}catch(e){}},600);return true;}
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href$="#get-in-touch"]');
    if(!a)return;if(go()){e.preventDefault();try{history.replaceState(null,'',location.pathname+location.search+'#get-in-touch')}catch(x){}
      var m=document.querySelector('.nmn-open,.nmn.on');if(m)m.classList.remove('on','nmn-open');document.documentElement.classList.remove('nmn-lock');document.body.classList.remove('nmn-lock');}},true);
  function boot(){blk();if(location.hash==='#get-in-touch'){var n=0;(function t(){if(go()||++n>20)return;setTimeout(t,300)})();}}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
})();
