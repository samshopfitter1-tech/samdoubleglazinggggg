/* Sam Double Glazing Ltd — site script */
(function(){
'use strict';
var d=document,de=d.documentElement;
de.classList.add('js');
var $=function(s,c){return (c||d).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))};
/* a full UK postcode, tidied to "IG1 2ER", or nothing. Shared by the configurator and its form. */
window.sdgPostcode=function(v){v=String(v||'').toUpperCase().replace(/[^A-Z0-9]/g,'');
  return /^(GIR0AA|[A-PR-UWYZ]([0-9]{1,2}|[A-HK-Y][0-9]([0-9]|[ABEHMNPRV-Y])?|[0-9][A-HJKPS-UW])[0-9][ABD-HJLNP-UW-Z]{2})$/.test(v)?v.slice(0,-3)+' '+v.slice(-3):''};
var WA_NUM=(document.querySelector('a[href^="https://wa.me/"]')||{href:'https://wa.me/447399331633'}).href.split('wa.me/')[1].split('?')[0];
var RM=window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* holiday lines: shown only before their end date */
$$('[data-until]').forEach(function(e){if(new Date()<new Date(e.dataset.until+'T00:00:00')){e.hidden=false;var n=e.parentNode.querySelector('[data-normal]');if(n)n.hidden=true}});

/* header shadow */
var head=$('.site-head');/* white top bar */
function onScroll(){head&&head.classList.toggle('scrolled',window.scrollY>8)}
window.addEventListener('scroll',onScroll,{passive:true});onScroll();

/* mobile nav */
var mb=$('#menuBtn'),mn=$('#mobnav');
if(mb&&mn){mb.addEventListener('click',function(){var o=!mn.classList.contains('open');mn.classList.toggle('open',o);d.body.classList.toggle('nav-open',o);mb.setAttribute('aria-expanded',o);mb.setAttribute('aria-label',o?'Close menu':'Open menu')});
  $$('a',mn).forEach(function(a){a.addEventListener('click',function(){mn.classList.remove('open');d.body.classList.remove('nav-open');mb.setAttribute('aria-expanded','false')})});}
/* desktop dropdown (touch / keyboard) */
$$('.dd>button').forEach(function(b){b.addEventListener('click',function(){var p=b.parentNode,o=!p.classList.contains('open');p.classList.toggle('open',o);b.setAttribute('aria-expanded',o)})});
d.addEventListener('click',function(e){$$('.dd.open').forEach(function(x){if(!x.contains(e.target)){x.classList.remove('open');$('button',x).setAttribute('aria-expanded','false')}})});

/* reveal on scroll */
var rv=$$('.rv');
if('IntersectionObserver' in window&&!RM){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.08});
  rv.forEach(function(el,i){io.observe(el)});
}else rv.forEach(function(el){el.classList.add('in')});

/* mobile action bar: show after the first screen, hide while a form is visible */
var bar=$('.mbar'),fo;
if(bar&&'IntersectionObserver' in window){
  var vis2=new Set(),pt=false,tp=$('main>section:first-child');
  var up2=function(){bar.classList.toggle('show',pt&&vis2.size===0)};
  fo=new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?vis2.add(e.target):vis2.delete(e.target)});up2()},{threshold:0});
  $$('.form-card,.site-foot').forEach(function(f){fo.observe(f)});
  if(tp)new IntersectionObserver(function(es){pt=!es[0].isIntersecting;up2()},{threshold:0}).observe(tp);else{pt=true;up2()}
}

/* homepage slideshow: next photo every 2 seconds */
$$('.hero2-slides').forEach(function(box){
  var slides=$$('.hs',box),dots=$$('.hero2-dots button'),i=0,t=null,ms=+box.dataset.interval||2000;
  if(slides.length<2)return;
  var go=function(n){slides[i].classList.remove('on');if(dots[i])dots[i].removeAttribute('aria-current');i=(n+slides.length)%slides.length;slides[i].classList.add('on');if(dots[i])dots[i].setAttribute('aria-current','true');var nx=$('img',slides[(i+1)%slides.length]);if(nx&&nx.loading==='lazy')nx.loading='eager'};
  var start=function(){stop();t=setInterval(function(){go(i+1)},ms)},stop=function(){if(t)clearInterval(t);t=null};
  dots.forEach(function(dt,k){dt.addEventListener('click',function(){go(k);start()})});
  document.addEventListener('visibilitychange',function(){document.hidden?stop():start()});
  var x0=null,sec=box.closest('.hero2');sec.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
  sec.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>50){go(i+(dx<0?1:-1));start()}x0=null},{passive:true});
  start();
});

/* review carousel */
$$('.carousel').forEach(function(cr){
  var tr=$('.ctrack',cr),cards=$$('.rc',tr),dots=$('.cdots',cr);if(!cards.length)return;
  cards.forEach(function(_,i){var b=d.createElement('button');b.type='button';b.setAttribute('aria-label','Review '+(i+1));b.addEventListener('click',function(){tr.scrollTo({left:cards[i].offsetLeft-tr.offsetLeft,behavior:'smooth'})});dots.appendChild(b)});
  var cur=function(){return Math.round(tr.scrollLeft/tr.clientWidth)};
  var mark=function(){$$('button',dots).forEach(function(b,i){b.setAttribute('aria-current',i===cur())})};
  tr.addEventListener('scroll',function(){clearTimeout(tr._t);tr._t=setTimeout(mark,80)},{passive:true});mark();
  $('.prev',cr).addEventListener('click',function(){tr.scrollBy({left:-tr.clientWidth,behavior:'smooth'})});
  $('.next',cr).addEventListener('click',function(){var i=cur()+1;tr.scrollTo({left:i>=cards.length?0:tr.clientWidth*i,behavior:'smooth'})});
});

