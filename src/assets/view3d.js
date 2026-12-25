/* 3D misted glass explainer: loads only when it is on screen or asked for; slow devices get the light video */
(function(){
'use strict';
var boxes=[].slice.call(document.querySelectorAll('[data-v3d]'));if(!boxes.length)return;
function gl(){try{var c=document.createElement('canvas');return !!(window.WebGL2RenderingContext&&c.getContext('webgl2',{failIfMajorPerformanceCaveat:true}))}catch(e){return false}}
var n=navigator.connection||{},slowNet=!!n.saveData||/(^|-)(2g|3g)$/.test(n.effectiveType||''),weak=!!navigator.deviceMemory&&(navigator.deviceMemory<3||navigator.hardwareConcurrency<4); // Safari does not report memory, so iPhones are judged by the speed check inside the 3D
var calm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,can=null;
function ok3d(){if(can===null)can=!slowNet&&!weak&&gl();return can}
function track(w){if(window.sdgTrack)window.sdgTrack('view_3d',{type:w})}
function video(box,play){box.innerHTML='';var v=document.createElement('video');v.controls=true;v.muted=true;v.playsInline=true;v.loop=false;v.preload='none';v.poster=box.dataset.poster;v.src=box.dataset.video;v.setAttribute('aria-label','Video: why double glazing mists up and how the glass is replaced');box.appendChild(v);box.classList.add('on');if(play){var p=v.play();if(p&&p.catch)p.catch(function(){})}track('video')}
function three(box,embed){var f=document.createElement('iframe');f.title='3D: why double glazing mists up and how the glass is replaced';f.src=box.dataset.v3d+(embed?'#embed':'#full');f.allow='fullscreen';box.classList.add('load');
  var done=false,t=setTimeout(function(){window.removeEventListener('message',msg);if(!done&&f.isConnected){done=true;video(box,true)}},15000);
  function msg(e){if(e.source!==f.contentWindow||!e.data)return;if(e.data.v3d==='ready'){done=true;clearTimeout(t);box.classList.remove('load');box.classList.add('on')}if(e.data.v3d==='slow'){clearTimeout(t);window.removeEventListener('message',msg);can=false;video(box,true)}}
  window.addEventListener('message',msg);box.appendChild(f);track('3d');return f}
function tell(f,m){try{f.contentWindow.postMessage({v3dGo:m},location.origin)}catch(e){}}
boxes.forEach(function(box){
  if(box.hasAttribute('data-dialog')){ // button that opens it over the page
    var d=null;box.addEventListener('click',function(e){e.preventDefault();
      if(!d){d=document.createElement('dialog');d.className='v3d-dlg';d.setAttribute('aria-label','Misted glass in 3D');d.innerHTML='<button type="button" class="v3d-x" aria-label="Close">\u2715</button><div class="v3d-in"></div>';document.body.appendChild(d);
        d.querySelector('.v3d-x').onclick=function(){d.close()};d.addEventListener('close',function(){d.querySelector('.v3d-in').innerHTML='';d.querySelector('.v3d-in').className='v3d-in';document.documentElement.style.overflow='';box.focus()})}
      var i=d.querySelector('.v3d-in');i.dataset.v3d=box.dataset.v3d;i.dataset.video=box.dataset.video;i.dataset.poster=box.dataset.poster;
      if(d.showModal)d.showModal();else d.setAttribute('open','');document.documentElement.style.overflow='hidden';if(ok3d())three(i,false);else video(i,true)});
    return}
  var f=null,b=box.querySelector('button');
  function go(){if(f||box.classList.contains('on'))return;if(ok3d())f=three(box,true);else video(box,true)}
  b.addEventListener('click',go);
  if(!('IntersectionObserver' in window))return;
  function watch(){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&e.intersectionRatio>.35){if(!f&&!calm&&ok3d())go();else if(f)tell(f,'play')}else if(f&&!e.isIntersecting)tell(f,'pause')})},{threshold:[0,.4]}).observe(box)}
  // wait until the page itself has finished loading
  function later(){setTimeout(function(){if(window.requestIdleCallback)requestIdleCallback(watch,{timeout:2500});else watch()},900)}
  if(document.readyState==='complete')later();else window.addEventListener('load',later);
});
})();
