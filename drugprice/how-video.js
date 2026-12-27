/* The News in Data: the gene therapy animation.
   Plays only while it is on screen, with a pause button, and lighter on phones. The still diagram sits underneath, so link
   previews, readers who turn motion off and anyone whose browser blocks the video still see how it works. */
(function(){
if(window.__nidMv)return;window.__nidMv=1;
var st=document.createElement('style');st.textContent=
'.nid-mv{position:relative;border-radius:12px;overflow:hidden;background:#fff}.nid-mv video{position:absolute;left:0;top:0;width:100%;height:100%;display:block;transition:opacity .35s;border-radius:12px;cursor:pointer}'+
'.nid-anim figcaption{display:flex;gap:16px;align-items:flex-start;justify-content:space-between}.nid-anim .pp{flex:none;display:inline-flex;align-items:center;gap:7px;min-height:32px;margin:-3px 0 0;padding:0 13px 0 11px;border:1px solid #cfd8d3;border-radius:99px;background:#fff;color:#007a55;font:600 14px/1 -apple-system,"Helvetica Neue",Arial,sans-serif;cursor:pointer;-webkit-appearance:none;appearance:none}'+
'.nid-anim .pp:hover{border-color:#007a55}.nid-anim .pp:focus-visible{outline:3px solid #007a55;outline-offset:2px}.nid-anim .pp svg{width:11px;height:12px;fill:currentColor;display:block}';
document.head.appendChild(st);
var PLAY='<svg viewBox="0 0 11 12" aria-hidden="true"><path d="M1 .6v10.8L10.4 6z"/></svg>Play',PAUSE='<svg viewBox="0 0 11 12" aria-hidden="true"><path d="M1 0h3v12H1zM7 0h3v12H7z"/></svg>Pause';
function init(d){
  var v=d.querySelector('video'),f=d.closest('figure'),cap=f&&f.querySelector('figcaption');if(!v||d.__nid)return;d.__nid=1;
  var held=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches),b=document.createElement('button');b.type='button';b.className='pp';
  function mark(){var p=v.paused;b.innerHTML=p?PLAY:PAUSE;b.setAttribute('aria-label',p?'Play the animation':'Pause the animation');}
  function load(){if(v.getAttribute('src'))return;var c=navigator.connection||{};v.src=v.getAttribute(window.innerWidth<=600||c.saveData?'data-phone':'data-full');}
  function play(){load();var r=v.play();if(r&&r.catch)r.catch(function(e){if(e&&e.name==='NotAllowedError')held=true;mark();});}
  function flip(){if(v.paused){held=false;play();}else{held=true;v.pause();}}
  v.muted=true;v.addEventListener('playing',function(){v.style.opacity='1';mark();});v.addEventListener('pause',mark);v.addEventListener('error',function(){v.style.opacity='0';b.remove();});
  v.addEventListener('click',flip);b.onclick=flip;mark();(cap||f||d).appendChild(b);
  if(!window.IntersectionObserver){if(!held)play();return;}
  new IntersectionObserver(function(e){var on=e[e.length-1].isIntersecting;if(on&&!held)play();else if(!on&&!v.paused)v.pause();},{threshold:.35}).observe(d);
}
function all(){[].forEach.call(document.querySelectorAll('.nid-mv'),init);}
all();if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',all);
})();