/* reviews section: tabs + auto slide every 5s (pauses on touch / hover) */
$$('.rx').forEach(function(rx){
  var tr=$('.rx-track',rx);if(!tr)return;var dots=$('.rx-dots',rx),all=$$('.rx-card',tr),paused=false;
  var vis=function(){return all.filter(function(c){return !c.hidden})};
  var per=function(){var c=vis()[0];return c?Math.max(1,Math.round(tr.clientWidth/(c.offsetWidth+16))):1};
  var pages=function(){return Math.max(1,Math.ceil(vis().length/per()))};
  var cur=function(){var w=tr.scrollWidth-tr.clientWidth;return w<=0?0:Math.round(tr.scrollLeft/w*(pages()-1))};
  var go=function(i){var n=pages();i=(i+n)%n;var c=vis()[i*per()];tr.scrollTo({left:c?c.offsetLeft-tr.offsetLeft:0,behavior:RM?'auto':'smooth'})};
  var mark=function(){var i=cur();$$('button',dots).forEach(function(b,k){b.setAttribute('aria-current',k===i)})};
  var build=function(){dots.innerHTML='';for(var i=0;i<pages();i++){(function(i){var b=d.createElement('button');b.type='button';b.setAttribute('aria-label','Reviews page '+(i+1));b.addEventListener('click',function(){go(i)});dots.appendChild(b)})(i)}dots.hidden=pages()<2;mark()};
  tr.addEventListener('scroll',function(){clearTimeout(tr._t);tr._t=setTimeout(mark,80)},{passive:true});
  var p=$('.prev',rx),n=$('.next',rx);p&&p.addEventListener('click',function(){go(cur()-1)});n&&n.addEventListener('click',function(){go(cur()+1)});
  $$('.rx-tabs button',rx).forEach(function(b){b.addEventListener('click',function(){var f=b.dataset.f;$$('.rx-tabs button',rx).forEach(function(x){x.setAttribute('aria-pressed',x===b)});all.forEach(function(c){c.hidden=!(f==='all'||c.dataset.p===f)});tr.scrollLeft=0;build()})});
  var pause=function(){paused=true;clearTimeout(rx._r)},resume=function(){clearTimeout(rx._r);rx._r=setTimeout(function(){paused=false},6000)};
  tr.addEventListener('touchstart',pause,{passive:true});tr.addEventListener('touchend',resume,{passive:true});
  rx.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse')paused=true});rx.addEventListener('pointerleave',function(e){if(e.pointerType==='mouse')paused=false});
  setInterval(function(){if(!paused&&!d.hidden&&pages()>1)go(cur()+1)},5000);
  /* MyJobQuote live reviews (official widget feed), shown in our own card design */
  if(rx.dataset.mjq&&window.fetch&&window.DOMParser){
    var tabQ=$('.rx-tabs button[data-f="myjobquote"]',rx);
    fetch('https://www.myjobquote.co.uk/widget?userId='+encodeURIComponent(rx.dataset.mjq)+'&numberOfReviews=10').then(function(r){return r.json()}).then(function(j){
      if(!j||!j.success||!j.html)throw 0;
      var doc=new DOMParser().parseFromString(j.html,'text/html'),rt=$$('.fullwidth-reviewrating b',doc),pc=$('.rx-pc[data-k="myjobquote"]',rx);
      if(pc&&rt.length>1){var sc=$('.sc',pc),cn=$('.cn',pc);if(sc)sc.textContent=rt[0].textContent.trim();if(cn)cn.textContent=rt[1].textContent.trim()}
      var old=all.slice(),k=0;
      $$('.fullwidth-review',doc).forEach(function(rv){
        var nm=$('.mjq-review-name',rv),tx=$('p',rv),dt=$('.mjq-review-date',rv);if(!nm||!tx||!tx.textContent.trim())return;
        var n=$$('.mjq-review-stars i',rv).filter(function(i){return !/empty|half|grey|gray|off/.test(i.className)}).length||5;n=Math.min(5,n);
        var f=d.createElement('figure');f.className='rx-card';f.dataset.p='myjobquote';f.style.setProperty('--c',rx.dataset.mjqC);
        var top=d.createElement('div');top.className='rx-top';var st=d.createElement('span');st.className='st';st.setAttribute('role','img');st.setAttribute('aria-label',n+' out of 5 stars');st.textContent='★★★★★'.slice(0,n);
        if(n<5){var e=d.createElement('i');e.textContent='★★★★★'.slice(0,5-n);st.appendChild(e)}
        var bd=d.createElement('span');bd.className='rx-badge';bd.textContent='MyJobQuote';top.appendChild(st);top.appendChild(bd);
        var q=d.createElement('blockquote');q.textContent='“'+tx.textContent.trim()+'”';
        var c=d.createElement('figcaption');c.textContent=nm.textContent.trim();if(dt){var s=d.createElement('small');s.textContent=' · '+dt.textContent.trim();c.appendChild(s)}
        f.appendChild(top);f.appendChild(q);f.appendChild(c);
        var ref=old[k]?old[k].nextSibling:null;k++;tr.insertBefore(f,ref);all.splice(all.indexOf(old[k-1])+1||all.length,0,f);
      });
      if(all.length===old.length)throw 0;
      var act=$('.rx-tabs button[aria-pressed=true]',rx);if(act&&act.dataset.f!=='all'&&act.dataset.f!=='myjobquote')all.forEach(function(c){if(c.dataset.p==='myjobquote')c.hidden=true});
      build();
    }).catch(function(){if(tabQ)tabQ.hidden=true;if(!all.length){var s=$('.rx-slider',rx);if(s)s.hidden=true}});
  }
  window.addEventListener('resize',function(){clearTimeout(rx._z);rx._z=setTimeout(build,150)});build();
});

/* energy bars */
$$('.energy').forEach(function(el){if(!('IntersectionObserver' in window)||RM){el.classList.add('in');return}
  var o=new IntersectionObserver(function(es){if(es[0].isIntersecting){el.classList.add('in');o.disconnect()}},{threshold:.3});o.observe(el)});

/* before / after slider */
$$('.ba').forEach(function(ba){var r=$('input',ba);var set=function(){ba.style.setProperty('--x',r.value+'%')};r.addEventListener('input',set);set()});

