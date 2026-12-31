/* The News in Data on YouTube (added Nov. 29, 2026). Loaded on every page by more/home.js.
   - Home page: a "Watch" section with the newest video, right after the Instagram band.
   - Every story page: a video card before the Instagram card. A story with its own video shows that one.
   - Videos page (/videos): a YouTube section between the page intro and the Reels grid.
   - Computer-screen nav: adds "Videos" next to Play, with a hover panel (the nav itself is in
     Squarespace Code Injection, see the project doc claude/nav.js).
   EDIT HERE: add each new YouTube video at the TOP of YT. The first entry is the one featured everywhere. */
(function(){
if(window.top!==window.self)return;
if(window.__nidYT)return; window.__nidYT=1;
var CHANNEL='https://www.youtube.com/channel/UCx8lDIcLH8i2UcVhasDKVcg';
var WEB='https://stories.thenewsindata.com/social/web/';
var YT=[
  {id:'0o-OZrL4_Po',len:'1:17',
   t:'How Often Roughing Gets Called Depends On The NFL Ref',
   d:'We counted roughing the passer flags for 16 of this season\u2019s refs since 2018, then checked 12 kinds of foul, the playoffs and all 32 teams.',
   s:'some-nfl-refs-call-roughing-the-passer-twice-as-often-as-others',
   img:'yt-0o-OZrL4_Po.jpg'},
  {id:'wyD4hOgyo-4',len:'1:18',
   t:'Fauci Warned Congress About Measles In 2019, Then Came 5,838 Cases',
   d:'In 2019, Fauci and the CDC told Congress how contagious measles is. We cut their testimony against our charts of falling kindergarten vaccination and this year\u2019s record caseload.',
   s:'fewer-americans-call-childhood-vaccines-important-than-in-2001-and-kindergarten-measles-shots-are-at-a-record-low',
   img:'yt-wyD4hOgyo-4.jpg'},
  {id:'aOdKCACfcsw',len:'1:17',
   t:'Experts Warned Congress About 100,000 Satellites, Then The FCC Approved 1 Million',
   d:'In 2022, satellite experts told Congress that orbit was getting crowded. We cut their testimony against our charts of every satellite ever launched.',
   s:'spacex-can-now-launch-1-million-satellites-35-times-as-many-as-have-been-launched-since-sputnik',
   img:'yt-aOdKCACfcsw.jpg'}
];
window.NID_YT=YT; window.NID_YT_CHANNEL=CHANNEL;
var SF='-apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue",Helvetica,Arial,sans-serif',TNR='"Times New Roman",Times,serif';
var PLAYI='<svg viewBox="0 0 68 48" width="68" height="48" aria-hidden="true"><path d="M66.5 7.7a8.5 8.5 0 0 0-6-6C55.3.3 34 .3 34 .3s-21.3 0-26.5 1.4a8.5 8.5 0 0 0-6 6C.1 12.9.1 24 .1 24s0 11.1 1.4 16.3a8.5 8.5 0 0 0 6 6C12.7 47.7 34 47.7 34 47.7s21.3 0 26.5-1.4a8.5 8.5 0 0 0 6-6C67.9 35.1 67.9 24 67.9 24s0-11.1-1.4-16.3z" fill="#007a55"/><path d="M27 34.3 45 24 27 13.7z" fill="#fff"/></svg>';
var YTI='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9L15.5 12z" fill="currentColor"/></svg>';

function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function track(k){try{if(window.nidAct)window.nidAct(k);}catch(e){}}
function watch(v){return 'https://www.youtube.com/watch?v='+v.id;}

var CSS=[
'.nyt{--g:#007a55;--ink:#13241b;--sub:#5f7268;--paper:#fbfcfa;font-family:'+SF+';color:var(--ink);box-sizing:border-box}',
'.nyt *{box-sizing:border-box}',
'.nyt a{text-decoration:none!important}',
/* the player: our thumbnail until tapped, then the YouTube iframe (no YouTube scripts load before that) */
'.nyt-p{position:relative;display:block;width:100%;aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:#08130e;cursor:pointer;border:0;padding:0;box-shadow:0 18px 40px rgba(19,36,27,.18)}',
'.nyt-p img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s ease}',
'.nyt-p:hover img{transform:scale(1.03)}',
'.nyt-p .pl{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);transition:transform .2s ease;filter:drop-shadow(0 6px 14px rgba(0,0,0,.35))}',
'.nyt-p:hover .pl{transform:translate(-50%,-50%) scale(1.08)}',
'.nyt-p .ln{position:absolute;right:10px;bottom:10px;background:rgba(0,0,0,.78);color:#fff;font-size:13px;font-weight:600;border-radius:5px;padding:2px 7px}',
'.nyt-p:focus-visible{outline:3px solid #7fc4a6;outline-offset:3px}',
'.nyt-p iframe{position:absolute;inset:0;width:100%;height:100%;border:0}',
'.nyt .k{display:inline-flex;align-items:center;gap:8px;font-size:12.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--g)!important;margin:0 0 12px!important;line-height:1.2!important}',
'.nyt .k i{width:8px;height:8px;border-radius:50%;background:#e0a91b;animation:nytp 1.8s ease-in-out infinite}',
'@keyframes nytp{0%,100%{opacity:1}50%{opacity:.3}}',
'.nyt .t{font-family:'+TNR+'!important;font-weight:700!important;color:var(--ink)!important;letter-spacing:-.005em!important;text-transform:none!important;text-wrap:balance;margin:0 0 12px!important}',
'.nyt p.d{color:var(--sub)!important;line-height:1.5!important;margin:0 0 20px!important}',
'.nyt-b{display:flex;flex-wrap:wrap;gap:10px;align-items:center}',
'.nyt-b a{display:inline-flex;align-items:center;gap:8px;border-radius:999px;font-size:15px!important;font-weight:600!important;line-height:1.2!important;padding:11px 18px;white-space:nowrap;transition:transform .15s ease,background .15s ease}',
'.nyt-b a:hover{transform:translateY(-1px)}',
'.nyt-b a.w{background:var(--ink);color:#fff!important}',
'.nyt-b a.s{background:#fff;color:var(--ink)!important;border:1px solid #c9d6cf}.nyt-b a.s:hover{border-color:var(--g)}',
'.nyt-b a.r{color:var(--g)!important;padding:11px 6px}',
/* home section */
'.nyt-home{width:100vw;margin:64px 0 64px calc(50% - 50vw);background:var(--paper);border-top:1px solid #e6e3dd;border-bottom:1px solid #e6e3dd}',
'.nyt-home .in{max-width:1080px;margin:0 auto;padding:64px 24px;display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:48px;align-items:center}',
'.nyt-home .t{font-size:clamp(30px,3.6vw,44px)!important;line-height:1.08!important}',
'.nyt-home p.d{font-size:18px!important}',
'@media(max-width:800px){.nyt-home .in{grid-template-columns:1fr;gap:28px;padding:44px 20px}}',
/* story card */
'.nyt-story{margin:44px 0 8px;padding:22px;border:1px solid #e6e3dd;border-radius:18px;background:#fff}',
'.nyt-story .t{font-size:26px!important;line-height:1.15!important;margin-top:18px!important}',
'.nyt-story p.d{font-size:16px!important}',
/* Videos page section */
'.nyt-vp{margin:0 0 48px}',
'.nyt-vp .hd{display:flex;align-items:baseline;justify-content:space-between;gap:16px;margin:0 0 16px}',
'.nyt-vp .hd h2{font-family:'+SF+'!important;font-size:24px!important;font-weight:600!important;letter-spacing:-.01em!important;margin:0!important;color:#1d1d1f!important}',
'.nyt-vp .row{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:32px;align-items:center;background:#f5f5f7;border-radius:22px;padding:20px}',
'.nyt-vp .t{font-size:28px!important;line-height:1.12!important}',
'@media(max-width:800px){.nyt-vp .row{grid-template-columns:1fr;gap:18px}}',
/* nav link + panel (computer screens) */
'.nnv a.nnv-sub.nnv-vid{border:0!important;border-radius:0!important;padding:16px 8px!important;font-size:12px!important;font-weight:400!important;letter-spacing:-.12px;line-height:16px!important;color:rgba(0,0,0,.8)!important;background:none!important}',
'.nnv a.nnv-sub.nnv-vid:hover,.nnv a.nnv-vid.on{color:#000!important}',
'.nyt-pn .nyt-pg{display:grid;grid-template-columns:minmax(0,1.6fr) repeat(3,minmax(0,.55fr));gap:18px;align-items:start}',
'.nyt-pn .nyt-pg a{display:block;color:#13241b!important}',
'.nyt-pn .nyt-pg img{display:block;width:100%;border-radius:8px;border:1px solid #e6e3dd;background:#fbfcfa}',
'.nyt-pn .nyt-pg .v img{aspect-ratio:16/9;object-fit:cover}',
'.nyt-pn .nyt-pg .r img{aspect-ratio:9/16;object-fit:cover}',
'.nyt-pn .nyt-pg span{display:block;font-family:'+TNR+';font-size:15px;font-weight:700;line-height:1.22;margin-top:8px}',
'.nyt-pn .nyt-pg a:hover span{text-decoration:underline}'
].join('');
function css(){if(document.getElementById('nyt-css'))return;var s=document.createElement('style');s.id='nyt-css';s.textContent=CSS;document.head.appendChild(s);}

function player(v){
  return '<button type="button" class="nyt-p" data-id="'+esc(v.id)+'" aria-label="Play video: '+esc(v.t)+'">'+
    '<img src="'+WEB+esc(v.img)+'" alt="" loading="lazy"><span class="pl">'+PLAYI+'</span><span class="ln">'+esc(v.len)+'</span></button>';
}
function buttons(v,showStory){
  return '<div class="nyt-b"><a class="w" href="'+watch(v)+'" target="_blank" rel="noopener" data-nyt="yt_watch">'+YTI+'Watch on YouTube</a>'+
    '<a class="s" href="'+CHANNEL+'?sub_confirmation=1" target="_blank" rel="noopener" data-nyt="yt_sub">Subscribe</a>'+
    (showStory&&v.s?'<a class="r" href="/stories/'+esc(v.s)+'">Read the story →</a>':'')+'</div>';
}
function wire(root){
  [].forEach.call(root.querySelectorAll('.nyt-p'),function(b){
    b.addEventListener('click',function(){
      if(b.querySelector('iframe'))return;
      b.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+b.getAttribute('data-id')+'?autoplay=1&rel=0&modestbranding=1&playsinline=1" title="YouTube video" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>';
      b.style.cursor='default';track('yt_play');
    });
  });
  [].forEach.call(root.querySelectorAll('[data-nyt]'),function(a){a.addEventListener('click',function(){track(a.getAttribute('data-nyt'));});});
}

function home(){
  if(document.querySelector('.nyt-home'))return true;
  var nid=document.querySelector('div.nid'); if(!nid)return false;
  var after=nid.querySelector(':scope > .nig-band')||nid.querySelector(':scope > .grid');
  if(!after)return false;
  if(!nid.querySelector(':scope > .nig-band')&&tries<12)return false;   /* give the Instagram band a moment so the order stays the same */
  css(); var v=YT[0];
  var d=document.createElement('section'); d.className='nyt nyt-home'; d.setAttribute('aria-label','Watch on YouTube');
  d.innerHTML='<div class="in">'+player(v)+'<div><p class="k"><i></i>New on YouTube</p>'+
    '<h2 class="t">'+esc(v.t)+'</h2><p class="d">'+esc(v.d)+'</p>'+buttons(v,true)+'</div></div>';
  nid.insertBefore(d,after.nextSibling); wire(d); return true;
}

function story(){
  var m=location.pathname.match(/^\/stories\/([^\/?#]+)/); if(!m)return false;
  if(document.querySelector('.nyt-story'))return true;
  var slug=m[1], own=YT.filter(function(v){return v.s===slug;})[0], v=own||YT[0];
  var before=document.querySelector('.nig-story')||document.querySelector('.nid-use:not(.nid-mini)')||document.querySelector('.nid-more');
  if(!before&&tries<12)return false;
  var art=document.querySelector('.blog-item-content-wrapper, article .blog-item-content, article');
  if(!before&&!art)return false;
  css();
  var d=document.createElement('aside'); d.className='nyt nyt-story';
  d.innerHTML='<p class="k"><i></i>'+(own?'This story as a video':'Watch · '+esc(v.len))+'</p>'+player(v)+
    '<h3 class="t">'+esc(v.t)+'</h3><p class="d">'+esc(v.d)+'</p>'+buttons(v,!own);
  if(before)before.parentNode.insertBefore(d,before); else art.appendChild(d);
  wire(d); return true;
}

function videosPage(){
  if(!document.getElementById('nid-videos'))return false;
  if(document.querySelector('.nyt-vp'))return true;
  var top=document.querySelector('#nid-videos .nvid-top'); if(!top)return false;   /* wait for videos.js */
  css(); var v=YT[0];
  var d=document.createElement('section'); d.className='nyt nyt-vp'; d.id='youtube';
  d.innerHTML='<div class="hd"><h2>On YouTube</h2><a href="'+CHANNEL+'?sub_confirmation=1" target="_blank" rel="noopener" style="color:#007a55!important;font-size:15px">Subscribe →</a></div>'+
    '<div class="row">'+player(v)+'<div><h3 class="t">'+esc(v.t)+'</h3><p class="d">'+esc(v.d)+'</p>'+buttons(v,true)+'</div></div>'+
    '<div class="hd" style="margin-top:44px"><h2>Animated charts</h2></div>';
  top.parentNode.insertBefore(d,top.nextSibling); wire(d); return true;
}

/* "Videos" in the computer-screen nav, after Play, with its own hover panel */
var navDone=false;
function nav(){
  if(navDone)return true;
  var bar=document.querySelector('.nnv .nnv-s'), hd=document.querySelector('header#header')||document.querySelector('header');
  if(!bar||!hd)return false;
  css(); navDone=true;
  var a=document.createElement('a'); a.className='nnv-sub nnv-vid'; a.href='/videos'; a.textContent='Videos';   /* nnv-sub: the nav closes its own panel on hover */
  var play=bar.querySelector('.nnv-a[data-k="Play"]'); if(play&&play.nextSibling)bar.insertBefore(a,play.nextSibling); else bar.appendChild(a);
  var pn=document.createElement('div'); pn.className='nnv-panel nyt-pn'; pn.innerHTML='<div class="nnv-in"></div>'; hd.appendChild(pn);
  function fill(){
    var v=YT[0], R=window.NID_REELS||{}, keys=Object.keys(R).slice(0,3), b='https://stories.thenewsindata.com/social/web/';
    pn.firstChild.innerHTML='<div><div class="nnv-lb">Videos</div><a class="nnv-big" href="/videos">All Videos</a>'+
      '<a class="nnv-sm" href="'+watch(v)+'" target="_blank" rel="noopener">YouTube →</a><a class="nnv-sm" href="https://www.instagram.com/thenewsindata/" target="_blank" rel="noopener">Instagram →</a>'+
      '<div class="nnv-rule"></div><span class="nnv-sm q">Our stories, cut into short videos.</span></div>'+
      '<div class="nyt-pg"><a class="v" href="/videos#youtube"><img src="'+WEB+esc(v.img)+'" alt="" loading="lazy"><span>'+esc(v.t)+'</span></a>'+
      keys.map(function(k){return '<a class="r" href="/videos#'+esc(k)+'"><img src="'+b+esc(k)+'-poster.jpg" alt="" loading="lazy"></a>';}).join('')+'</div>';
  }
  var tO=0,tC=0,on=false;
  function open(){clearTimeout(tC);if(on)return;fill();on=true;pn.classList.add('on');a.classList.add('on');}
  function close(){clearTimeout(tO);if(!on)return;on=false;pn.classList.remove('on');a.classList.remove('on');}
  a.addEventListener('mouseenter',function(){clearTimeout(tC);tO=setTimeout(open,130);});
  a.addEventListener('focus',open);
  [a,pn].forEach(function(x){x.addEventListener('mouseleave',function(){clearTimeout(tO);tC=setTimeout(close,240);});x.addEventListener('mouseenter',function(){clearTimeout(tC);});});
  document.querySelector('.nnv').addEventListener('mouseover',function(e){if(e.target!==a&&!a.contains(e.target))close();});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')close();});
  addEventListener('scroll',function(){if(on&&!pn.matches(':hover')&&!a.matches(':hover'))close();},{passive:true});
  a.addEventListener('click',function(){track('nav_videos');});
  return true;
}

var tries=0;
function run(){
  var n=nav(), p;
  if(document.getElementById('nid-videos'))p=videosPage();
  else if(location.pathname==='/'||location.pathname==='')p=home();
  else if(/^\/stories\/[^\/]+/.test(location.pathname))p=story();
  else p=true;
  return n&&p;
}
(function go(){ if(run()||++tries>30)return; setTimeout(go,300); })();
})();