/* gallery: filters + lightbox */
var items=$$('.work');
$$('.zoom').forEach(function(z){z.addEventListener('click',function(){var lb=$('#lb'),im=$('img',z);if(!lb||!im)return;var li=$('img',lb);li.src=im.currentSrc||im.src;li.alt=im.alt;$('p',lb).textContent=im.alt;lb.classList.add('open','single');$('.x',lb).focus()})});
(function(){var lb=$('#lb');if(lb&&!$$('.work').length){$('.x',lb).addEventListener('click',function(){lb.classList.remove('open')});lb.addEventListener('click',function(e){if(e.target===lb)lb.classList.remove('open')});d.addEventListener('keydown',function(e){if(e.key==='Escape')lb.classList.remove('open')})}})();
$$('.filters button').forEach(function(b){b.addEventListener('click',function(){var f=b.dataset.f;$$('.filters button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});items.forEach(function(it){it.hidden=!(f==='all'||it.dataset.cat===f)})})});
var lb=$('#lb');
if(lb&&items.length){
  var li=$('img',lb),lp=$('p',lb),cur=0,shown=function(){return items.filter(function(i){return !i.hidden})};
  var open=function(i){var s=shown();cur=(i+s.length)%s.length;var im=$('img',s[cur]);li.src=im.currentSrc||im.src;li.alt=im.alt;lp.textContent=$('figcaption b',s[cur]).textContent;lb.classList.remove('single');lb.classList.add('open');$('.x',lb).focus()};
  items.forEach(function(it){$('button',it).addEventListener('click',function(){open(shown().indexOf(it))})});
  $('.x',lb).addEventListener('click',function(){lb.classList.remove('open')});
  $('.pv',lb).addEventListener('click',function(){open(cur-1)});$('.nx',lb).addEventListener('click',function(){open(cur+1)});
  lb.addEventListener('click',function(e){if(e.target===lb)lb.classList.remove('open')});
  d.addEventListener('keydown',function(e){if(!lb.classList.contains('open'))return;if(e.key==='Escape')lb.classList.remove('open');if(e.key==='ArrowLeft')open(cur-1);if(e.key==='ArrowRight')open(cur+1)});
}


/* ---------- design your window & door ---------- */
$$('.cfg').forEach(function(cfg){
  var svg=$('.cfg-svg',cfg),turn=$('.turn',cfg),stage=$('.stage',cfg),go=$('.go-quote',cfg),wa=$('.go-wa',cfg),dl=$('.go-dl',cfg);
  /* on a page that already has the quote form, fill it in place instead of leaving the page */
  go.addEventListener('click',function(e){var f=$('#quote form.qform');if(!f)return;e.preventDefault();var u=new URL(go.href,location.href),sl=u.searchParams.get('service');
    setNeed(f,'install');if(f.product){var o=$$('option',f.product).filter(function(x){return x.dataset.slug===sl})[0];if(o)f.product.value=o.value}
    f.design_details.value=u.searchParams.get('design')||'';var md=$('details.more',f);if(md)md.open=true;f.dispatchEvent(new Event('change'));$('#quote-form').scrollIntoView({behavior:'smooth',block:'start'})});
  var st={style:'casement',colour:'#f7f7f5',glass:'clear',handle:'#c9ccd1'};
  var names={style:{},colour:{},glass:{},handle:{}};
  $$('[data-k]',cfg).forEach(function(b){names[b.dataset.k][b.dataset.v]=b.dataset.n||b.textContent.trim()});
  var NS='http://www.w3.org/2000/svg';
  function shade(hex,f){var n=parseInt(hex.slice(1),16),r=n>>16,g=n>>8&255,b=n&255;var m=function(c){return Math.max(0,Math.min(255,Math.round(f<0?c*(1+f):c+(255-c)*f)))};return 'rgb('+m(r)+','+m(g)+','+m(b)+')'}
  function draw(){
    var wood=st.colour.indexOf('wood:')===0,base=st.colour.replace('wood:',''),dark=shade(base,-.28),light=shade(base,.12);
    var frame=wood?'url(#wood)':base,edge=dark,h=st.handle;
    var defs='<defs><linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dff0fb"/><stop offset=".55" stop-color="#b9d9ee"/><stop offset="1" stop-color="#8fbfdc"/></linearGradient>'+
      '<linearGradient id="rf" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'+
      '<pattern id="frost" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#e9eff4"/><circle cx="2" cy="2" r="1.1" fill="#fff"/><circle cx="5" cy="4.5" r=".8" fill="#d3dde6"/></pattern>'+
      '<pattern id="wood" width="40" height="12" patternUnits="userSpaceOnUse"><rect width="40" height="12" fill="'+base+'"/><path d="M0 3 Q10 1 20 3 T40 3M0 8 Q12 10 22 8 T40 9" stroke="'+dark+'" stroke-width="1.2" fill="none" opacity=".55"/></pattern></defs>';
    var out=[];
    function rect(x,y,w,hh,fill,extra){out.push('<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+hh+'" fill="'+fill+'" '+(extra||'')+'/>')}
    function pane(x,y,w,hh){
      var g=st.glass==='obscure'?'url(#frost)':'url(#gl)';
      rect(x,y,w,hh,g,'stroke="'+edge+'" stroke-width="1.5"');
      if(st.glass!=='obscure')out.push('<polygon points="'+(x+w*.15)+','+y+' '+(x+w*.42)+','+y+' '+(x+w*.05)+','+(y+hh*.55)+' '+x+','+(y+hh*.4)+'" fill="url(#rf)" opacity=".9"/>');
      if(st.glass==='georgian'){var bw=3,cols=w>70?3:2,rows=Math.max(2,Math.round(hh/60));
        for(var i=1;i<cols;i++)rect(x+w*i/cols-bw/2,y,bw,hh,frame);
        for(var j=1;j<rows;j++)rect(x,y+hh*j/rows-bw/2,w,bw,frame);}
    }
    function sash(x,y,w,hh,fw){rect(x,y,w,hh,frame,'stroke="'+edge+'" stroke-width="1.5" rx="2"');pane(x+fw,y+fw,w-2*fw,hh-2*fw)}
    function lever(x,y,dir){out.push('<rect x="'+(x-3)+'" y="'+(y-14)+'" width="6" height="28" rx="3" fill="'+h+'" stroke="rgba(0,0,0,.25)"/>');out.push('<rect x="'+(dir<0?x-16:x)+'" y="'+(y-3)+'" width="16" height="6" rx="3" fill="'+h+'" stroke="rgba(0,0,0,.25)"/>')}
    function bar(x,y,l){out.push('<rect x="'+(x-3)+'" y="'+y+'" width="6" height="'+l+'" rx="3" fill="'+h+'" stroke="rgba(0,0,0,.25)"/>')}
    var s=st.style;
    if(s==='casement'){
      rect(20,40,280,260,frame,'stroke="'+edge+'" stroke-width="2" rx="3"');
      rect(14,296,292,12,light,'stroke="'+edge+'" stroke-width="1.5" rx="2"');
      pane(32,52,118,236);sash(156,48,136,244,12);lever(170,170,1);
    }else if(s==='french'){
      rect(30,14,260,334,frame,'stroke="'+edge+'" stroke-width="2" rx="3"');
      sash(40,24,118,316,14);sash(162,24,118,316,14);lever(150,190,-1);lever(170,190,1);
    }else if(s==='bifold'){
      rect(10,24,300,324,frame,'stroke="'+edge+'" stroke-width="2" rx="3"');
      for(var k=0;k<4;k++)sash(18+k*72,32,70,308,9);lever(30,190,1);
      out.push('<path d="M88 32v308M160 32v308M232 32v308" stroke="'+edge+'" stroke-width="2"/>');
    }else if(s==='sliding'){
      rect(10,30,300,318,frame,'stroke="'+edge+'" stroke-width="2" rx="3"');
      sash(20,40,150,298,11);sash(150,40,150,298,11);bar(36,150,70);bar(284,150,70);
      out.push('<path d="M40 330h240" stroke="'+edge+'" stroke-width="2" opacity=".6"/>');
    }else{
      rect(70,10,180,340,frame,'stroke="'+edge+'" stroke-width="2" rx="3"');
      rect(82,22,156,318,frame,'stroke="'+edge+'" stroke-width="1.5" rx="2"');
      pane(102,40,116,130);
      rect(102,190,116,130,frame,'stroke="'+edge+'" stroke-width="1.5" rx="2"');
      rect(114,202,92,106,light,'stroke="'+edge+'" stroke-width="1" rx="2" opacity=".55"');
      rect(132,244,56,12,h,'rx="2" stroke="rgba(0,0,0,.25)"');
      lever(226,190,-1);
    }
    svg.innerHTML=defs+out.join('');
    var q='Design: '+names.style[st.style]+', '+names.colour[st.colour]+', '+names.glass[st.glass]+' glass, '+names.handle[st.handle]+' handles';
    var slug={casement:'upvc-windows',french:'french-doors',bifold:'bifold-doors',sliding:'patio-doors'}[st.style];
    go.href=cfg.dataset.quote+'?service='+slug+'&design='+encodeURIComponent(q);
    wa.href='https://wa.me/'+cfg.dataset.wa+'?text='+encodeURIComponent('Hi Sam Double Glazing Ltd, I\'d like a free quote for this design:\n'+q.replace('Design: ','')+'\nPostcode: ');
    cfg.dataset.design=q;
    $('.cn',cfg).textContent=names.colour[st.colour];$('.hn',cfg).textContent=names.handle[st.handle]+' handles';
  }
  $$('[data-k]',cfg).forEach(function(b){b.addEventListener('click',function(){
    st[b.dataset.k]=b.dataset.v;$$('[data-k="'+b.dataset.k+'"]',cfg).forEach(function(x){x.setAttribute('aria-pressed',x===b)});draw()})});
  draw();
  if(dl)dl.addEventListener('click',function(){
    var W=1000,H=1250,cv=d.createElement('canvas');cv.width=W;cv.height=H;var cx=cv.getContext('2d');
    cx.fillStyle='#F4F6F8';cx.fillRect(0,0,W,H);
    var xml=new XMLSerializer().serializeToString(svg).replace('<svg ','<svg width="320" height="360" ');
    var im=new Image();im.onload=function(){cx.drawImage(im,140,90,720,810);cx.fillStyle='#10294B';cx.fillRect(0,H-300,W,300);
      cx.fillStyle='#fff';cx.font='700 40px Poppins, sans-serif';cx.fillText('Sam Double Glazing Ltd',60,H-215);
      cx.font='500 28px Poppins, sans-serif';var parts=(cfg.dataset.design||'').replace('Design: ','').split(', ');
      cx.fillText(parts.slice(0,2).join(' · '),60,H-165);cx.fillText(parts.slice(2).join(' · '),60,H-128);
      cx.fillStyle='#ff8a90';cx.font='600 26px Poppins, sans-serif';cx.fillText('07399 331633  ·  samdoubleglazingltd.co.uk',60,H-82);
      cx.fillStyle='#c7d1dd';cx.font='400 22px Poppins, sans-serif';cx.fillText('Final design confirmed at your free survey',60,H-40);
      var a=d.createElement('a');a.download='my-window-design.png';a.href=cv.toDataURL('image/png');d.body.appendChild(a);a.click();a.remove()};
    im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(xml);
  });
  /* turn: drag, plus a gentle 360° sway */
  var ry=-18,dragging=false,x0=0,r0=0,spinning=false,raf=null,t0=0;
  var set=function(v){ry=Math.max(-55,Math.min(55,v));turn.style.setProperty('--ry',ry+'deg')};
  stage.addEventListener('pointerdown',function(e){dragging=true;x0=e.clientX;r0=ry;stop();try{stage.setPointerCapture(e.pointerId)}catch(_){}});
  stage.addEventListener('pointermove',function(e){if(dragging)set(r0+(e.clientX-x0)*.35)});
  ['pointerup','pointercancel'].forEach(function(ev){stage.addEventListener(ev,function(){dragging=false})});
  var spinBtn=$('.spin',cfg);
  function stop(){spinning=false;spinBtn.setAttribute('aria-pressed','false');if(raf)cancelAnimationFrame(raf);turn.style.transition=''}
  function loop(t){if(!spinning)return;if(!t0)t0=t;set(Math.sin((t-t0)/900)*45);raf=requestAnimationFrame(loop)}
  spinBtn.addEventListener('click',function(){if(spinning){stop();return}spinning=true;t0=0;spinBtn.setAttribute('aria-pressed','true');turn.style.transition='none';raf=requestAnimationFrame(loop)});
  if(!RM&&'IntersectionObserver' in window){var once=new IntersectionObserver(function(es){if(es[0].isIntersecting){once.disconnect();spinBtn.click();setTimeout(function(){if(spinning)stop()},3800)}},{threshold:.5});once.observe(stage)}
});

/* ---------- quote form ---------- */
/* job type for each service page: written by build.py (NEED_BY_SLUG) into data-needs, so every page picks the right one.
   An unknown page leaves the choice open instead of guessing. */
function setNeed(form,k){var r=form.querySelector('input[name=need][data-need="'+k+'"]');if(r){r.checked=true;r.dispatchEvent(new Event('change',{bubbles:true}))}}
$$('form.qform').forEach(function(form){
  var card=form.closest('.form-card'),fail=$('.fail',card);
  var dlabel=$('.dlabel',form),more=$('details.more',form);
  var needs={};try{needs=JSON.parse(form.dataset.needs||'{}')}catch(e){}
  var applyNeed=function(){var r=form.querySelector('input[name=need]:checked'),k=r?r.dataset.need:'';
    dlabel.textContent=k==='install'?'Short job description':k==='other'?'How can we help?':'Short description of the problem';
    var fs=$('.need',form);if(r)fs.classList.remove('bad')};
  $$('input[name=need]',form).forEach(function(r){r.addEventListener('change',applyNeed)});

  /* prefill from links: ?need=install, ?service=slug, ?design=..., ?postcode=... */
  var qs=new URLSearchParams(location.search);
  if(qs.get('postcode'))form.postcode.value=qs.get('postcode').toUpperCase();
  var svc=qs.get('service');
  if(qs.get('need'))setNeed(form,qs.get('need'));
  else if(svc&&needs[svc])setNeed(form,needs[svc]);
  if(svc&&form.product){var o=$$('option',form.product).filter(function(x){return x.dataset.slug===svc})[0];if(o)form.product.value=o.value}
  if(qs.get('design')){setNeed(form,'install');form.design_details.value=qs.get('design');var dm=qs.get('design');[['colour',/(White|Anthracite Grey|Black|Golden Oak|Rosewood)/],['handles',/(White|Chrome|Black|Gold) handle/i]].forEach(function(p){var m=dm.match(p[1]);if(m&&form[p[0]])form[p[0]].value=m[1].replace(/^./,function(c){return c.toUpperCase()})});if(more)more.open=true}
  ['width','height'].forEach(function(k){if(qs.get(k)&&form[k+'_mm']){form[k+'_mm'].value=qs.get(k);if(more)more.open=true}});
  applyNeed();
  var nx=form.querySelector('[name=_next]');if(nx)nx.value=new URL(form.dataset.next,location.href).href;
  var url=form.querySelector('[name=_url]');if(url)url.value=location.href;

  var files=[]; /* photos added by the customer; needed by the WhatsApp fallback below */
  /* keep a draft so nothing is lost if sending fails */
  var DK='sdg-draft',DES=form.hasAttribute('data-design'),FIELDS=DES?['name','phone','postcode','email','description']:['name','phone','postcode','email','product','width_mm','height_mm','colour','handles','design_details','description'];
  var save=function(pending){try{var o={t:Date.now(),pending:!!pending,need:(form.querySelector('input[name=need]:checked')||{}).value||''};FIELDS.forEach(function(n){if(form[n])o[n]=form[n].value});localStorage.setItem(DK,JSON.stringify(o))}catch(e){}};
  var waText=function(){var r=(form.querySelector('input[name=need]:checked')||{}).value||'A quote';var t='Hi Sam, my website enquiry may not have sent.\nNeed: '+r;
    (DES?[['name','Name'],['postcode','Postcode'],['phone','Phone'],['description','Details'],['design_details','Specification']]:[['name','Name'],['postcode','Postcode'],['phone','Phone'],['description','Details'],['product','Product'],['width_mm','Width (mm)'],['height_mm','Height (mm)'],['colour','Colour'],['handles','Handles'],['design_details','Specification']]).forEach(function(p){if(form[p[0]]&&form[p[0]].value)t+='\n'+p[1]+': '+form[p[0]].value});
    return t+((files||[]).length?'\nI\'ll attach my photos here.':'')};
  var showFail=function(){track('form_send_fail',{form:'quote'});fail.hidden=false;fallLink();fail.scrollIntoView({behavior:'smooth',block:'center'})};
  /* always built from what the form holds at that moment */
  var fallLink=function(){var a=$('.wa-fallback',fail);if(a)a.href='https://wa.me/'+WA_NUM+'?text='+encodeURIComponent(waText())};
  ['pointerdown','focusin','click'].forEach(function(ev){fail.addEventListener(ev,fallLink,true)});
  if(!$('body.thanks')){
    var dr=null;try{dr=JSON.parse(localStorage.getItem(DK)||'null')}catch(e){}
    if(dr&&Date.now()-dr.t<3*864e5&&!qs.get('design')){
      if(dr.need){var rr=$$('input[name=need]',form).filter(function(x){return x.value===dr.need})[0];if(rr&&!form.querySelector('input[name=need]:checked'))rr.checked=true}
      FIELDS.forEach(function(n){if(form[n]&&!form[n].value&&dr[n])form[n].value=dr[n]});applyNeed();
      if(dr.pending&&Date.now()-dr.t<36e5)showFail();
    }
  }
  form.addEventListener('sdg-save',function(){save(false)});form.addEventListener('input',function(){save(false)});form.addEventListener('change',function(){save(false)});
  $$('[data-need]').forEach(function(a){if(a.tagName!=='A')return;a.addEventListener('click',function(){setNeed(form,a.dataset.need)})});

  /* photos */
  var drop=$('.drop',form),pick=$('.pick',form),thumbs=$('.thumbs',form),slots=$('.slots',form);
  var render=function(){thumbs.innerHTML='';files.forEach(function(f,i){var w=d.createElement('div');var u=URL.createObjectURL(f);w.innerHTML='<img alt=""><button type="button" aria-label="Remove photo">×</button>';$('img',w).src=u;$('img',w).alt='Photo '+(i+1)+': '+f.name;$('button',w).addEventListener('click',function(){files.splice(i,1);render()});thumbs.appendChild(w)});$('.cnt',drop).textContent=files.length?files.length+' of 6 photos added':'Up to 6 photos'};
  var add=function(list){Array.prototype.slice.call(list).forEach(function(f){if(/^image\//.test(f.type)&&files.length<6)files.push(f)});render()};
  if(drop){
    drop.addEventListener('click',function(){pick.click()});
    drop.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick.click()}});
    pick.addEventListener('change',function(){add(pick.files);pick.value=''});
    ['dragenter','dragover'].forEach(function(ev){drop.addEventListener(ev,function(e){e.preventDefault();drop.classList.add('over')})});
    ['dragleave','drop'].forEach(function(ev){drop.addEventListener(ev,function(e){e.preventDefault();drop.classList.remove('over')})});
    drop.addEventListener('drop',function(e){add(e.dataTransfer.files)});
  }
  var shrink=function(f){return new Promise(function(res){
    if(!window.createImageBitmap||f.size<300000)return res(f);
    createImageBitmap(f).then(function(bm){var s=Math.min(1,1400/Math.max(bm.width,bm.height)),c=d.createElement('canvas');c.width=Math.round(bm.width*s);c.height=Math.round(bm.height*s);c.getContext('2d').drawImage(bm,0,0,c.width,c.height);
      c.toBlob(function(b){res(b&&b.size<f.size?new File([b],f.name.replace(/\.\w+$/,'')+'.jpg',{type:'image/jpeg'}):f)},'image/jpeg',.8)}).catch(function(){res(f)})})};

  /* validation — shown only after a submit attempt or leaving a field */
  var rules={name:function(v){return v.trim().length>1},phone:function(v){return v.replace(/\D/g,'').length>=10},postcode:function(v){if(form.hasAttribute('data-design'))return !!window.sdgPostcode(v);return /^[A-Za-z]{1,2}\d[A-Za-z\d]?\s*\d?[A-Za-z]{0,2}$/.test(v.trim())},email:function(v){return !v||/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)},consent:function(v,el){return el.checked}};
  var check=function(el){var r=rules[el.name];if(!r)return true;var ok=r(el.value,el);el.closest('.fld').classList.toggle('bad',!ok);el.setAttribute('aria-invalid',!ok);return ok};
  Object.keys(rules).forEach(function(n){var el=form.elements[n];if(!el)return;el.addEventListener('blur',function(){if(el.value||el.type==='checkbox')check(el)});el.addEventListener('input',function(){if(el.closest('.fld').classList.contains('bad'))check(el)});el.addEventListener('change',function(){if(el.closest('.fld').classList.contains('bad'))check(el)})});

  var sending=false,begun=false;
  form.addEventListener('input',function(){if(!begun){begun=true;track('form_start',{form:'quote'})}});
  form.addEventListener('submit',function(e){
    e.preventDefault();if(sending)return;
    var needOk=!!form.querySelector('input[name=need]:checked');$('.need',form).classList.toggle('bad',!needOk);
    var bad=Object.keys(rules).map(function(n){return form.elements[n]&&!check(form.elements[n])?form.elements[n]:null}).filter(Boolean);
    if(!needOk)bad.unshift($('input[name=need]',form));
    if(bad.length){track('form_error',{field:bad[0].name||'field'});var bd=bad[0].closest('details');if(bd)bd.open=true;bad[0].focus();bad[0].scrollIntoView({block:'center'});return}
    if(navigator.onLine===false){save(false);showFail();return}
    sending=true;var btn=$('button[type=submit]',form);btn.disabled=true;btn.querySelector('span').textContent='Sending…';
    Promise.all(files.map(shrink)).then(function(out){
      var inputs=$$('input[type=file][name^=photo_]',slots);
      inputs.forEach(function(inp){try{inp.value=''}catch(e){}});
      out.forEach(function(f,i){if(!inputs[i])return;try{var dt=new DataTransfer();dt.items.add(f);inputs[i].files=dt.files}catch(err){}});
      fillAttribution(form);save(true);
      /* success is only shown once somebody has confirmed the enquiry: the lead dashboard (reply ok:true) or the
         thank-you page FormSubmit sends the hidden frame to. A timer never counts as success. */
      var confirmed=function(){},rejected=function(){};
      /* copy of the enquiry (text only, no photos) to Sam's lead dashboard; its reply confirms that the details arrived */
      try{var lp=new URLSearchParams(),need=(form.querySelector('input[name=need]:checked')||{}).value||'';
        lp.append('name',form.name?form.name.value:'');lp.append('phone',form.phone?form.phone.value:'');
        lp.append('email',form.email?form.email.value:'');lp.append('postcode',form.postcode?form.postcode.value:'');
        lp.append('service',[need,form.product?form.product.value:''].filter(Boolean).join(' – '));
        var lm=[];(DES?[['description',''],['design_details','Spec: '],['design_picture_status','Design picture: ']]:[['description',''],['width_mm','Width mm: '],['height_mm','Height mm: '],['colour','Colour: '],['handles','Handles: '],['design_details','Spec: ']]).forEach(function(p){if(form[p[0]]&&form[p[0]].value)lm.push(p[1]+form[p[0]].value)});
        if(out.length)lm.push(out.length+' photo(s) added on the form, sent with the email');lm.push('Page: '+location.pathname);
        lp.append('message',lm.join(' | '));
        fetch('https://sam-double-glazing-ai-agent.onrender.com/enquiry',{method:'POST',body:lp,keepalive:true}).then(function(r){return r.ok?r.json():null}).then(function(j){if(j&&j.ok)confirmed('dashboard')}).catch(function(){})}catch(err){}
      try{sessionStorage.setItem('sdg-lead',(form.querySelector('input[name=need]:checked')||{}).value||'quote')}catch(err){}
      /* send in the background (hidden frame); the panel says "Sending" until the enquiry is confirmed */
      var hasPhotos=out.length>0,fr=d.createElement('iframe'),fname='sdg-send-'+Date.now(),done=false;
      fr.name=fname;fr.title='Sending enquiry';fr.setAttribute('aria-hidden','true');fr.tabIndex=-1;
      fr.style.cssText='position:absolute;width:1px;height:1px;border:0;left:-9999px;top:0';
      d.body.appendChild(fr);
      var guard=function(ev){if(!done){ev.preventDefault();ev.returnValue='';return ''}};
      window.addEventListener('beforeunload',guard);
      var card=form.closest('.form-card')||form.parentNode,tel=d.querySelector('a[href^="tel:"]'),telHref=tel?tel.getAttribute('href'):'tel:+447399331633';
      var ty=d.createElement('div');ty.className='ty-panel';ty.setAttribute('role','status');ty.setAttribute('aria-live','polite');
      ty.innerHTML='<div class="ty-tick wait" aria-hidden="true"><span class="ty-spin"></span></div><h3 class="ty-h">Sending your enquiry…</h3>'+
        '<p class="ty-lead">Please keep this page open for a moment.</p>'+
        '<p class="ty-status"><span class="ty-spin" aria-hidden="true"></span><span class="ty-txt">'+(hasPhotos?'Sending your details and photos…':'Sending your details…')+'</span></p>'+
        '<p class="ty-urgent">Urgent, e.g. broken glass? Call <a href="'+telHref+'"><strong>07399 331633</strong></a>.</p>';
      fail.hidden=true;form.hidden=true;card.appendChild(ty);ty.scrollIntoView({behavior:'smooth',block:'center'});
      var tick=$('.ty-tick',ty),hd=$('.ty-h',ty),lead=$('.ty-lead',ty),st=$('.ty-status',ty),photosOk=!hasPhotos;
      var waLink=function(t){return '<a class="ty-wa" href="https://wa.me/'+WA_NUM+'?text='+encodeURIComponent(waText())+'" rel="noopener">'+t+'</a>'};
      var showOk=function(){tick.classList.remove('wait','warn');tick.textContent='✓';hd.textContent='Thank you — we\'ve got your enquiry';lead.hidden=false;
        lead.textContent='We\'ll look at your details and get back to you with a quote during opening hours, 7am to 10pm, 7 days a week.';
        st.className='ty-status ok';st.innerHTML='<span class="ty-txt">'+(photosOk?'✓ Enquiry received.':'✓ Your details are in. Photos can take a little longer: if we can\'t see them we\'ll ask you, or you can '+waLink('send them on WhatsApp')+'.')+'</span>'};
      confirmed=function(by){
        if(by==='form')photosOk=true;
        if(done){if(by==='form')showOk();return}
        done=true;clearTimeout(slow);window.removeEventListener('beforeunload',guard);showOk();try{localStorage.removeItem(DK)}catch(err){}
        var ld=null;try{ld=sessionStorage.getItem('sdg-lead');sessionStorage.removeItem('sdg-lead')}catch(err){}
        if(ld)leadSent(ld);
      };
      rejected=function(){if(done)return;window.removeEventListener('beforeunload',guard);track('form_send_fail',{form:'quote'});
        tick.classList.remove('wait');tick.classList.add('warn');tick.textContent='!';hd.textContent='We couldn\'t confirm your enquiry arrived';lead.hidden=false;lead.textContent='Your details are still saved on this page.';
        st.className='ty-status warn';st.innerHTML='<span class="ty-txt">Please '+waLink('send them on WhatsApp')+' or <button type="button" class="ty-again">go back and try again</button>.</span>';
        $('.ty-again',st).addEventListener('click',function(){ty.remove();form.hidden=false;sending=false;btn.disabled=false;btn.querySelector('span').textContent='Send Enquiry';form.scrollIntoView({behavior:'smooth',block:'start'})})};
      /* no confirmation after a while: say so honestly. A late confirmation still turns the panel green. */
      var slow=setTimeout(function(){rejected()},hasPhotos?90000:45000);
      fr.addEventListener('load',function(){var p='';try{p=fr.contentWindow.location.pathname||''}catch(err){return}if(/thank-you/.test(p))confirmed('form')});
      form.target=fname;
      HTMLFormElement.prototype.submit.call(form);
    });
  });
  /* the configurator asks for the form back when a different design is to be sent after a confirmed one */
  form.addEventListener('sdg-again',function(){var ty=$('.ty-panel',form.closest('.form-card')||form.parentNode);if(ty)ty.remove();form.hidden=false;sending=false;var bt=$('button[type=submit]',form);bt.disabled=false;bt.querySelector('span').textContent='Send Enquiry'});
  /* coming back to the page after a failed send */
  window.addEventListener('pageshow',function(ev){if(ev.persisted&&sending){sending=false;var btn=$('button[type=submit]',form);btn.disabled=false;btn.querySelector('span').textContent='Send Enquiry';showFail()}});
});
/* successful send: clear the draft */
if($('body.thanks')){try{localStorage.removeItem('sdg-draft')}catch(e){}}

/* ---------- where did this visitor come from? (sent with the enquiry) ---------- */
function attribution(){
  var A=null;try{A=JSON.parse(sessionStorage.getItem('sdg-attr')||'null')}catch(e){}
  var q=new URLSearchParams(location.search),utm={};
  ['utm_source','utm_medium','utm_campaign','utm_term','utm_content'].forEach(function(k){if(q.get(k))utm[k]=q.get(k)});
  var gad=['gclid','gbraid','wbraid'].filter(function(k){return q.get(k)})[0];/* iPhone ad clicks carry gbraid or wbraid instead of gclid */
  var click=gad?gad+':'+q.get(gad):q.get('fbclid')?'fbclid:'+q.get('fbclid'):q.get('msclkid')?'msclkid:'+q.get('msclkid'):'';
  var ref='';try{ref=d.referrer&&new URL(d.referrer).host!==location.host?d.referrer:''}catch(e){}
  /* keep the first source of the visit, unless a new campaign link was used */
  if(A&&!utm.utm_source&&!click)return A;
  if(!utm.utm_source){
    var h='';try{h=ref?new URL(ref).hostname:''}catch(e){}
    if(gad){utm.utm_source='google';utm.utm_medium='cpc'}
    else if(q.get('fbclid')||/facebook|instagram/.test(h)){utm.utm_source=/instagram/.test(h)?'instagram':'facebook';utm.utm_medium=q.get('fbclid')?'paid_social':'social'}
    else if(/google\.|bing\.|yahoo\.|duckduckgo/.test(h)){utm.utm_source=h.replace(/^www\./,'').split('.')[0];utm.utm_medium='organic'}
    else if(h){utm.utm_source=h.replace(/^www\./,'');utm.utm_medium='referral'}
    else{utm.utm_source='(direct)';utm.utm_medium='(none)'}
  }
  A=Object.assign({utm_source:'',utm_medium:'',utm_campaign:'',utm_term:'',utm_content:''},utm,{click_id:click,referrer:ref,landing_page:location.pathname+location.search});
  try{sessionStorage.setItem('sdg-attr',JSON.stringify(A))}catch(e){}
  return A;
}
var ATTR=attribution();
function fillAttribution(form){Object.keys(ATTR||{}).forEach(function(k){var el=form.querySelector('[name='+k+']');if(el)el.value=ATTR[k]||''});var pg=form.querySelector('[name=page]');if(pg)pg.value=location.pathname}
$$('form.qform').forEach(fillAttribution);

/* ---------- tracking events (sent only if the visitor accepted cookies) ---------- */
window.dataLayer=window.dataLayer||[];
function gtag(){dataLayer.push(arguments)}
window.gtag=window.gtag||gtag;
gtag('consent','default',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',wait_for_update:500});
function track(name,params){
  params=params||{};
  (window.dataLayer=window.dataLayer||[]).push(Object.assign({event:name},params));
  if(window.__sdgGA)gtag('event',name,params);
  if(window.fbq){if(name==='generate_lead')fbq('track','Lead',params);else if(/phone_click|whatsapp_click|send_design_whatsapp|email_click/.test(name))fbq('track','Contact',{method:name})}
  /* cookieless counts in Vercel Web Analytics (no cookies, no personal data): each action is recorded
     as a virtual page, e.g. /event/call/contact, /event/whatsapp/home, /event/form-error-phone/contact */
  var vk={phone_click:'call',whatsapp_click:'whatsapp',send_design_whatsapp:'whatsapp-design',email_click:'email',form_start:'form-start',form_send_fail:'form-send-fail',generate_lead:'form-sent',configurator_start:'configurator-start',stayed_30s:'stayed-30s',survey_estimate:'survey-estimate',product_selected:'product-selected',design_review:'design-review',design_download:'design-download'}[name];
  if(name==='form_error')vk='form-error-'+String(params.field||'field').replace(/[^a-z0-9]/gi,'');
  if(vk&&window.va){try{var pg=location.pathname.replace(/^\/+|\/+$/g,'').replace(/\//g,'_')||'home';window.va('pageview',{path:'/event/'+vk+'/'+pg});
    /* the same action again when the visit came from a Google ad, e.g. /event/ad-whatsapp/home: a plain count, no cookies, no click id */
    if(/^(call|whatsapp|whatsapp-design|form-sent)$/.test(vk)&&ATTR&&ATTR.utm_source==='google'&&ATTR.utm_medium==='cpc')window.va('pageview',{path:'/event/ad-'+vk+'/'+pg})}catch(e){}}
}
window.sdgTrack=track;
/* Google Ads "WhatsApp" conversion for the full configurator: called only after its own checks have passed */
window.sdgWaConversion=function(){if(loaded.ads&&(getConsent()||{}).marketing)gtag('event','conversion',{'send_to':'AW-18607697661/GnPHCKS50s0dEP3d66hF'})};
/* owner opt-out (set with ?notrack=1, cleared with ?notrack=0): this device's visits are not counted anywhere */
var NOTRACK=false;try{NOTRACK=!!localStorage.getItem('sdg-notrack')}catch(e){}
(function(){var q=null;try{q=new URLSearchParams(location.search).get('notrack')}catch(e){}if(q!=='1'&&q!=='0')return;
  var n=d.createElement('div');n.setAttribute('role','status');n.style.cssText='position:fixed;left:50%;top:12px;transform:translateX(-50%);z-index:99999;background:#10294B;color:#fff;padding:10px 16px;border-radius:8px;font:600 14px/1.3 Poppins,Arial,sans-serif;box-shadow:0 4px 16px rgba(0,0,0,.25);max-width:92vw;text-align:center';
  n.textContent=q==='1'?'Visits from this device are no longer counted.':'Visits from this device are counted again.';d.body.appendChild(n);setTimeout(function(){n.remove()},6000)})();
/* visitor still on the page, with the tab visible, after 30 seconds */
setTimeout(function(){if(d.visibilityState==='visible')track('stayed_30s',{})},30000);
d.addEventListener('click',function(e){
  var a=e.target.closest('a,button');if(!a)return;
  /* the full configurator reports its own buttons, after the postcode is checked and the picture is made */
  if(a.closest('#wz')&&/\bgo-(wa|dl)\b/.test(a.className))return;
  var h=a.getAttribute('href')||'',where=a.closest('header,.navbar,.mbar,footer,.trust,.cfg,.hero,.quote-sec,.cta-band,.box')||{};var loc=(where.className||'').toString().split(' ')[0]||'page';
  if((h.indexOf('https://wa.me/')===0||h.indexOf('https://api.whatsapp.com/')===0||h.indexOf('whatsapp:')===0||a.classList.contains('go-wa'))&&loaded.ads&&(getConsent()||{}).marketing)gtag('event','conversion',{'send_to':'AW-18607697661/GnPHCKS50s0dEP3d66hF'});
  /* Google Ads "Click to call" conversion (phone number clicks) */
  if(h.indexOf('tel:')===0&&loaded.ads&&(getConsent()||{}).marketing)gtag('event','conversion',{'send_to':'AW-18607697661/cfVvCKqvw88dEP3d66hF','value':1.0,'currency':'GBP'});
  if(a.classList.contains('go-wa')){track('send_design_whatsapp',{location:'configurator'});track('design_complete',{action:'whatsapp'});return}
  if(a.classList.contains('go-quote')){track('design_complete',{action:'quote'});return}
  if(a.classList.contains('go-dl')){track('design_complete',{action:'download'});return}
  if(h.indexOf('tel:')===0)track('phone_click',{location:loc});
  else if(h.indexOf('https://wa.me/')===0)track('whatsapp_click',{location:loc});
  else if(h.indexOf('mailto:')===0)track('email_click',{location:loc});
},true);
$$('.cfg').forEach(function(c){var started=false;c.addEventListener('click',function(e){if(!started&&e.target.closest('[data-k]')){started=true;track('configurator_start',{style:(c.querySelector('[data-k=style][aria-pressed=true]')||{}).textContent||''})}})});
/* quote enquiries: counted once, when the enquiry is confirmed (in the page or on the thank-you page) */
function leadSent(need){track('generate_lead',{form:'quote',product:need});
  if(loaded.ads&&(getConsent()||{}).marketing)gtag('event','conversion',{'send_to':'AW-18607697661/DEtRCK2vw88dEP3d66hF'})}
if(d.body.classList.contains('thanks')){var lead=null;try{lead=sessionStorage.getItem('sdg-lead');sessionStorage.removeItem('sdg-lead')}catch(e){}if(lead){track('generate_lead',{form:'quote',product:lead});window.__sdgLeadConv=true}}

/* ---------- cookie banner: Accept / Reject / Manage ---------- */
var GA=de.getAttribute('data-ga'),GTM=de.getAttribute('data-gtm'),PIX=de.getAttribute('data-pixel');
var KEY='sdg-consent-v1';
function getConsent(){try{return JSON.parse(localStorage.getItem(KEY)||'null')}catch(e){return null}}
function setConsent(c){try{localStorage.setItem(KEY,JSON.stringify(c))}catch(e){}}
var ADS='AW-18607697661';
var loaded={};
function loadGoogleTag(id){if(loaded.google)return;loaded.google=1;var g=d.createElement('script');g.async=true;g.src='https://www.googletagmanager.com/gtag/js?id='+id;d.head.appendChild(g);gtag('js',new Date())}
function applyConsent(c){
  gtag('consent','update',{analytics_storage:c.analytics?'granted':'denied',ad_storage:c.marketing?'granted':'denied',ad_user_data:c.marketing?'granted':'denied',ad_personalization:c.marketing?'granted':'denied'});
  if(c.analytics&&GTM&&!loaded.gtm){loaded.gtm=1;dataLayer.push({'gtm.start':Date.now(),event:'gtm.js'});var s=d.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtm.js?id='+GTM;d.head.appendChild(s)}
  if(NOTRACK)return;
  if(c.analytics&&GA&&!loaded.ga){loaded.ga=1;window.__sdgGA=true;loadGoogleTag(GA);gtag('config',GA)}
  if(c.marketing&&!loaded.ads){loaded.ads=1;loadGoogleTag(ADS);gtag('config',ADS)}
  /* Google Ads "Website quote form" conversion, sent once on the thank-you page after a real enquiry */
  if(c.marketing&&loaded.ads&&window.__sdgLeadConv){window.__sdgLeadConv=false;gtag('event','conversion',{'send_to':'AW-18607697661/DEtRCK2vw88dEP3d66hF'})}
  if(c.marketing&&PIX&&!loaded.px){loaded.px=1;!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,d,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init',PIX);fbq('track','PageView')}
}
var cb=$('#cookie');
if(cb&&(GA||GTM||PIX||ADS)){
  var prefs=$('.ck-prefs',cb),boxA=$('[data-ck=analytics]',cb),boxM=$('[data-ck=marketing]',cb);
  var show=function(manage){cb.classList.add('show');prefs.hidden=!manage;$('[data-c=save]',cb).hidden=!manage;$('[data-c=manage]',cb).hidden=!!manage;var c=getConsent()||{};boxA.checked=!!c.analytics;boxM.checked=!!c.marketing};
  var done=function(c){c.time=new Date().toISOString();setConsent(c);cb.classList.remove('show');applyConsent(c)};
  $('[data-c=all]',cb).addEventListener('click',function(){done({analytics:true,marketing:true})});
  $('[data-c=none]',cb).addEventListener('click',function(){done({analytics:false,marketing:false})});
  $('[data-c=manage]',cb).addEventListener('click',function(){show(true)});
  $('[data-c=save]',cb).addEventListener('click',function(){done({analytics:boxA.checked,marketing:boxM.checked})});
  $$('[data-cookie-settings]').forEach(function(l){l.addEventListener('click',function(e){e.preventDefault();show(true)})});
  var c0=getConsent();if(c0)applyConsent(c0);else show(false);
}

/* ---------- homepage cover video: silent loop, still image while loading and for reduced motion ---------- */
(function(){var v=document.querySelector('.hero2-video');if(!v)return;
  if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  function startCover(){
    var s=document.createElement('source');s.src=v.dataset.src;s.type='video/mp4';v.appendChild(s);
    v.addEventListener('playing',function(){v.classList.add('on')});v.addEventListener('error',function(){v.remove()},true);
    v.load();var p=v.play();if(p&&p.catch)p.catch(function(){});
  }
  function afterLoad(){requestAnimationFrame(function(){requestAnimationFrame(startCover);});}
  if(document.readyState==='complete')afterLoad();else window.addEventListener('load',afterLoad,{once:true});
})();

/* ---------- header height -> anchor offset, so jumped-to headings sit fully below the fixed header ---------- */
(function(){var h=document.querySelector('.site-head');if(!h)return;
  var set=function(){var st=getComputedStyle(h).position,ht=(st==='fixed'||st==='sticky')?h.getBoundingClientRect().height:0;
    var nb=document.querySelector('.navbar');if(st!=='fixed'&&st!=='sticky'&&nb&&/fixed|sticky/.test(getComputedStyle(nb).position))ht=nb.getBoundingClientRect().height;
    document.documentElement.style.setProperty('--hh',Math.round(ht+14)+'px')};
  set();window.addEventListener('resize',set);
  if(location.hash){var t=document.getElementById(location.hash.slice(1));if(t)setTimeout(function(){t.scrollIntoView()},60)}
})();
})();
