/* Sam Double Glazing Ltd — window & door configurator (8 steps).
   One set of rules feeds the drawing, the 3D view, the summary, the reference and the enquiry, so they cannot disagree.
   Left and right always mean: as seen from outside. */
(function(){
'use strict';
var root=document.getElementById('wz');if(!root)return;
var $=function(s,c){return (c||root).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||root).querySelectorAll(s))};
var RULES=JSON.parse(root.getAttribute('data-rules')||'{}');
var COLOURS={};$$('.sw[data-k=out]').forEach(function(b){COLOURS[b.dataset.v]=b.title});
var HANDLES={White:'#f2f2f2',Chrome:'#c9ccd1',Black:'#222',Gold:'#c9a24a'};
/* the seven products on the first page */
var PRODUCTS=[
  {id:'casement',product:'windows',style:'Casement',name:'Casement Windows',sub:'The usual UK window. Opens from the side or the top.',w:1200,h:1200},
  {id:'tilt-and-turn',product:'windows',style:'Tilt & Turn',name:'Tilt & Turn Windows',sub:'Tilts in for air, or opens inwards like a door.',w:1200,h:1200},
  {id:'bay',product:'windows',style:'Bay Window',name:'Bay Windows',sub:'Three sections that stand out from the wall.',w:2400,h:1500},
  {id:'sash',product:'windows',style:'Sash Window',name:'Sash Windows',sub:'Two sashes that slide up and down.',w:900,h:1400},
  {id:'french',product:'french',style:'',name:'French Doors',sub:'A classic pair of doors.',w:1500,h:2100},
  {id:'sliding',product:'sliding',style:'',name:'Sliding Patio Doors',sub:'Large glass panels that slide sideways.',w:2400,h:2100},
  {id:'bifold',product:'bifold',style:'',name:'Bi-fold Doors',sub:'Fold the doors back and open up the wall.',w:2400,h:2100}
];
function cur(s){return PRODUCTS.filter(function(p){return p.product===s.product&&(p.product!=='windows'||p.style===s.style)})[0]||PRODUCTS[0]}
var FAN_H=(RULES.windows||{}).fanlight_height||300;
var FRESH={product:'windows',material:'uPVC',style:'Casement',w:1200,h:1200,panels:2,open:[true,false],hinge:[],wd:null,fan:null,fanH:FAN_H,
  sides:'None',sideL:0,sideR:0,light:'None',lightN:1,light1:false,lightOpen:[false,false],bayW:0,bayA:45,sashR:.5,mode:'all',main:'Right',
  out:'#f7f7f5',in:'#f7f7f5',glass:'Clear',glaze:'Double',bars:'No',grid:'Auto',handle:'Chrome',dir:'Outward',view:'out',step:1,prev:null};
function copy(o){return JSON.parse(JSON.stringify(o))}
var st=copy(FRESH);
var started=false;function track(n,p){if(window.sdgTrack)window.sdgTrack(n,p||{})}
function touched(){if(!started){started=true;track('configurator_start',{product:cur(st).id})}}
function clamp(v,a,b){return Math.max(a,Math.min(b,v))}
function opp(v){return v==='Left'?'Right':'Left'}
function sum(a){return a.reduce(function(x,y){return x+y},0)}

/* ---------- rules: what can be made (numbers are in data/configurator.json) ---------- */
function rw(){var r=RULES.windows||{};return{min:r.min_panel||450,max:r.max_panel||800,fix:r.max_fixed||1200,two:r.two_panel_max||1300,three:r.three_panel_max||2000,fanFrom:r.fanlight_from||1000,sideMinH:r.side_hung_min_height||700,lim:r.max_panels||6}}
function rt(){var t=(RULES.windows||{}).tilt_turn||{};return{min:t.min_panel||550,max:t.max_panel||1100}}
function rf(){var r=RULES.french||{};return{dMin:r.door_min||1000,dMax:r.door_max||1600,sMin:r.side_min||300,sMax:r.side_max||1200,dh:r.door_height||2100,dhMax:r.door_height_max||2300,lMin:r.light_min||200,lOpen:r.light_opening_min||300}}
function limits(s){
  var r=RULES[s.product]||{},l=s.product==='windows'?(s.style==='Bay Window'?r.bay:s.style==='Sash Window'?r.sash:s.style==='Tilt & Turn'?(r.tilt_turn||{}).limits:null)||r.limits:r.limits;
  l=l||{w:[300,8000],h:[300,3000]};return{w0:l.w[0],w1:l.w[1],h0:l.h[0],h1:l.h[1]};
}
function isCas(s){return s.product==='windows'&&s.style==='Casement'}
function isTT(s){return s.product==='windows'&&s.style==='Tilt & Turn'}
function isBay(s){return s.product==='windows'&&s.style==='Bay Window'}
function isSash(s){return s.product==='windows'&&s.style==='Sash Window'}
/* panel widths in mm; they always add up to the overall width */
function widths(s){
  var n=s.panels,i,a;
  if(isBay(s)){var b=baySide(s);return[b].concat(share(s.w-2*b,Math.max(1,n-2)),b)}
  if(isSash(s))return[s.w];
  if(s.product==='french'){var f=frWidths(s),d1=Math.round(f.door/2);a=[d1,f.door-d1];if(f.l)a.unshift(f.l);if(f.r)a.push(f.r);return a}
  if(s.wd&&s.wd.length===n&&sum(s.wd)===s.w)return s.wd.slice();
  return share(s.w,n);
}
/* equal whole millimetres that add up exactly */
function share(w,n){var a=[],i;for(i=0;i<n;i++)a.push(Math.round(w*(i+1)/n)-Math.round(w*i/n));return a}
/* Bay with two equal angled sides, so the centre stays parallel to the wall. The overall width is measured straight across the wall;
   bayCasement is the real width of each angled frame, baySide the part of the wall it covers, bayOut how far the bay stands out. */
function bayRad(s){return(s.bayA||45)*Math.PI/180}
function bayCasement(s){var R=rw();return Math.round(clamp(s.bayW||s.w*.28,R.min,Math.max(R.min,Math.min(R.max,(s.w-R.min)/2/Math.cos(bayRad(s))))))}
function baySide(s){return Math.floor(bayCasement(s)*Math.cos(bayRad(s)))}
function bayOut(s){return Math.round(bayCasement(s)*Math.sin(bayRad(s)))}
function bayRange(s){var c=s.w-2*baySide(s),R=rw(),lo=Math.max(1,Math.ceil(c/R.fix));return{c:c,lo:lo,hi:Math.max(lo,Math.min(4,Math.floor(c/R.min)))}}
function bayLights(s){return s.open.length-2}
/* real frame width of each panel (in a bay the angled sides are wider than the wall they cover) */
function frames(s){var w=widths(s);if(isBay(s))w[0]=w[w.length-1]=bayCasement(s);return w}
/* sash window: height of the top sash; half the window unless the customer moves the meeting rail */
function sashTop(s){return Math.round(s.h*s.sashR)}
var SASH=[.35,.65];
function sashText(s){var t=sashTop(s),b=s.h-t;return'top sash '+t+' mm, bottom sash '+b+' mm high'+(t===b?' (equal halves)':'')}
/* side a panel is hinged on */
function hingeOf(s,k){var h=s.hinge&&s.hinge[k];if(h==='left'||h==='right')return h;if(isBay(s))return k===0||(k<s.panels-1&&k-1<(s.panels-2)/2)?'left':'right';return s.panels===1||k<s.panels/2?'left':'right'}
/* the hinge side of every panel written down, before the number of panels changes, so a customer's choice stays with its panel */
function keepHinges(s){return s.open.map(function(v,k){return s.hinge[k]||(v===true?hingeOf(s,k):null)})}
/* another number of panes in the centre of a bay: existing panes keep their opening and hinge, new ones are fixed */
function bayPanes(s,n){
  if(s.open.length===n+2)return;
  var h=keepHinges(s),e=s.open.length-1,o=s.open.slice(1,e).slice(0,n),g=h.slice(1,e).slice(0,n);while(o.length<n){o.push(false);g.push(null)}
  if(s.fan){var f=s.fan.slice(1,e).slice(0,n);while(f.length<n)f.push(s.fan[1]);s.fan=[s.fan[0]].concat(f,s.fan[e])}
  s.open=[s.open[0]].concat(o,s.open[e]);s.hinge=[h[0]].concat(g,h[e]);s.panels=n+2;
}
/* small push-open windows along the top: casement and bay windows */
function hasFan(s){return!!s.fan&&(isCas(s)||isBay(s))}
function topH(s){return clamp(Math.round(s.fanH||FAN_H),250,Math.max(250,Math.floor(s.h*.45)))}
/* which panel counts work at this width */
function countOK(s,n){
  var W=s.w,r=RULES[s.product]||{},R=rw();
  if(isBay(s)){var b=bayRange(s);return n>=b.lo+2&&n<=b.hi+2}if(isSash(s))return n===1;if(s.product==='french')return true;
  if(isTT(s)){var t=rt();return n>=1&&n<=R.lim&&W/n>=t.min&&W/n<=t.max}
  /* one panel may be narrow; as soon as there are two or more, each has to reach the minimum */
  if(s.product==='windows')return n>=1&&n<=R.lim&&W/n<=R.fix&&(n===1||W/n>=R.min);
  return n>=2&&n<=(r.max_panels||4)&&W/n>=(r.min_panel||600)&&W/n<=(r.max_panel||1000);
}
/* the usual panel count for a width, then fewer panels if they would come out too narrow */
function winCount(s){var W=s.w,R=rw(),n=W<=R.max?1:W<=R.two?2:W<=R.three?3:Math.min(R.lim,Math.max(4,Math.ceil(W/R.max)));while(n>1&&!countOK(s,n))n--;return n}
/* what one window panel may do at its size: side-hung, top-hung or fixed */
function kinds(s,k){
  var R=rw(),w=frames(s)[k],a=[];
  if(isTT(s)){var t=rt();if(w>=t.min&&w<=t.max)a.push(true);if(w<=R.fix)a.push(false);return a.length?a:[true]}
  var hh=hasFan(s)?s.h-topH(s):s.h;
  if(w<=R.max&&hh>=R.sideMinH)a.push(true);if(w<=R.fix)a.push('top');a.push(false);return a;
}
/* French doors: side panels and pair of doors always add up to the overall width */
function frWidths(s){
  var R=rf(),L=s.sides==='Left'||s.sides==='Both',Rr=s.sides==='Right'||s.sides==='Both',n=(L?1:0)+(Rr?1:0);if(!n)return{l:0,r:0,door:s.w};
  var auto=Math.round(clamp((s.w-1300)/n,Math.max(R.sMin,(s.w-R.dMax)/n),Math.min(R.sMax,(s.w-R.dMin)/n)));
  var l=L?(s.sideL||auto):0,r=Rr?(s.sideR||auto):0,d=s.w-l-r;
  if(d<R.dMin||d>R.dMax||(L&&(l<R.sMin||l>R.sMax))||(Rr&&(r<R.sMin||r>R.sMax))){l=L?auto:0;r=Rr?auto:0;d=s.w-l-r}
  return{l:l,r:r,door:d};
}
function sidesNeed(v){var R=rf(),n=v==='Both'?2:v==='None'?0:1;return{min:R.dMin+n*R.sMin,max:R.dMax+n*R.sMax}}
function sidesOK(s,v){var q=sidesNeed(v);return s.w>=q.min&&s.w<=q.max}
/* a window above French doors is offered above 2100 mm; the doors get the rest of the height */
function lightAllowed(s){return s.product==='french'&&s.h>rf().dh}
function lightNeeded(s){return s.product==='french'&&s.h>rf().dhMax}
function hasLight(s){return lightAllowed(s)&&s.light!=='None'}
function lightH(s){return Math.max(rf().lMin,s.h-rf().dh)}
function lightCanOpen(s){return lightH(s)>=rf().lOpen}
/* the choice for one window and the two choices for a pair are kept apart, so nothing is lost when the customer switches */
function lightWish(s){return s.lightN===2?s.lightOpen.slice(0,2):[!!s.light1]}
function lightOpens(s){return hasLight(s)&&lightCanOpen(s)?lightWish(s):Array(s.lightN).fill(false)}
/* bi-fold: which panels fold to which side. "mainN" panels belong to the set that carries the main handle */
function stacks(s){
  var n=s.panels,M=s.main,O=opp(M);
  if(s.mode==='master'&&n>2)return[{side:O,n:n-1,main:false},{side:M,n:1,main:true}];
  if(s.mode==='split'&&n>3){var a=Math.ceil(n/2),b=n-a;if(a%2===0&&b%2===1){var t=a;a=b;b=t}return[{side:M,n:a,main:true},{side:O,n:b,main:false}]}
  return[{side:O,n:n,main:true}];
}
/* one door that opens on its own exists only when the set with the main handle has an odd number of panels */
function hasTraffic(s){return s.product==='bifold'&&stacks(s).some(function(q){return q.main&&q.n%2===1})}
/* per panel, from the left: side it folds to, whether it is the panel with the main handle, whether it has a pull handle inside */
function leaves(s){
  var n=s.panels,L=[];stacks(s).forEach(function(q){for(var i=0;i<q.n;i++){var k=q.side==='Left'?i:n-1-i;L[k]={to:q.side,main:q.main&&i===q.n-1,pull:(i===0&&q.n>1)||(!q.main&&q.n>1&&i===q.n-1),alone:q.n===1}}});return L;
}
/* sliding: direction of each panel, seen from outside: 1 = to the right, -1 = to the left, 2 = either way, 0 = fixed */
function slides(s){
  var n=s.panels;if(s.open.every(Boolean)){if(n===3)return[1,2,-1];if(n===4)return[1,-1,1,-1]}
  return s.open.map(function(o,k){if(!o)return 0;var left=k<n/2,inn=s.open[left?k+1:k-1],out=s.open[left?k-1:k+1],d=left?1:-1;return inn&&out===false?-d:d});
}
/* The sliding doors worked out once, in mm: tracks, sizes, how far each panel can go and what stays open. The 3D model uses exactly these numbers.
   A handle stands out from the frame, so a panel with one stops before the handle would touch its neighbour. */
function slideGeo(s){
  var n=s.panels,alu=s.material==='Aluminium',F=alu?45:58,S=alu?58:85,lap=S*.86,iw=s.w-2*F,d=slides(s),all=s.open.every(Boolean),k,i,
    to=d.map(function(v,k){return v?k+(v===2?1:v):k}),track=Array(n).fill(0),used={},solo=Array(n).fill(false),full=Array(n).fill(1);
  if(all){track=n===2?[0,1]:n===3?[0,1,2]:[0,1,1,0];if(n===2)full=[.5,.5];if(n===3)solo[1]=true;if(n===4)solo[0]=solo[3]=true}
  else d.forEach(function(v,k){if(!v)return;while(d[to[k]])to[k]+=v;used[to[k]]=(used[to[k]]||0)+1;track[k]=used[to[k]]});
  /* handle on the stile a panel leaves behind, where that stile closes on the frame or meets a panel going the other way */
  var hd=d.map(function(v,k){if(!v||v===2)return false;var b=k-v;return b<0||b>=n||d[b]===-v});
  var lp=function(k){return track[k]===track[k-1]?-4:lap},sumL=0,x=[F];for(k=1;k<n;k++)sumL+=lp(k);var pw=(iw+sumL)/n;for(k=1;k<n;k++)x.push(x[k-1]+pw-lp(k));
  var c=S/2+25,go=d.map(function(v,k){if(!v)return 0;var far=x[to[k]]-x[k],m=Math.abs(far)-(hd[k]||hd[to[k]]?c:0);return(far<0?-1:1)*m});
  /* what is left open when the doors are fully open */
  var at=x.map(function(a,k){var b=a+(solo[k]?0:go[k]*full[k]);return[b,b+pw]}).sort(function(a,b){return a[0]-b[0]}),gaps=[],e=F;
  at.forEach(function(q){if(q[0]-e>40)gaps.push([Math.round(e),Math.round(q[0])]);e=Math.max(e,q[1])});if(s.w-F-e>40)gaps.push([Math.round(e),Math.round(s.w-F)]);
  return{F:F,S:S,pw:pw,x:x,track:track,tracks:Math.max.apply(null,track)+1,go:go,full:full,solo:solo,handle:hd,gaps:gaps};
}
/* Georgian bars: one calculation for every picture. part: main | top (small top lights) | sashTop | sashLow */
function grid(s,w,h,part){
  if(s.bars==='No'||s.product==='sliding'||s.product==='bifold')return null;if(s.bars==='Top'&&part==='sashLow')return null;
  var c=clamp(Math.round(w/260),2,5),r=clamp(Math.round(h/300),1,7);
  if(s.grid!=='Auto'){var m=s.grid.split('x');c=+m[0];r=part==='top'?1:+m[1]}
  return[c,r];
}
function anyOpen(s){
  if(s.product!=='windows'||isSash(s))return true;
  return s.open.some(Boolean)||!!(s.fan&&s.fan.some(Boolean));
}

/* ---------- drawing ---------- */
function shade(hex,f){var n=parseInt(hex.slice(1),16),r=n>>16,g=n>>8&255,b=n&255;var m=function(c){return Math.max(0,Math.min(255,Math.round(f<0?c*(1+f):c+(255-c)*f)))};return 'rgb('+m(r)+','+m(g)+','+m(b)+')'}
var uid=0;
function draw(s,opt){
  opt=opt||{};var id='w'+(uid++),mir=(opt.view||s.view)==='in',col=mir?s['in']:s.out,wood=col.indexOf('wood:')===0,base=col.replace('wood:',''),edge=shade(base,base==='#f7f7f5'?-.25:-.35),hi=shade(base,.15);
  var frame=wood?'url(#wd'+id+')':base,hc=HANDLES[s.handle]||'#c9ccd1';
  var OBS=s.glass!=='Clear',GF=s.glass==='Satin'?'url(#sa'+id+')':OBS?'url(#sb'+id+')':'url(#gl'+id+')',MK=OBS?'#6b7885':'#5b7489';
  var PLAIN=!!opt.plain&&(s.product==='windows'||s.product==='sliding'),door=s.product!=='windows';
  var MAX=opt.size||340,W=s.w,H=s.h,sc=Math.min(MAX/W,MAX/H),w=W*sc,h=H*sc,P=14,F=clamp(70*sc,7,16),S=clamp(55*sc,5,12),o=[],X=P,Y=P;
  var defs='<defs><linearGradient id="gl'+id+'" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2f1fb"/><stop offset=".55" stop-color="#b9d9ee"/><stop offset="1" stop-color="#8dbcd9"/></linearGradient>'+
   '<linearGradient id="rf'+id+'" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'+
   '<linearGradient id="sa'+id+'" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3f6f8"/><stop offset="1" stop-color="#dde5eb"/></linearGradient>'+
   '<linearGradient id="sb'+id+'" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6edf2"/><stop offset="1" stop-color="#cbd8e1"/></linearGradient>'+
   '<filter id="st'+id+'" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.32" numOctaves="2" seed="4" result="n"/><feDiffuseLighting in="n" surfaceScale="2.6" lighting-color="#ffffff" result="l"><feDistantLight azimuth="225" elevation="48"/></feDiffuseLighting><feComposite in="l" in2="SourceGraphic" operator="in"/></filter>'+
   '<pattern id="fr'+id+'" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#e8eef3"/><circle cx="2" cy="2" r="1.1" fill="#fff"/><circle cx="5" cy="4.5" r=".8" fill="#d0dbe4"/></pattern>'+
   '<pattern id="wd'+id+'" width="44" height="12" patternUnits="userSpaceOnUse"><rect width="44" height="12" fill="'+base+'"/><path d="M0 3Q11 1 22 3T44 3M0 8Q13 10 24 8T44 9" stroke="'+shade(base,-.3)+'" stroke-width="1.1" fill="none" opacity=".55"/></pattern></defs>';
  function R(x,y,ww,hh,f,ex){o.push('<rect x="'+x.toFixed(1)+'" y="'+y.toFixed(1)+'" width="'+Math.max(0,ww).toFixed(1)+'" height="'+Math.max(0,hh).toFixed(1)+'" fill="'+f+'" '+(ex||'')+'/>')}
  function glass(x,y,ww,hh,g){
    R(x,y,ww,hh,GF,'stroke="'+edge+'" stroke-width="1"');
    if(s.glass==='Satin')R(x,y,ww,hh,'#fff','opacity=".3"');
    if(s.glass==='Stippolyte')R(x,y,ww,hh,'#fff','filter="url(#st'+id+')" style="mix-blend-mode:multiply" opacity=".75"');
    if(!OBS)o.push('<polygon points="'+(x+ww*.12).toFixed(1)+','+y.toFixed(1)+' '+(x+ww*.4).toFixed(1)+','+y.toFixed(1)+' '+(x+ww*.04).toFixed(1)+','+(y+hh*.5).toFixed(1)+' '+x.toFixed(1)+','+(y+hh*.36).toFixed(1)+'" fill="url(#rf'+id+')" opacity=".85"/>');
    if(s.glaze==='Triple'){var tq=Math.max(1.6,S*.32);R(x+tq,y+tq,ww-2*tq,hh-2*tq,'none','stroke="'+edge+'" stroke-width=".8" opacity=".75"')}
    if(g){var b=Math.max(2,S*.35),i;for(i=1;i<g[0];i++)R(x+ww*i/g[0]-b/2,y,b,hh,frame,'data-bar="v"');for(i=1;i<g[1];i++)R(x,y+hh*i/g[1]-b/2,ww,b,frame,'data-bar="h"')}
  }
  function leaf(x,y,ww,hh,g){R(x,y,ww,hh,frame,'stroke="'+edge+'" stroke-width="1.2" rx="1"');glass(x+S,y+S,ww-2*S,hh-2*S,g)}
  function vert(x,y,L){R(x-2.5,y-L/2,5,L,hc,'rx="2.5" stroke="rgba(0,0,0,.25)" data-handle="1"')}
  function flat(x,y){var L=clamp(150*sc,12,26);R(x-L/2,y-2.5,L,5,hc,'rx="2.5" stroke="rgba(0,0,0,.25)" data-handle="1"')}
  function lever(x,y){var L=clamp(180*sc,14,30);o.push('<rect x="'+(x-3).toFixed(1)+'" y="'+(y-7).toFixed(1)+'" width="6" height="14" rx="3" fill="'+hc+'" stroke="rgba(0,0,0,.25)" data-handle="1"/><rect x="'+(x-2).toFixed(1)+'" y="'+y.toFixed(1)+'" width="4" height="'+(L*.7).toFixed(1)+'" rx="2" fill="'+hc+'" stroke="rgba(0,0,0,.25)"/>')}
  var VL=clamp(180*sc,14,30);
  function line(d,dash){if(!PLAIN)o.push('<path d="'+d+'" stroke="'+MK+'" stroke-width="1.3" fill="none" stroke-dasharray="'+(dash||'6 5')+'" opacity=".8"/>')}
  function n1(v){return v.toFixed(1)}
  /* opening marks: the point of the V is on the hinge side */
  function vmark(x,y,ww,hh,hg){var a=hg==='left'?x:x+ww,b=hg==='left'?x+ww:x;line('M'+n1(b)+' '+n1(y)+' L'+n1(a)+' '+n1(y+hh/2)+' L'+n1(b)+' '+n1(y+hh),s.dir==='Inward'?'2 0':'')}
  function ttmark(x,y,ww,hh,hg){var a=hg==='left'?x:x+ww,b=hg==='left'?x+ww:x;line('M'+n1(x)+' '+n1(y)+' L'+n1(x+ww/2)+' '+n1(y+hh*.42)+' L'+n1(x+ww)+' '+n1(y));line('M'+n1(b)+' '+n1(y+hh*.42)+' L'+n1(a)+' '+n1(y+hh*.71)+' L'+n1(b)+' '+n1(y+hh))}
  function tmark(x,y,ww,hh,dash){line('M'+n1(x)+' '+n1(y+hh)+' L'+n1(x+ww/2)+' '+n1(y)+' L'+n1(x+ww)+' '+n1(y+hh),dash)}
  function word(x,y,ww,a,b){var f=clamp(ww*.15,7,13);o.push('<text x="'+n1(x+ww/2)+'" y="'+n1(y)+'" font-family="Poppins, Arial, sans-serif" font-size="'+n1(f)+'" font-weight="700" fill="#10294B" text-anchor="middle"><tspan x="'+n1(x+ww/2)+'">'+a+'</tspan><tspan x="'+n1(x+ww/2)+'" dy="'+n1(f*1.1)+'">'+b+'</tspan></text>')}
  /* outer frame with sill or threshold */
  R(X,Y,w,h,frame,'stroke="'+edge+'" stroke-width="1.5" rx="2"');
  if(door)R(X-3,Y+h-Math.max(4,F*.5),w+6,Math.max(4,F*.5),'#9aa3ad','rx="1"');else R(X-6,Y+h-2,w+12,Math.max(6,F*.8),hi,'stroke="'+edge+'" stroke-width="1" rx="2"');
  var ix=X+F,iy=Y+F,iw=w-2*F,ih=h-2*F-(door?F*.2:0),wd=widths(s),n=wd.length,i;
  /* x position of each panel in the picture; seen from inside the order is turned round */
  function lay(ws){var t=sum(ws),a=[],c=ix,q;for(q=0;q<ws.length;q++){var k=mir?ws.length-1-q:q,ww=iw*ws[k]/t;a.push({k:k,x:c,w:ww,first:q===0,last:q===ws.length-1});c+=ww}return a}
  function side(hg){return mir?(hg==='left'?'right':'left'):hg}
  function mull(p,y,hh){if(!p.last)R(p.x+p.w-F*.18,y,Math.max(2,F*.36),hh,frame,'stroke="'+edge+'" stroke-width=".6"')}
  function cell(p){var g=Math.max(1,F*.18);return{x:p.x+(p.first?0:g),w:p.w-(p.first?0:g)-(p.last?0:g)}}
  /* side-hung, top-hung, tilt and turn or fixed panel; window handles are inside, so they show in the inside view only */
  function win(c,y,hh,kind,hg,g,noHandle){
    if(!kind){glass(c.x,y,c.w,hh,g);return}
    leaf(c.x,y,c.w,hh,g);
    if(kind==='top'){tmark(c.x+S,y+S,c.w-2*S,hh-2*S,s.dir==='Inward'&&!noHandle?'2 0':'');if(mir)flat(c.x+c.w/2,y+hh-S*.55);return}
    if(kind==='tt')ttmark(c.x+S,y+S,c.w-2*S,hh-2*S,hg);else vmark(c.x+S,y+S,c.w-2*S,hh-2*S,hg);
    if(mir)lever(hg==='left'?c.x+c.w-S*.55:c.x+S*.55,y+hh*.5);
  }
  if(isSash(s)){
    /* the upper sash runs outside, the lower sash inside, so the nearer one is drawn last */
    var mr=Math.max(5,S*1.15),half=ih*sashTop(s)/H,up={y:iy,h:half+mr*.5},lo={y:iy+half-mr*.5,h:ih-half+mr*.5};
    var box=function(b,front){if(front)R(ix-1,b.y+2,iw+2,b.h,'rgba(0,0,0,.18)','rx="1"');R(ix,b.y,iw,b.h,frame,'stroke="'+edge+'" stroke-width="1.4" rx="1"');var top=b===up?S:mr,bot=b===up?mr:S*1.25;glass(ix+S,b.y+top,iw-2*S,b.h-top-bot,b===up?grid(s,W,sashTop(s),'sashTop'):grid(s,W,H-sashTop(s),'sashLow'))};
    if(mir){box(up,false);box(lo,true)}else{box(lo,false);box(up,true)}
    var hy=up.y+up.h,hl=Math.max(6,mr*1.3),hw=Math.max(4,S*.75);
    [ix,ix+iw-hw].forEach(function(x){o.push('<path d="M'+n1(x)+' '+n1(hy)+' h'+n1(hw)+' v'+n1(hl*.55)+' q0 '+n1(hl*.45)+' -'+n1(hw/2)+' '+n1(hl*.45)+' q-'+n1(hw/2)+' 0 -'+n1(hw/2)+' -'+n1(hl*.45)+'z" fill="'+frame+'" stroke="'+edge+'" stroke-width=".9"/>')});
    if(mir){flat(ix+iw*.5,lo.y+mr*.2);[ix+iw*.25,ix+iw*.75].forEach(function(x){R(x-6,lo.y+lo.h-S*1.05,12,4,hc,'rx="2" stroke="rgba(0,0,0,.25)" data-handle="1"')})}
    var ax=ix+iw+F*.5,ay=iy+ih*.5;
    if(!PLAIN)o.push('<path d="M'+n1(ax)+' '+n1(ay-16)+' l-4 6 m4 -6 l4 6 M'+n1(ax)+' '+n1(ay-16)+' V'+n1(ay+16)+' l-4 -6 m4 6 l4 -6" stroke="#5b7489" stroke-width="1.4" fill="none" stroke-linecap="round" opacity=".8"/>');
  }else if(isBay(s)){
    /* the sides lean back towards the wall: smaller at the outer ends from outside, smaller at the centre from inside */
    var dep=Math.min(ih*.16,iw*bayOut(s)/W*.3),dO=mir?0:dep,dC=mir?dep:0,top=iy,bot=iy+ih,fw=frames(s);
    var part=function(x0,d0,x1,d1,kind,hg,g,v0,v1){
      var e=S/(x1-x0),yy=function(k,v){var d=d0+(d1-d0)*k,t=top+d,b=bot-d;return t+(b-t)*v},at=function(k,f){var t=yy(k,v0)+S,b=yy(k,v1)-S;return t+(b-t)*f},
        pts=function(k,b){var q=b?S:0,a=x0+(x1-x0)*k,z=x0+(x1-x0)*(1-k);return n1(a)+','+n1(yy(k,v0)+q)+' '+n1(z)+','+n1(yy(1-k,v0)+q)+' '+n1(z)+','+n1(yy(1-k,v1)-q)+' '+n1(a)+','+n1(yy(k,v1)-q)};
      o.push('<polygon points="'+pts(0,0)+'" fill="'+frame+'" stroke="'+edge+'" stroke-width="1.4"/><polygon points="'+pts(e,1)+'" fill="'+GF+'" stroke="'+edge+'"/>');
      if(s.glass==='Stippolyte')o.push('<polygon points="'+pts(e,1)+'" fill="#fff" filter="url(#st'+id+')" style="mix-blend-mode:multiply" opacity=".75"/>');
      var i,k,x;if(g){var bw=Math.max(2,S*.35);for(i=1;i<g[0];i++){k=e+(1-2*e)*i/g[0];x=x0+(x1-x0)*k;R(x-bw/2,at(k,0),bw,at(k,1)-at(k,0),frame,'data-bar="v"')}for(i=1;i<g[1];i++)o.push('<path data-bar="h" d="M'+n1(x0+S)+' '+n1(at(e,i/g[1]))+' L'+n1(x1-S)+' '+n1(at(1-e,i/g[1]))+'" stroke="'+frame+'" stroke-width="'+n1(bw)+'" fill="none"/>')}
      if(!kind)return;
      if(kind==='top'){line('M'+n1(x0+S)+' '+n1(at(e,1))+' L'+n1((x0+x1)/2)+' '+n1(at(.5,0))+' L'+n1(x1-S)+' '+n1(at(1-e,1)));if(mir)flat((x0+x1)/2,at(.5,1)+S*.45);return}
      var L=hg==='left',f=L?1-e:e,t=L?e:1-e;line('M'+n1(x0+(x1-x0)*f)+' '+n1(at(f,0))+' L'+n1(x0+(x1-x0)*t)+' '+n1(at(t,.5))+' L'+n1(x0+(x1-x0)*f)+' '+n1(at(f,1)));
      if(mir)lever(L?x1-S*.55:x0+S*.55,yy(.5,(v0+v1)/2));
    };
    var bf=hasFan(s)?s.fan:null,ft=bf?(topH(s)*sc-F)/ih:0;
    lay(wd).forEach(function(p,q){var a=q===0?dO:dC,b=q===n-1?dO:dC,k=p.k;
      if(bf)part(p.x,a,p.x+p.w,b,bf[k]?'top':false,'left',grid(s,fw[k],topH(s),'top'),0,ft);
      part(p.x,a,p.x+p.w,b,s.open[k],side(hingeOf(s,k)),grid(s,fw[k],H-(bf?topH(s):0),'main'),ft,1)});
  }else if(s.product==='windows'){
    var fan=hasFan(s)?s.fan:null,fh=fan?topH(s)*sc-F:0,tb=fan?Math.max(3,F*.36):0,tt=isTT(s);
    lay(wd).forEach(function(p){
      var c=cell(p),k=p.k,y=iy,hh=ih,kd=s.open[k];
      if(fan){win(c,iy,fh-tb/2,fan[k]?'top':false,'left',grid(s,wd[k],topH(s),'top'));y=iy+fh+tb/2;hh=ih-fh-tb/2}
      win(c,y,hh,tt&&kd?'tt':kd,side(hingeOf(s,k)),grid(s,wd[k],s.h-(fan?topH(s):0),'main'));mull(p,iy,ih);
    });
    if(fan)R(ix,iy+fh-tb/2,iw,tb,frame,'stroke="'+edge+'" stroke-width=".8"');
  }else if(s.product==='french'){
    var y0=iy,hh0=ih,lt=hasLight(s);
    if(lt){var lh=lightH(s),lp=lh*sc-F,lo2=lightOpens(s);lay(Array(s.lightN).fill(1)).forEach(function(p){var c=cell(p);win(c,iy,lp-F*.4,lo2[p.k]?'top':false,'left',grid(s,W/s.lightN,lh,'top'),true);mull(p,iy,lp-F*.4)});R(ix,iy+lp-F*.4,iw,F*.8,frame,'stroke="'+edge+'" stroke-width=".8"');y0=iy+lp+F*.4;hh0=ih-lp-F*.4}
    var f=frWidths(s),d0=f.l?1:0,dh=H-(lt?lightH(s):0);
    lay(wd).forEach(function(p){
      var c=cell(p),k=p.k,isD=k===d0||k===d0+1,g=grid(s,isD?f.door/2:wd[k],dh,'main');
      if(!isD){glass(c.x,y0,c.w,hh0,g);mull(p,y0,hh0);return}
      var hg=side(k===d0?'left':'right'),mn=(k===d0)===(s.main==='Left');leaf(c.x,y0,c.w,hh0,g);vmark(c.x+S,y0+S,c.w-2*S,hh0-2*S,hg);lever(hg==='left'?c.x+c.w-S*.55:c.x+S*.55,y0+hh0*.52);
      if(mn&&!opt.size&&!PLAIN)word(c.x,y0+hh0*.2,c.w,'MAIN','DOOR');mull(p,y0,hh0);
    });
  }else if(s.product==='sliding'){
    var dr=slides(s),hh2=slideGeo(s).handle;
    lay(wd).forEach(function(p){
      var c=cell(p),d=dr[p.k]*(mir?-1:1);leaf(c.x-(d?2:0),iy,c.w+(d?4:0),ih,null);mull(p,iy,ih);if(!d)return;
      if(hh2[p.k])R((d>0?c.x+S*.6:c.x+c.w-S*.6)-2.5,iy+ih*.42,5,Math.max(24,ih*.16),hc,'rx="2.5" stroke="rgba(0,0,0,.25)" data-handle="1"');
      var two=Math.abs(d)===2;if(two)d=1;var hf=Math.max(0,Math.min(c.w*.28,(c.w-2*S)*.4)),hd=Math.min(hf*.6,ih*.055),mx2=c.x+c.w/2,ax2=mx2+d*hf,ay2=iy+ih*.5;
      if(hf>0&&!PLAIN)o.push('<path data-dir="'+d+'" d="M'+n1(mx2-d*hf)+' '+n1(ay2)+' L'+n1(ax2)+' '+n1(ay2)+' M'+n1(ax2-d*hd)+' '+n1(ay2-hd*.65)+' L'+n1(ax2)+' '+n1(ay2)+' L'+n1(ax2-d*hd)+' '+n1(ay2+hd*.65)+(two?' M'+n1(mx2-hf+hd)+' '+n1(ay2-hd*.65)+' L'+n1(mx2-hf)+' '+n1(ay2)+' L'+n1(mx2-hf+hd)+' '+n1(ay2+hd*.65):'')+'" stroke="'+MK+'" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>');
    });
  }else{ /* bi-fold */
    var lv=leaves(s),tr=hasTraffic(s),ps=lay(wd),zy=Y+h+Math.max(10,F)+4,zz='';
    ps.forEach(function(p){
      var c=cell(p),q=lv[p.k],to=side(q.to.toLowerCase()),fr=to==='left'?c.x+c.w-S*.55:c.x+S*.55,my=iy+ih*.5;leaf(c.x,iy,c.w,ih,null);mull(p,iy,ih);
      vmark(c.x+S,iy+S,c.w-2*S,ih-2*S,to);
      if(!q.alone){var sg2=to==='left'?-1:1,cx=c.x+c.w/2,ex=to==='left'?c.x+S*2:c.x+c.w-S*2;if(!PLAIN)o.push('<path d="M'+n1(cx)+' '+n1(my)+' L'+n1(ex)+' '+n1(my)+' m'+(-7*sg2)+' -5 l'+(7*sg2)+' 5 l'+(-7*sg2)+' 5" stroke="'+MK+'" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')}
      if(q.main){vert(fr,iy+ih*.52,VL);if(tr&&!opt.size)word(c.x,iy+ih*.2,c.w,'MAIN','DOOR')}
      if(q.pull&&mir)vert(fr,iy+ih*.5,VL*.6);
    });
    /* plan line under the doors: sets that fold zigzag, a door on its own stays straight */
    var ys=[],st2=stacks(s);for(i=0;i<=n;i++)ys.push(0);st2.forEach(function(q){for(var i=1;i<=q.n;i++){if(q.n>1&&i%2)ys[q.side==='Left'?i:n-i]=7}});if(mir)ys.reverse();
    ys.forEach(function(v,i){zz+=(i?' L':'M')+n1(X+w*i/n)+' '+n1(zy+v)});o.push('<path d="'+zz+'" stroke="#10294B" stroke-width="1.6" fill="none" opacity=".5"/>');
  }
  var VW=w+P*2,VH=h+P*2+(s.product==='bifold'?26:10);
  return '<svg viewBox="0 0 '+VW.toFixed(0)+' '+VH.toFixed(0)+'" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'+cur(s).name+', '+s.w+' by '+s.h+' mm, '+(mir?'seen from inside':'seen from outside')+'">'+defs+o.join('')+'</svg>';
}

/* ---------- layouts ---------- */
var KIND={side:'Side-hung',top:'Top-hung',fixed:'Fixed',tt:'Tilt and turn'};
function kindName(s,v){return isTT(s)&&v?KIND.tt:v==='top'?KIND.top:v?KIND.side:KIND.fixed}
/* a short name made from the layout itself, so a card can never promise something else */
function layoutName(s){
  var a=s.open.map(function(v){return kindName(s,v).toLowerCase()}),n=a.length,t,mid=a.slice(1,-1),f=s.fan,c=f?f.filter(Boolean).length:0;
  if(n>3&&a[0]===a[n-1]&&mid.every(function(x){return x===mid[0]}))t=a[0]===mid[0]?n+' '+a[0]:a[0]+' each end, '+mid[0]+' in the middle';else t=n>1&&a.every(function(x){return x===a[0]})?(n===2?'two ':n+' ')+a[0]:a.join(' + ');
  if(f)t+=c===0?', fixed top lights':c===n?(n>1?', push-open top lights above all':', push-open top light above'):', push-open top light above panel '+f.map(function(v,k){return v?k+1:0}).filter(Boolean).join(' and ');
  return t.charAt(0).toUpperCase()+t.slice(1);
}
function fitKinds(s){var ch=false;s.open=s.open.map(function(v,k){var a=kinds(s,k);if(a.indexOf(v)>=0)return v;ch=true;return v===true&&a.indexOf('top')>=0?'top':false});return ch}
function sameLay(a,b){var f=function(s){return JSON.stringify([s.panels,s.open,s.fan,s.sides,s.product==='bifold'?s.mode:0])};return f(a)===f(b)}
/* ready-made layouts for the chosen size: complete designs, each checked against the same rules as the design itself */
function suggestions(){
  var p=st.product,W=st.w,r=RULES[p]||{},out=[],R=rw(),i,n;
  var add=function(patch,label,sub,no){var c=copy(st);c.wd=null;c.hinge=[];c.fan=null;c.view='out';Object.keys(patch).forEach(function(k){c[k]=patch[k]});if(p==='windows'&&!no)fitKinds(c);out.push({s:c,label:label||layoutName(c),sub:sub||'',no:no||''})};
  if(isSash(st)){add({panels:1,open:[true]},'Vertical sliding sash',sashText(st).replace(/^t/,'T'));return out}
  if(isBay(st)){n=clamp(st.open.length-2,bayRange(st).lo,bayRange(st).hi);var tl=st.h>=R.fanFrom,L=[['Both sides open, fixed centre',true,false,true]];
    if(tl)L.push(['Both sides open, push-open top lights above all',true,false,true,2],['Both sides open, push-open top lights above the centre',true,false,true,1],['Fixed below, push-open top lights above all',false,false,false,2]);
    L.push(['Left side opens',true,false,false],['Right side opens',false,false,true],['Both sides open, top-hung centre',true,'top',true]);
    L.forEach(function(q){add({panels:n+2,open:[q[1]].concat(Array(n).fill(q[2]),q[3]),fan:q[4]?[q[4]===2].concat(Array(n).fill(true),q[4]===2):null},q[0],'Sides '+bayCasement(st)+' mm · centre '+bayRange(st).c+' mm in '+n+(n===1?' pane':' panes')+(q[4]?' · top lights '+topH(st)+' mm high':''))});return out}
  if(p==='windows'){
    n=winCount(st);var tt=isTT(st),fanOK=!tt&&st.h>=R.fanFrom,fill=function(v){return Array(n).fill(v)},ends=function(v,m){var a=fill(m);a[0]=a[n-1]=v;return a},T='top';
    if(n===1){add({panels:1,open:[true]});if(fanOK){add({panels:1,open:[true],fan:[true]});add({panels:1,open:[false],fan:[true]})}if(!tt){add({panels:1,open:[T]});add({panels:1,open:[false]})}}
    else if(n===2){add({panels:2,open:[true,false]});if(fanOK){add({panels:2,open:[true,false],fan:[false,true]});add({panels:2,open:[true,true],fan:[true,true]});add({panels:2,open:[false,false],fan:[true,true]})}add({panels:2,open:[false,true]});add({panels:2,open:[true,true]});if(!fanOK&&!tt)add({panels:2,open:[T,T]})}
    else{add({panels:n,open:ends(true,false)});if(fanOK){add({panels:n,open:ends(true,false),fan:ends(false,true)});add({panels:n,open:ends(true,false),fan:fill(true)});add({panels:n,open:fill(false),fan:fill(true)})}else{add({panels:n,open:fill(true)});if(!tt)add({panels:n,open:ends(T,false)});add({panels:n,open:ends(false,true)})}}
    var seen=[];return out.filter(function(x){if(seen.some(function(y){return sameLay(x.s,y.s)}))return false;seen.push(x);return true}).slice(0,6).map(function(x){var w=widths(x.s);x.sub=(x.s.panels===1?'Width '+W+' mm':'Each panel about '+Math.round(w[0]/10)*10+' mm')+(x.s.fan?' · top lights '+topH(x.s)+' mm high':'');return x});
  }
  if(p==='french'){
    [['None','Pair of doors, no side panels'],['Left','Pair of doors + left side panel'],['Right','Pair of doors + right side panel'],['Both','Pair of doors + 2 side panels']].forEach(function(q){
      var ok=sidesOK(st,q[0]),need=sidesNeed(q[0]),c=copy(st);c.sides=q[0];c.sideL=c.sideR=0;var f=frWidths(c);
      add({sides:q[0],sideL:0,sideR:0,panels:2,open:[true,true]},q[1],ok?'Doors '+f.door+' mm'+(f.l||f.r?' · side '+(f.l&&f.r?'panels ':'panel ')+(f.l||f.r)+' mm':''):st.w<need.min?'Needs a width of at least '+need.min+' mm':'Only up to '+need.max+' mm wide',ok?'':'x')});
    return out;
  }
  var lo=Math.max(2,Math.ceil(W/(r.max_panel||1000))),hi=Math.max(lo,Math.min(r.max_panels||4,Math.floor(W/(r.min_panel||600))));
  for(n=lo;n<=hi&&n<lo+3;n++){var each='Each panel about '+Math.round(W/n/10)*10+' mm';
    if(p==='sliding'){var pat=n===2?[true,false]:n===3?[true,false,true]:[false,true,true,false];add({panels:n,open:pat},n+' panels: '+(n===2?'left slides, right fixed':n===3?'ends slide, centre fixed':'centre pair slides, ends fixed'),each);add({panels:n,open:Array(n).fill(true)},n===2?'2 panels: both slide':n+' panels: all slide',(n===2?'Left slides right, right slides left':n===3?'Runs on 3 tracks':'Opens in the middle or at the ends')+' · '+each)}
    else{add({panels:n,open:Array(n).fill(true),mode:'all'},n+' panels, all to one side',each)}}
  return out;
}
/* make the design valid for its size. Returns a message when something the customer chose had to change. */
function fit(sized){
  var m='',n=st.panels,want=st.product==='french'?2:isSash(st)?1:n;
  if(isBay(st)){
    /* the two sides keep their choice; only the number of centre panes follows the width */
    if(st.open.length<3){st.open=[true,false,true];st.hinge=[];st.fan=null}
    var rg=bayRange(st),was=st.open.length-2;bayPanes(st,st.panels?clamp(was,rg.lo,rg.hi):rg.lo);
    if(sized&&st.open.length-2!==was)m='The centre now has '+(st.open.length-2)+(st.open.length===3?' pane':' panes')+' to suit the size.';
    st.panels=st.open.length;st.wd=null;if(st.fan&&(st.fan.length!==st.panels||st.h<rw().fanFrom)){st.fan=null;m='The top lights were removed: the window is not tall enough for them.'}
    if(fitKinds(st))m='One or more openings changed to suit the size.';return m;
  }
  if(st.product==='french'){
    st.panels=2;st.open=[true,true];
    if(!sidesOK(st,st.sides)){st.sides=sidesOK(st,'None')?'None':sidesOK(st,'Both')?'Both':'Right';m='The side panels changed to suit this width.'}
    if(!lightAllowed(st))st.light='None';else if(lightNeeded(st)&&st.light==='None'){st.light='Fixed';m='At this height a window above the doors is needed, so we added one.'}
    if(sized&&hasLight(st)&&!lightCanOpen(st)&&lightWish(st).some(Boolean))m='At this height the window above the doors is only '+lightH(st)+' mm high, too low to open, so it is fixed for now. Your choice comes back if you make the doors taller.';
    return m;
  }
  if(!countOK(st,want)||st.open.length!==want){var had=st.panels,sg=suggestions().filter(function(x){return!x.no})[0];useLayout(sg.s);if(had!==st.panels&&st.product!=='windows'||had!==st.panels&&(isCas(st)||isTT(st)))m='Your layout now has '+st.panels+(st.panels===1?' panel':' panels')+' to suit the size.'}
  st.panels=st.open.length;
  if(st.wd&&sum(st.wd)!==st.w){var t=sum(st.wd),a=st.wd.map(function(v){return Math.round(v*st.w/t)});a[a.length-1]+=st.w-sum(a);st.wd=a.length===st.panels&&a.every(function(v){return v>=rw().min&&v<=rw().fix})?a:null}
  if(st.wd&&(st.wd.length!==st.panels||(isTT(st)&&!st.open.some(function(v,k){return v&&kinds(st,k)[0]===true}))))st.wd=null;
  if(st.product==='windows'){
    if(!isCas(st))st.fan=null;if(st.fan&&(st.fan.length!==st.panels||st.h<rw().fanFrom)){st.fan=null;m='The top lights were removed: the window is not tall enough for them.'}
    /* a wider window: rather than turn a side-hung opening into something else, use the usual number of panels */
    if(sized&&isCas(st)&&st.panels!==winCount(st)&&st.open.some(function(v,k){return v===true&&kinds(st,k)[0]!==true})&&st.h>=rw().sideMinH){var hadFan=!!st.fan;useLayout(suggestions()[0].s);if(hadFan&&st.h>=rw().fanFrom)st.fan=Array(st.panels).fill(true);m='Your layout now has '+st.panels+(st.panels===1?' panel':' panels')+' to suit the size.'}
    if(!isSash(st)&&fitKinds(st))m='One or more openings changed to suit the size.';
    if(isTT(st)&&!st.open.some(Boolean)){var k=0;while(k<st.panels&&kinds(st,k)[0]!==true)k++;st.open[Math.min(k,st.panels-1)]=true}
  }
  if(st.product==='sliding'&&!st.open.some(Boolean))st.open[0]=true;
  if(st.product==='bifold'){st.open=Array(st.panels).fill(true);if((st.mode==='master'&&st.panels<3)||(st.mode==='split'&&st.panels<4))st.mode='all'}
  return m;
}
function useLayout(c){['panels','open','fan','wd','hinge','sides','sideL','sideR','mode'].forEach(function(k){st[k]=copy({v:c[k]}).v})}
function note(t){$$('.wz-note').forEach(function(e){e.textContent=t||'';e.hidden=!t})}
function pick(P){ /* a new product starts clean; colours, glass and handle colour stay as chosen */
  var k=copy(FRESH);['out','in','glass','glaze','handle','view','step'].forEach(function(q){k[q]=st[q]});st=k;
  st.product=P.product;st.style=P.style;st.w=P.w;st.h=P.h;if(P.product==='bifold')st.material='Aluminium';if(P.style==='Tilt & Turn')st.dir='Inward';
  st.panels=0;fit();
}
function pickStyle(v){
  if(st.style===v)return;
  /* bay and sash windows start from their own size; the earlier size comes back afterwards unless it was changed */
  var p=st.prev;if(p&&st.w===p.aw&&st.h===p.ah){st.w=p.w;st.h=p.h}st.prev=null;
  st.style=v;st.dir=v==='Tilt & Turn'?'Inward':'Outward';if(v==='Sash Window')st.material='uPVC';else if(st.bars==='Top')st.bars='Yes';st.grid='Auto';
  var L=limits(st),w=clamp(v==='Bay Window'?Math.max(st.w,2400):v==='Sash Window'&&st.w>L.w1?1200:st.w,L.w0,L.w1),h=clamp(v==='Bay Window'?1500:st.h,L.h0,L.h1);
  if(w!==st.w||h!==st.h){st.prev={w:st.w,h:st.h,aw:w,ah:h};st.w=w;st.h=h;note('Size set to '+w+' × '+h+' mm to suit this style. You can change it in the Size step.')}
  st.panels=0;st.open=[];st.hinge=[];st.fan=null;st.wd=null;st.bayW=0;st.sashR=.5;fit();
}

/* ---------- summary: every text and the reference come from here ---------- */
function handSide(s,k){return hingeOf(s,k)==='left'?'right':'left'}
function oneText(s,k,v){return kindName(s,v).toLowerCase()+(v===true?' (hinges '+hingeOf(s,k)+', handle '+handSide(s,k)+')':v==='top'?' (handle at the bottom)':'')}
function fanText(s){
  if(!hasFan(s))return'';var n=s.fan.length,c=s.fan.filter(Boolean).length;
  return'. Top lights along the top, '+topH(s)+' mm high: '+(n===1?(c?'push-open':'fixed'):c===n?'all push-open':!c?'all fixed':s.fan.map(function(v,k){return'number '+(k+1)+' '+(v?'push-open':'fixed')}).join(', '));
}
function layoutText(s){
  var n=s.panels,w=widths(s),eq=!s.wd;
  if(isSash(s))return'Two sashes that slide up and down: '+sashText(s);
  if(isBay(s)){var fr=frames(s),bn=n-2;return'Bay with a straight centre and two sides angled at '+s.bayA+'°, standing out about '+bayOut(s)+' mm. Left side, '+fr[0]+' mm wide: '+oneText(s,0,s.open[0])+'; '+s.open.slice(1,-1).map(function(v,k){return'centre'+(bn>1?' pane '+(k+1):'')+', '+fr[k+1]+' mm wide: '+oneText(s,k+1,v)}).join('; ')+'; right side, '+fr[n-1]+' mm wide: '+oneText(s,n-1,s.open[n-1])+fanText(s)}
  if(s.product==='windows')return(n===1?'1 panel: '+oneText(s,0,s.open[0]):n+' panels from left to right: '+s.open.map(function(v,k){return'panel '+(k+1)+' '+oneText(s,k,v)}).join('; ')+(eq?'':'. Panel widths '+w.join(' / ')+' mm'))+fanText(s);
  if(s.product==='french'){var f=frWidths(s);return'Pair of doors '+f.door+' mm wide'+(f.l&&f.r?', fixed side panels '+f.l+' mm (left) and '+f.r+' mm (right)':f.l?', fixed left side panel '+f.l+' mm':f.r?', fixed right side panel '+f.r+' mm':', no side panels')}
  if(s.product==='sliding')return n+' panels from left to right: '+slides(s).map(function(d,k){return'panel '+(k+1)+' '+(d===2?'slides either way':d?'slides to the '+(d>0?'right':'left'):'fixed')}).join('; ')+'. '+slideGeo(s).tracks+' tracks';
  var q=stacks(s);return n+' panels: '+(q.length===1?'all '+n+' fold to the '+q[0].side.toLowerCase():q.map(function(x){return x.n===1?'1 door opens to the '+x.side.toLowerCase():x.n+' fold to the '+x.side.toLowerCase()}).join(', '));
}
function openText(s){
  if(s.product==='sliding'||isSash(s)||!anyOpen(s))return'';
  if(isTT(s))return'Inward: tilts in at the top, turns in like a door';
  return(isBay(s)?'Outward':s.dir)+(s.product==='windows'?'':s.dir==='Inward'?' (into the room)':' (to the garden)');
}
function barsText(s){
  if(s.bars==='No'||s.product==='sliding'||s.product==='bifold')return'';
  var g=s.grid==='Auto'?null:s.grid.split('x'),t=g?g[0]+' across × '+g[1]+' down in each main pane':'Standard layout, about 260 × 300 mm squares';
  if(isSash(s)&&g)t=(g[0]*g[1])+' over '+(s.bars==='Top'?1:g[0]*g[1])+(s.bars==='Top'?' (bars in the top sash only)':'');return t;
}
/* [label, value, step to edit it] */
function rows(s){
  s=s||st;var P=cur(s),r=[['Product',{casement:'Casement window','tilt-and-turn':'Tilt and turn window',bay:'Bay window',sash:'Vertical sliding sash window',french:'French doors',sliding:'Sliding patio doors',bifold:'Bi-fold doors'}[P.id],1],['Material',s.material,2],['Size',s.w+' mm wide × '+s.h+' mm high',4],['Layout',layoutText(s),5]],o=openText(s),b=barsText(s);
  if(s.product==='french')r.push(['Main door',s.main+' door (opens first)',2]);
  if(s.product==='bifold')r.push(hasTraffic(s)?['Main door',mainPanelText(s)+', opens on its own',2]:['Main handle',mainPanelText(s)+'. No door opens on its own in this layout',2]);
  if(o)r.push(['Opening',o,s.product==='windows'?5:2]);
  if(hasLight(s)){var lo=lightOpens(s);r.push(['Window above the doors',lightH(s)+' mm high, '+(s.lightN===2?'two equal windows: left '+(lo[0]?'opens outward':'fixed')+', right '+(lo[1]?'opens outward':'fixed'):'one full-width window, '+(lo[0]?'opens outward (push-out)':'fixed')),5])}
  r.push(['Colour outside',COLOURS[s.out],3],['Colour inside',COLOURS[s['in']],3],['Glass',glassText(s),6]);
  if(b)r.push(['Georgian bars',b,6]);if(anyOpen(s))r.push(['Handles',s.handle+(s.product==='windows'?', on the inside':''),6]);
  return r;
}
function glassText(s){var g=s.glaze.toLowerCase()+' glazing';return s.glass==='Clear'?'Clear '+g:'Obscure '+g+', '+s.glass}
function mainPanelText(s){var k=0;leaves(s).forEach(function(q,i){if(q.main)k=i});return'Panel '+(k+1)+' from the left'}
var LR='Left, right and panel numbers are as seen from outside.';
function summaryText(s){return rows(s).map(function(r){return r[0]+': '+r[1]}).join('; ')+'. '+LR}
/* Everything physical, panel by panel from the left: what each part is, its width, how it opens, its hinge and its handle.
   The same design always gives the same text; any real change gives a new one. The reference is made from it, and it is the key for stored pictures. */
function parts(s){
  var w=frames(s),n=w.length;
  if(isSash(s))return[['top sash',sashTop(s)],['bottom sash',s.h-sashTop(s)]];
  if(s.product==='french'){var f=frWidths(s),o=[],lm=s.main==='Left',h=Math.round(f.door/2);if(f.l)o.push(['fixed side panel',f.l]);o.push([lm?'main door':'second door',h,'hinge left','handle right'],[lm?'second door':'main door',f.door-h,'hinge right','handle left']);if(f.r)o.push(['fixed side panel',f.r]);return o}
  if(s.product==='sliding'){var g=slideGeo(s);return slides(s).map(function(d,k){return[d?'slides':'fixed',w[k],d,'track '+g.track[k],g.handle[k]?'handle':'']})}
  if(s.product==='bifold')return leaves(s).map(function(q,k){return['folds',w[k],q.to,q.alone?'on its own':'',q.main?'main handle':'',q.pull?'pull inside':'']});
  return s.open.map(function(v,k){return[(isBay(s)?(k===0||k===n-1?'bay side ':'bay centre '):'')+kindName(s,v),w[k],v===true?'hinge '+hingeOf(s,k):'',v===true?'handle '+handSide(s,k):v==='top'?'handle bottom':'']});
}
function spec(s){
  var lt=hasLight(s),fan=hasFan(s);
  return JSON.stringify([cur(s).id,s.material,s.w,s.h,parts(s),openText(s),fan?['top lights',topH(s)].concat(s.fan):0,lt?['window above',lightH(s),s.lightN].concat(lightOpens(s)):0,
    s.product==='french'?s.main:0,s.product==='bifold'?stacks(s):0,isBay(s)?['bay',s.bayA,bayOut(s)]:0,s.out,s['in'],s.glass,s.glaze,barsText(s)?[s.bars,s.grid]:0,anyOpen(s)?s.handle:0]);
}
function refCode(s){
  var t=spec(s||st),a=2166136261,b=5381,i;for(i=0;i<t.length;i++){a=Math.imul(a^t.charCodeAt(i),16777619)>>>0;b=(Math.imul(b,33)^t.charCodeAt(i))>>>0}
  a=Math.imul(a^(a>>>15),2246822519)>>>0;b=Math.imul(b^(b>>>13),3266489917)>>>0;return'SDG-'+('0000'+a.toString(36)).slice(-4).toUpperCase()+('000'+b.toString(36)).slice(-3).toUpperCase();
}

/* ---------- page ---------- */
var view=$('.wz-svg'),steps=$$('.wz-steps button'),panes=$$('.wz-pane'),back=$('.btn-back'),next=$('.btn-next');
function esc(t){return String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function btn(act,on,label,small,dis){return'<button type="button" data-act="'+act+'" aria-pressed="'+!!on+'"'+(dis?' disabled':'')+'>'+label+(small?'<small>'+small+'</small>':'')+'</button>'}
function ask(title,hint,list,cls){return'<h3>'+title+'</h3>'+(hint?'<p class="hint small">'+hint+'</p>':'')+'<div class="opts '+(cls||'')+'">'+list.join('')+'</div>'}
var SFO=' <small>(seen from outside)</small>';
function num(act,label,v){return'<label class="numf">'+label+'<input type="number" inputmode="numeric" step="10" data-num="'+act+'" value="'+v+'"><i>mm</i></label>'}
function renderProducts(){
  var box=$('.prods'),c=cur(st);box.innerHTML='';
  PRODUCTS.forEach(function(P){
    var keep=st,b=document.createElement('button');st=copy(FRESH);pick(P);var t=st;st=keep;
    b.type='button';b.className='prod';b.dataset.id=P.id;b.setAttribute('aria-pressed',c.id===P.id);
    b.innerHTML='<span class="pv">'+draw(t,{size:150,view:'out'})+'</span><b>'+P.name+'</b><small>'+P.sub+'</small>';
    b.addEventListener('click',function(){touched();note('');if(cur(st).id!==P.id){pick(P);track('product_selected',{product:P.id})}sync()});box.appendChild(b);
  });
}
function renderSugs(){
  var box=$('.sugs');box.innerHTML='';
  suggestions().forEach(function(x){
    var b=document.createElement('button');b.type='button';b.className='sug';b.disabled=!!x.no;b.setAttribute('aria-pressed',!x.no&&sameLay(x.s,st));
    b.innerHTML='<span class="pv">'+(x.no?'':draw(x.s,{size:90,view:'out'}))+'</span><span><b>'+esc(x.label)+'</b><small>'+esc(x.sub)+'</small></span>';
    b.addEventListener('click',function(){touched();var c=x.s,had=sameLay(c,st);if(!had){useLayout(c);note(fit())}sync()});box.appendChild(b);
  });
}
/* questions that matter most, asked in step 2, and again in the layout step */
function firstHtml(){
  var p=st.product,h='',M=st.main,O=opp(M).toLowerCase(),n=st.panels;
  if(p==='french')h=ask('Which is your main door?'+SFO,'The main door has the lock and opens first, every day. The other door opens after it.',[btn('main:Left',M==='Left','Left door'),btn('main:Right',M==='Right','Right door')],'two');
  if(p==='bifold'){
    var tr=hasTraffic(st),L=[];
    h=ask((tr?'Which side is your main door?':'Which side has the main handle?')+SFO,tr?'The main door opens on its own, so you can use it every day without folding the others.':'In this layout the panels fold in pairs, so no door opens on its own. The panel with the handle moves first.',[btn('main:Left',M==='Left','Left'),btn('main:Right',M==='Right','Right')],'two');
    if(n>2){L.push(btn('mode:all',st.mode==='all','All '+n+' panels to the '+O,n%2?'The main door opens on its own, or folds away with the others.':'They fold in pairs. No door opens on its own.'));
      L.push(btn('mode:master',st.mode==='master','Main door to the '+M.toLowerCase()+', the other '+(n-1)+' to the '+O,'The main door opens on its own side.'));
      if(n>3){var c=copy(st);c.mode='split';var q=stacks(c);L.push(btn('mode:split',st.mode==='split','Open from the middle: '+q[0].n+' to the '+q[0].side.toLowerCase()+', '+q[1].n+' to the '+q[1].side.toLowerCase(),hasTraffic(c)?'The main door is in the middle and opens on its own.':'Both sets fold in pairs. No door opens on its own.'))}
      h+=ask('How do the doors fold?'+SFO,'',L)}
  }
  if(p==='sliding'){
    var mask=function(a){return a.map(function(v){return v?1:0}).join('')},cu=mask(st.open),Q=n===2?[['10','Left slides, right fixed'],['01','Right slides, left fixed'],['11','Both slide','Left slides right, right slides left.']]:n===3?[['101','Both ends slide, centre fixed'],['011','Left fixed, the other two slide'],['110','Right fixed, the other two slide'],['111','All three slide']]:[['0110','Centre pair slides, ends fixed','They part in the middle.'],['1001','Ends slide, centre pair fixed'],['1111','All four slide']];
    h=ask('Which panels slide?'+SFO,'',Q.map(function(q){return btn('slide:'+q[0],cu===q[0],q[1],q[2])}))+'<p class="note">'+slideWidth(st)+'</p>';
  }
  return h;
}
/* how wide the doorway gets: measured from the same numbers the 3D model moves by */
function slideWidth(s){
  var g=slideGeo(s),z=g.gaps.map(function(q){return Math.round((q[1]-q[0])/10)*10}),t=z.reduce(function(a,b){return a+b},0);
  return'Fully open, this gives you about '+t+' mm of clear opening'+(z.length>1?', in '+z.length+' parts: '+z.join(' mm and ')+' mm':'')+'. It runs on '+g.tracks+' tracks'+(s.open.every(Boolean)&&s.panels===4?', and the end panels can be opened instead of the middle ones':'')+'. We confirm this at the survey.';
}
function panelRows(){
  var h='',w=widths(st),bay=isBay(st),names=bay?st.open.map(function(v,k){return k===0?'Left side':k===st.panels-1?'Right side':st.panels===3?'Centre':'Centre pane '+k}):null;
  st.open.forEach(function(v,k){
    var a=kinds(st,k),t=isTT(st),L=[];a.forEach(function(q){L.push(btn('kind:'+k+':'+(q===true?'side':q||'fixed'),v===q,t&&q?'Tilt & turn':q==='top'?'Top-hung':q?'Side-hung':'Fixed'))});
    h+='<div class="prow"><b>'+(names?names[k]:st.panels===1?'Window':'Panel '+(k+1))+'</b><div class="opts">'+L.join('')+'</div>'+
      (v===true?'<div class="opts sub"><span>Handle on the</span>'+btn('hand:'+k+':left',handSide(st,k)==='left','left')+btn('hand:'+k+':right',handSide(st,k)==='right','right')+'</div>':'')+
      (!bay&&st.panels>1?num('wd:'+k,'Width',w[k]):'')+'</div>';
  });
  return h;
}
function layHtml(){
  var p=st.product,h=p==='windows'?'':firstHtml(),n,L=[];
  if(p==='windows'&&!isSash(st)&&!isBay(st)||p==='sliding'||p==='bifold'){for(n=p==='windows'?1:2;n<=((RULES[p]||{}).max_panels||4);n++)if(countOK(st,n))L.push(btn('panels:'+n,st.panels===n,n+(n===1?' panel':' panels')));h+=ask('Number of panels','',L)}
  if(isBay(st)){
    var bg=bayRange(st),bn=st.open.length-2,B=[];for(n=bg.lo;n<=bg.hi;n++)B.push(btn('bayN:'+n,bn===n,n+(n===1?' pane':' panes')));
    h+='<h3>Shape of the bay</h3><p class="hint small">The overall width ('+st.w+' mm) is measured straight across the wall, from one end of the bay to the other. The sections below are the real frame widths.</p><div class="opts">'+[30,45,60].map(function(a){return btn('bayA:'+a,st.bayA===a,a+'° sides',a===30?'Shallow':a===45?'Standard':'Deep')}).join('')+'</div>'+
      '<div class="nums">'+num('bayW','Each side section',bayCasement(st))+num('bayC','Centre section',bg.c)+'</div><p class="note">It stands out from the wall by about '+bayOut(st)+' mm. Both sides are the same width, so the centre stays straight. If yours are different, tell us and we will measure it.</p>'+ask('Panes in the centre','',B);
  }
  if(p==='windows'&&!isSash(st)){
    h+='<h3>'+(isBay(st)?'Each part of the bay':st.panels===1?'How it opens':'Each panel, from left to right')+SFO+'</h3><div class="prows">'+panelRows()+'</div>';
    if(isCas(st)&&!st.open.some(function(v,k){return kinds(st,k)[0]===true}))h+='<p class="note">'+(st.h<rw().sideMinH?'This window is too low for a side-hung opening.':'A side-hung opening needs a panel of '+rw().max+' mm or less, and two panels need at least '+2*rw().min+' mm in total. For something else at this size, send it to us and we will check it at the survey.')+'</p>';
    if((isCas(st)||isBay(st))&&st.h>=rw().fanFrom){
      h+=ask('Small windows along the top (top lights)','They push open at the bottom, for fresh air.',[btn('fan:no',!st.fan,'None'),btn('fan:yes',!!st.fan,'Add push-open top lights')]);
      if(st.fan)h+='<div class="prows">'+st.fan.map(function(v,k){return'<div class="prow"><b>'+(isBay(st)?'Above '+(k===0?'left side':k===st.panels-1?'right side':'centre'+(st.panels>3?' pane '+k:'')):'Top light '+(k+1))+'</b><div class="opts">'+btn('fank:'+k+':1',v,'Push-open')+btn('fank:'+k+':0',!v,'Fixed')+'</div></div>'}).join('')+'</div>'+num('fanH','Height of the top lights',topH(st));
    }
    if(isCas(st))h+='<p class="note">Upstairs bedroom? Ask us about fire-escape hinges at your survey.</p>';
  }
  if(isSash(st)){var is=function(p){return sashTop(st)===Math.round(st.h*p/100)},eq=is(50);
    h+=ask('Height of the two sashes','',[btn('sash:50',eq,'Equal halves','Most common'),btn('sash:40',!eq&&is(40),'Smaller top sash','About 40 / 60'),btn('sash:60',!eq&&is(60),'Smaller bottom sash','About 60 / 40')])+num('sashT','Top sash height',sashTop(st))+'<p class="note">The bottom sash is '+(st.h-sashTop(st))+' mm high. Both slide up and down past each other, with the catch and lifts on the inside.</p>'}
  if(p==='french'){
    var f=frWidths(st),R=rf();
    h+=ask('Fixed glass panels beside the doors'+SFO,'',[['None','No side panels'],['Left','Left only'],['Right','Right only'],['Both','Both sides']].map(function(q){var ok=sidesOK(st,q[0]),e=sidesNeed(q[0]);return btn('sides:'+q[0],st.sides===q[0],q[1],ok?'':st.w<e.min?'Needs at least '+e.min+' mm':'Up to '+e.max+' mm',!ok)}),'four');
    if(f.l||f.r)h+='<div class="nums">'+(f.l?num('sideL','Left panel width',f.l):'')+(f.r?num('sideR','Right panel width',f.r):'')+num('door','Pair of doors, total width',f.door)+'</div>';
    h+=lightHtml();
  }
  return h;
}
function lightHtml(){
  if(!lightAllowed(st))return'';
  var R=rf(),need=lightNeeded(st),can=lightCanOpen(st),dh=st.h-lightH(st),on=hasLight(st),w=lightWish(st),two=st.lightN===2,
    h=ask('Window above the doors','Offered because the height is more than '+R.dh+' mm.',[btn('light:None',!on,'No window above',need?'Doors this tall need a window above':'Doors '+st.h+' mm high',need),btn('light:Fixed',on,'Window above','Doors '+dh+' mm, window '+lightH(st)+' mm')]);
  if(!on)return h;
  h+=ask('How many windows above?','',[btn('lightN:1',!two,'One, full width'),btn('lightN:2',two,'Two equal, with a centre bar')],'two')+
    '<div class="prows">'+w.map(function(v,k){return'<div class="prow"><b>'+(two?(k?'Right window':'Left window'):'Window')+'</b><div class="opts">'+btn('lo:'+k+':0',!v||!can,'Fixed')+btn('lo:'+k+':1',v&&can,'Push-out',can?'':'Needs a total height of '+(R.dh+R.lOpen)+' mm',!can)+'</div></div>'}).join('')+'</div>';
  if(can)h+='<p class="note">A push-out window opens outward, with its handle on the inside.</p>';
  if(dh<2000)h+='<p class="note">The doors would be '+dh+' mm high. That is low for a doorway, so we check it with you at the survey.</p>';
  return h;
}
function gridHtml(){
  if(st.bars==='No'||st.product==='sliding'||st.product==='bifold')return'';
  if(isSash(st))return ask('Traditional patterns','',[btn('sb:Yes:Auto',st.bars==='Yes'&&st.grid==='Auto','Standard'),btn('sb:Yes:3x2',st.bars==='Yes'&&st.grid==='3x2','6 over 6'),btn('sb:Yes:2x1',st.bars==='Yes'&&st.grid==='2x1','2 over 2'),btn('sb:Top:3x2',st.bars==='Top'&&st.grid==='3x2','6 over 1','Bars in the top sash only')]);
  return ask('Pattern in each main pane','Small panes across × down.',['Auto','2x2','2x3','3x2','3x3','2x4'].map(function(g){return btn('grid:'+g,st.grid===g,g==='Auto'?'Standard':g.replace('x',' × '))}));
}
function act(a){
  var q=a.split(':'),k=+q[1],m='';
  if(q[0]==='main'){st.main=q[1];st.view='out'}
  else if(q[0]==='mode')st.mode=q[1];
  else if(q[0]==='slide')st.open=q[1].split('').map(function(c){return c==='1'});
  else if(q[0]==='panels'){
    if(k===st.panels)return;
    if(st.product==='windows'){ /* panels already there keep their opening and hinge, new ones on the right are fixed */
      var h=keepHinges(st).slice(0,k),o=st.open.slice(0,k),f=st.fan&&st.fan.slice(0,k);while(o.length<k){o.push(false);h.push(null);if(f)f.push(f[f.length-1])}
      st.open=o;st.hinge=h;st.fan=f||null}
    else{st.hinge=[];st.open=st.product==='sliding'?(k===2?[true,false]:k===3?[true,false,true]:[false,true,true,false]):Array(k).fill(true)}
    st.panels=k;st.wd=null}
  else if(q[0]==='kind'){var v=q[2]==='side'?true:q[2]==='top'?'top':false;if(isTT(st)&&!v&&st.open.filter(Boolean).length===1&&st.open[k])m='At least one panel has to open in a tilt and turn window. For a fully fixed window choose Casement.';else st.open[k]=v}
  else if(q[0]==='hand'){while(st.hinge.length<st.panels)st.hinge.push(null);st.hinge[k]=q[2]==='left'?'right':'left'}
  else if(q[0]==='fan')st.fan=q[1]==='yes'?(st.fan||Array(st.panels).fill(true)):null;
  else if(q[0]==='fank')st.fan[k]=q[2]==='1';
  else if(q[0]==='sides'){if(st.sides!==q[1]){st.sides=q[1];st.sideL=st.sideR=0}}
  else if(q[0]==='light')st.light=q[1]==='None'?'None':'Fixed';
  else if(q[0]==='lightN')st.lightN=k;
  else if(q[0]==='lo'){if(st.lightN===2)st.lightOpen[k]=q[2]==='1';else st.light1=q[2]==='1'}
  else if(q[0]==='bayA')st.bayA=k;
  else if(q[0]==='bayN')bayPanes(st,k);
  else if(q[0]==='sash')st.sashR=k/100;
  else if(q[0]==='grid')st.grid=q[1];
  else if(q[0]==='sb'){st.bars=q[1];st.grid=q[2]}
  note(fit()||m);
}
/* panel, side and top light sizes typed by the customer */
function setNum(a,v){
  var q=a.split(':'),k=+q[1],R=rw(),F=rf(),m='';v=Math.round(v);if(!(v>0)){sync();return}
  if(q[0]==='wd'){
    var w=widths(st),n=w.length,lo=R.min,rest=st.w-v,t=st.w-w[k],i,last=-1,z=w.map(function(x,j){if(j===k)return v;last=j;return Math.round(x*rest/t)});z[last]+=st.w-sum(z);
    if(z.some(function(x){return x<lo||x>R.fix}))m='Panels have to be between '+lo+' and '+R.fix+' mm wide, and together '+st.w+' mm.';
    else if(isTT(st)&&z.some(function(x,j){return st.open[j]&&(x<rt().min||x>rt().max)}))m='A tilt and turn panel that opens has to be '+rt().min+' to '+rt().max+' mm wide.';else st.wd=z;
  }else if(q[0]==='fanH'){var mx=Math.floor(st.h*.45);if(v<250||v>mx)m='Top lights can be from 250 to '+mx+' mm high here.';st.fanH=clamp(v,250,mx)}
  else if(q[0]==='sashT'){var s0=Math.ceil(st.h*SASH[0]),s1=Math.floor(st.h*SASH[1]);if(v<s0||v>s1)m='At this height the top sash can be from '+s0+' to '+s1+' mm.';st.sashR=clamp(v,s0,s1)/st.h}
  else if(q[0]==='bayW'||q[0]==='bayC'){var bw=q[0]==='bayW'?v:Math.round((st.w-v)/2/Math.cos(bayRad(st))),old=st.bayW;st.bayW=bw;if(bayCasement(st)!==bw){st.bayW=old;m='Each side section has to be '+R.min+' to '+R.max+' mm wide, and the centre at least '+R.min+' mm.'}}
  else{
    var f=frWidths(st),l=f.l,r=f.r;if(q[0]==='sideL')l=v;else if(q[0]==='sideR')r=v;else{var left=st.w-v;if(l&&r){l=Math.round(left/2);r=left-l}else if(l)l=left;else r=left}
    var d=st.w-l-r;if(d<F.dMin||d>F.dMax||(f.l&&(l<F.sMin||l>F.sMax))||(f.r&&(r<F.sMin||r>F.sMax)))m='The pair of doors has to be '+F.dMin+' to '+F.dMax+' mm wide and each side panel '+F.sMin+' to '+F.sMax+' mm.';else{st.sideL=l;st.sideR=r}
  }
  var g=fit();note(m||g);sync();
}
function setPressed(){
  var w=st.product==='windows',open=anyOpen(st),dirQ=isCas(st)&&open;
  $$('[data-k]').forEach(function(b){var on=b.dataset.k==='bars'?(st.bars==='Top'?'Yes':st.bars)===b.dataset.v:String(st[b.dataset.k])===b.dataset.v;b.setAttribute('aria-pressed',on)});
  $$('.only-win').forEach(function(e){e.hidden=!w});
  $$('[data-group=material] [data-v="uPVC"]').forEach(function(e){e.hidden=st.product==='bifold'});$$('[data-group=material] [data-v="Aluminium"]').forEach(function(e){e.hidden=isSash(st)});
  $$('.bars-opt').forEach(function(e){e.hidden=st.product==='bifold'||st.product==='sliding'});$$('.handle-opt').forEach(function(e){e.hidden=!open});
  $$('.dir-first').forEach(function(e){e.hidden=!(st.product==='french'||st.product==='bifold')});$$('.dir-opt').forEach(function(e){e.hidden=!dirQ});$$('.tt-note').forEach(function(e){e.hidden=!isTT(st)});
  $('.cn-out').textContent=COLOURS[st.out];$('.cn-in').textContent=COLOURS[st['in']];sideLabel();
}
function sideLabel(){$$('[data-view]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.view===st.view)});$('.vlabel').textContent=st.view==='in'?'Seen from inside':'Seen from outside'}
function renderSpec(){
  $('.wz-dl').innerHTML=rows().map(function(r){return'<dt>'+r[0]+'</dt><dd>'+esc(r[1])+'</dd>'}).join('');
  var t='<tr><th>Reference</th><td>'+refCode()+'</td><td></td></tr>'+rows().map(function(r){return'<tr><th>'+r[0]+'</th><td>'+esc(r[1])+'</td><td><button type="button" class="edit" data-go="'+r[2]+'" aria-label="Edit '+r[0].toLowerCase()+'">Edit</button></td></tr>'}).join('')+'<tr><td colspan="3" class="lr">'+LR+' Sizes are approximate: we measure and confirm everything at your free survey.'+(st.glaze==='Triple'?' Triple glazing costs about 15 to 20% more than double glazing. Your quote will show the exact price.':'')+'</td></tr>';
  $('.spec').innerHTML=t;$$('.spec .edit').forEach(function(b){b.addEventListener('click',function(){go(+b.dataset.go)})});
}

/* ---------- postcode: one value, one check, two boxes ---------- */
var form=document.querySelector('#wz form.qform'),pcEl=$('.cfg-pc'),pcMsg=$('.cfg-pc-msg'),fPc=form&&form.postcode;
/* returns the tidy postcode, or nothing if it is not a full UK one (the check itself is in site.js, shared with the form) */
function goodPc(v){return window.sdgPostcode?window.sdgPostcode(v):''}
function setPc(v,from){
  if(from!==pcEl)pcEl.value=v;if(fPc&&from!==fPc)fPc.value=v;
  /* an old error never stays next to a new value */
  if(from!==fPc||goodPc(v)){pcMsg.hidden=true;pcEl.removeAttribute('aria-invalid');if(fPc){fPc.removeAttribute('aria-invalid');fPc.closest('.fld').classList.remove('bad')}}
  if(form)form.dispatchEvent(new CustomEvent('sdg-save'));
}
function badPc(){pcEl.setAttribute('aria-invalid','true');pcMsg.hidden=false;pcEl.focus()}
pcEl.addEventListener('input',function(){setPc(pcEl.value,pcEl)});
pcEl.addEventListener('blur',function(){var g=goodPc(pcEl.value);if(g)setPc(g)});
if(fPc)fPc.addEventListener('input',function(){setPc(fPc.value,fPc)});
/* after a reload both boxes start with the same value */
if(fPc&&pcEl.value!==fPc.value)setPc(pcEl.value||fPc.value);

/* ---------- enquiry form: filled from the design, never typed twice ---------- */
var picJob=0,picKey='',sentKey='',picBusy=false,sendB=form&&form.querySelector('.btn-send'),sendT=sendB&&sendB.querySelector('span'),sendWord=sendT&&sendT.textContent;
function setField(n,v){if(form&&form[n])form[n].value=v}
function holdSend(on){picBusy=on;if(!sendB||form.hidden)return;sendB.disabled=on;sendT.textContent=on?'Preparing your design picture…':sendWord}
function fillForm(){
  if(!form)return;var s=copy(st),key=spec(s),ref=refCode(s),P=cur(s);
  /* already sent: a changed design may be sent as a new enquiry, the same one is not sent twice */
  if(form.hidden){if(key===sentKey||!document.querySelector('#wz .ty-status.ok'))return;form.dispatchEvent(new CustomEvent('sdg-again'))}
  var nr=form.querySelector('input[name=need][data-need=install]');if(nr&&!form.querySelector('input[name=need]:checked')){nr.checked=true;nr.dispatchEvent(new Event('change',{bubbles:true}))}
  setField('product',P.name);setField('material',s.material);setField('width_mm',s.w);setField('height_mm',s.h);setField('colour_outside',COLOURS[s.out]);setField('colour_inside',COLOURS[s['in']]);
  setField('glass',glassText(s));setField('georgian_bars',barsText(s)||'None');setField('handles',anyOpen(s)?s.handle:'None (does not open)');setField('layout',layoutText(s));setField('design_reference',ref);
  setField('design_details','Configurator design (ref '+ref+') — '+summaryText(s));
  if(fPc&&pcEl.value)setPc(goodPc(pcEl.value)||pcEl.value.trim());
  $('.fd-ref').textContent=ref;$('.fd-list').innerHTML=rows(s).map(function(r){return'<dt>'+r[0]+'</dt><dd>'+esc(r[1])+'</dd>'}).join('');
  /* The picture goes with the enquiry too. It is made from this exact design, an older one is never kept,
     and the Send button waits for it: a few seconds at most, then the enquiry can go without it. */
  var pic=form.design_picture,say=$('.fd-pic'),im=$('.fd-img');if(!pic||(picKey===key&&(picBusy||pic.files.length)))return;
  var job=++picJob;picKey=key;try{pic.value=''}catch(e){}
  setField('design_picture_status','Not attached');say.textContent='Preparing the picture of your design…';im.hidden=true;holdSend(true);
  makePng(function(b){if(job!==picJob)return;var ok=false;
    if(b&&key===spec(st))try{var dt=new DataTransfer();dt.items.add(new File([b],'design-'+ref+'.png',{type:'image/png'}));pic.files=dt.files;ok=pic.files.length===1}catch(e){}
    if(!ok)picKey='';
    setField('design_picture_status',ok?'Attached: design-'+ref+'.png':'Not attached');say.textContent=ok?'This picture is sent with your enquiry.':'We could not attach the picture on this device. You can still send: your full design and its reference go with the enquiry.';
    if(ok){if(im.src)URL.revokeObjectURL(im.src);im.src=URL.createObjectURL(b);im.hidden=false}holdSend(false)},s);
}
/* last check before site.js sends the form: nothing goes while the picture is being made, or for a design that has changed */
if(form)form.addEventListener('submit',function(e){
  if(picBusy){e.preventDefault();e.stopImmediatePropagation();return}
  if(form.design_reference.value!==refCode()){e.preventDefault();e.stopImmediatePropagation();fillForm();return}
  sentKey=spec(st);
},true);

function sync(){
  var wv=$('.in-w'),hv=$('.in-h'),ac=document.activeElement,mark=null;if(ac!==wv)wv.value=st.w;if(ac!==hv)hv.value=st.h;
  if(root.contains(ac))['act','num','id'].forEach(function(k){if(ac.dataset&&ac.dataset[k]&&!mark)mark={p:ac.closest('.wz-pane'),s:'[data-'+k+'="'+ac.dataset[k]+'"]'}});
  var sug=ac&&ac.closest&&ac.closest('.sug')?$$('.sug').indexOf(ac.closest('.sug')):-1;
  paint();renderProducts();renderSugs();
  var f=firstHtml();$('.q-first').innerHTML=f;$('.q-light').innerHTML=lightHtml();$('.q-lay').innerHTML=layHtml();$('.q-grid').innerHTML=gridHtml();
  setPressed();renderSpec();if(st.step===8)fillForm();
  var nb=mark&&mark.p?$(mark.s,mark.p):sug>=0?$$('.sug')[sug]:null;if(nb&&!nb.disabled)nb.focus({preventScroll:true});
  save();
}

/* ---------- keep the design if the page is refreshed ---------- */
var KEY='sdg-design-3';
function save(){if(!started)return;try{localStorage.setItem(KEY,JSON.stringify({t:Date.now(),s:st}))}catch(e){}$('.again').hidden=false}
function restore(){
  try{
    localStorage.removeItem('sdg-design');localStorage.removeItem('sdg-design-2');
    var o=JSON.parse(localStorage.getItem(KEY)||'null'),d=o&&o.s;if(!d||Date.now()-o.t>14*864e5)return false;
    var one=function(v,a){return a.indexOf(v)>=0},bool=function(a){return Array.isArray(a)&&a.every(function(v){return v===true||v===false||v==='top'})},P=PRODUCTS.filter(function(p){return p.product===d.product&&(p.product!=='windows'||p.style===d.style)})[0];
    if(!P||!COLOURS[d.out]||!COLOURS[d['in']]||!HANDLES[d.handle]||!one(d.glass,['Clear','Stippolyte','Satin'])||(d.glaze&&!one(d.glaze,['Double','Triple']))||!one(d.material,['uPVC','Aluminium'])||!one(d.dir,['Outward','Inward'])||!one(d.main,['Left','Right'])||!one(d.mode,['all','master','split'])||!one(d.sides,['None','Left','Right','Both'])||!one(d.light,['None','Fixed'])||!one(d.lightN,[1,2])||!one(d.bars,['No','Yes','Top'])||!/^(Auto|\d+x\d+)$/.test(d.grid)||!bool(d.open)||!bool(d.lightOpen)||(d.fan&&!bool(d.fan))||!one(d.light1,[true,false])||!one(d.bayA,[30,45,60])||!(d.sashR>=SASH[0]-.01&&d.sashR<=SASH[1]+.01)||
      ![d.w,d.h,d.fanH,d.sideL,d.sideR,d.bayW].every(function(v){return typeof v==='number'&&isFinite(v)})||!Array.isArray(d.hinge)||(d.wd&&!(Array.isArray(d.wd)&&d.wd.every(function(v){return v>0}))))return false;
    var L=limits(d);if(!(d.w>=L.w0&&d.w<=L.w1&&d.h>=L.h0&&d.h<=L.h1))return false;
    var t=copy(FRESH);Object.keys(t).forEach(function(k){if(k in d)t[k]=d[k]});st=t;fit();var step=Math.max(1,Math.min(7,+d.step||1));st.step=1;return step;
  }catch(e){st=copy(FRESH);return false}
}

/* ---------- picture: real 3D, or the drawing where 3D is not available ---------- */
var T3=null,t3state='',flat=false,saver=!!(navigator.connection&&navigator.connection.saveData);
function can3d(){if(can3d.v===undefined){can3d.v=false;try{var c=document.createElement('canvas');can3d.v=!!(window.WebGL2RenderingContext&&c.getContext('webgl2',{failIfMajorPerformanceCaveat:!/[?&]gl=1/.test(location.search)}))}catch(e){}}return can3d.v}
function is3d(){return !!T3&&!flat}
var ready3=false;function wake3(){if(!ready3){ready3=true;paint()}}
function paint(){
  view.innerHTML=draw(st,{plain:st.step<=3});
  if(ready3&&!flat&&!T3&&t3state!=='bad'&&!saver&&can3d())load3d();
  var on=is3d(),no=ready3&&!T3&&(t3state==='bad'||saver||!can3d());
  root.classList.toggle('is3d',on);$$('.only3d').forEach(function(e){e.hidden=!on});$('.turnhint').textContent=on?'Drag to turn · tap a window or door to open it':'Drag to turn the drawing';
  var m=$('.no3d'),b=$('.try3');m.hidden=!no;b.hidden=!(saver&&t3state!=='bad'&&can3d());
  if(no)$('.no3d-t').textContent=!b.hidden?'Your phone is saving data, so this is a drawing. ':'3D is not available on this device, so this is a drawing. You cannot open it on screen, but you can still design it and get your quote.';
  var f=$('.flat3');f.hidden=!T3;f.textContent=flat?'3D':'Drawing';
  if(on){T3.update(view3());labels3()}else if(T3)T3.stop();
}
/* everything the 3D view needs, worked out by the same rules as the drawing and the summary */
function view3(s){
  s=s||st;var p=s.product,w=widths(s),W=s.w,lt=hasLight(s),lh=lt?lightH(s):0,f=p==='french'?frWidths(s):null,bay=isBay(s),sash=isSash(s),fan=hasFan(s)?s.fan:null,
    v={product:p,style:p==='windows'?s.style:'',material:s.material,w:W,h:s.h,panels:w.length,pw:w.map(function(x){return x/W}),open:s.open,hinge:s.open.map(function(o,k){return hingeOf(s,k)}),fan:fan,fanH:fan?topH(s):0,
    main:s.main,dir:p==='sliding'||bay||sash?'Outward':s.dir,out:s.out,inn:s['in'],glass:s.glass,triple:s.glaze==='Triple',handleName:s.handle,view:s.view,label:(p==='bifold'||p==='french')&&(s.step===2||s.step===5)};
  if(p==='french'){v.doors={l:f.l/W,door:f.door/W,r:f.r/W};v.light=lt?{h:lh,n:s.lightN,open:lightOpens(s)}:null;v.grids={door:grid(s,f.door/2,s.h-lh,'main'),l:grid(s,f.l,s.h-lh,'main'),r:grid(s,f.r,s.h-lh,'main'),light:lt?grid(s,W/s.lightN,lh,'top'):null}}
  else if(p==='sliding')v.geo=slideGeo(s);
  else if(p==='bifold'){v.stacks=stacks(s);v.traffic=hasTraffic(s)}
  else if(bay){v.bay={side:baySide(s),angle:bayRad(s)};v.grids={bay:frames(s).map(function(x){return grid(s,x,s.h-(fan?topH(s):0),'main')}),top:frames(s).map(function(x){return fan?grid(s,x,topH(s),'top'):null})}}
  else if(sash){v.sash=sashTop(s)/s.h;v.grids={up:grid(s,W,sashTop(s),'sashTop'),low:grid(s,W,s.h-sashTop(s),'sashLow')}}
  else v.grids={main:w.map(function(x){return grid(s,x,s.h-(fan?topH(s):0),'main')}),top:w.map(function(x){return fan?grid(s,x,topH(s),'top'):null})};
  return v;
}
function labels3(){
  var i=T3.info(),o=$('.open3'),n=$('.one3');o.hidden=!i.can;o.textContent=i.open?'Close':'Open';
  var t={main:['One door','Close one'],tilt:['Tilt','Close tilt'],top:['Open top','Close top'],mid:['Middle '+i.next,'Close middle']}[i.one];
  n.hidden=!t||(i.open&&i.one==='main');if(t)n.textContent=t[i.oneOn?1:0];
  if(!i.can)$('.turnhint').textContent='Drag to turn · this window does not open';
}
function load3d(){
  if(t3state)return;t3state='load';root.classList.add('load3d');
  var sc=document.createElement('script');sc.src=root.dataset.three;sc.async=true;
  var fail=function(){t3state='bad';T3=null;root.classList.remove('load3d');paint()},tm=setTimeout(fail,20000);
  sc.onerror=function(){clearTimeout(tm);fail()};
  sc.onload=function(){clearTimeout(tm);if(t3state==='bad')return;try{T3=window.SamDoors3D($('.wz-3d'),{lost:fail,change:function(){touched();labels3()},
    /* turned round by hand: the Inside and Outside buttons follow the picture */
    side:function(v){if(st.view!==v){st.view=v;view.innerHTML=draw(st,{plain:st.step<=3});sideLabel()}}});
    t3state='on';root.classList.remove('load3d');track('configurator_3d',{product:cur(st).id});paint();T3.hello()}catch(e){fail()}};
  document.head.appendChild(sc);
}
function go(n,quiet){
  if(st.step===4&&n!==4){if(n>4){if(!dims()){var bad=$('.dims [aria-invalid=true]');if(bad)bad.focus();return}}else{$('.in-w').value=st.w;$('.in-h').value=st.h;$('.dim-msg').hidden=true}}
  if(!quiet&&n!==st.step&&st.step!==2)note('');
  var was=st.step;st.step=Math.max(1,Math.min(8,n));
  paint();save();
  panes.forEach(function(p){p.hidden=+p.dataset.step!==st.step});
  if(st.step!==8){picJob++;if(picBusy){picKey='';holdSend(false)}}
  steps.forEach(function(b,i){var li=b.parentNode;li.className=i+1<st.step?'done':i+1===st.step?'cur':'';b.setAttribute('aria-current',i+1===st.step?'step':'false')});
  $('.wz-n').textContent=st.step;$('.pct').textContent=Math.round(st.step/8*100)+'% complete';$('.bar i').style.width=(st.step/8*100)+'%';
  back.style.visibility=st.step===1?'hidden':'visible';next.hidden=st.step===8;
  next.innerHTML=(st.step===7?'Get my free quote':'Next')+' <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>';
  $('.wz-mid').textContent=['','Product','Style & material','Colour','Size','Layout & opening','Glass & handles','Review','Your details'][st.step];
  root.classList.toggle('on-send',st.step===8);root.classList.toggle('on-first',st.step===1);root.classList.toggle('pin',[2,3,5,6].indexOf(st.step)>=0);
  if(st.step===7&&!pcEl.value&&fPc&&fPc.value)setPc(fPc.value);
  if(st.step===8)fillForm();
  if(st.step===7&&was!==7)track('design_review',{product:cur(st).id});
  if(quiet)return;var el=window.innerWidth<=960&&st.step!==8?$('.wz-grid'):root,top=el.getBoundingClientRect().top+window.scrollY-(window.innerWidth<=960?78:90);if(window.scrollY>top||el!==root)window.scrollTo({top:top,behavior:'smooth'});
}
steps.forEach(function(b){b.addEventListener('click',function(){go(+b.dataset.go)})});
back.addEventListener('click',function(){go(st.step-1)});next.addEventListener('click',function(){touched();go(st.step+1)});
root.addEventListener('click',function(e){
  var g=e.target.closest('.edit-design');if(g){go(1);return}
  var a=e.target.closest('[data-act]');if(a){touched();act(a.dataset.act);sync();return}
  var b=e.target.closest('[data-k]');if(b){touched();note('');
    if(b.dataset.k==='style')pickStyle(b.dataset.v);
    else if(b.dataset.k==='bars'){if((st.bars==='No')!==(b.dataset.v==='No')){st.bars=b.dataset.v;st.grid='Auto'}}
    else st[b.dataset.k]=b.dataset.v;sync();return}
  var v=e.target.closest('[data-view]');if(v){st.view=v.dataset.view;paint();sideLabel()}
});
root.addEventListener('change',function(e){var i=e.target;if(i.dataset&&i.dataset.num){touched();setNum(i.dataset.num,parseFloat(i.value))}});
root.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target.dataset&&e.target.dataset.num){e.preventDefault();e.target.dispatchEvent(new Event('change',{bubbles:true}))}});
root.addEventListener('focusin',function(e){root.classList.toggle('typing',e.target.matches('input[type=number]'))});root.addEventListener('focusout',function(){root.classList.remove('typing')});
var wait4=0;
function dims(){
  clearTimeout(wait4);var w=Math.round(parseFloat($('.in-w').value)),h=Math.round(parseFloat($('.in-h').value)),m=$('.dim-msg'),L=limits(st),okW=w>=L.w0&&w<=L.w1,okH=h>=L.h0&&h<=L.h1;
  m.hidden=okW&&okH;$('.in-w').setAttribute('aria-invalid',!okW);$('.in-h').setAttribute('aria-invalid',!okH);
  m.textContent=(okW?'':'Width has to be between '+L.w0+' and '+L.w1+' mm for this product. ')+(okH?'':'Height has to be between '+L.h0+' and '+L.h1+' mm for this product. ')+'Need another size? Send us a WhatsApp message and we will help.';
  if(okW&&okH&&(w!==st.w||h!==st.h)){touched();st.w=w;st.h=h;st.prev=null;note(fit(true));sync()}
  return okW&&okH}
['change','input'].forEach(function(ev){[$('.in-w'),$('.in-h')].forEach(function(i){i.addEventListener(ev,function(){clearTimeout(wait4);wait4=setTimeout(dims,ev==='input'?500:0)})})});

/* turn the drawing: drag + sway */
var stage=$('.stage'),turn=$('.turn'),ry=-14,drag=false,x0=0,r0=0,spin=false,raf=0,t0=0,sb=$('.spin');
function set(v){ry=Math.max(-50,Math.min(50,v));turn.style.transform='rotateY('+ry+'deg) rotateX(3deg)'}set(ry);
stage.addEventListener('pointerdown',function(e){drag=true;x0=e.clientX;r0=ry;stop();try{stage.setPointerCapture(e.pointerId)}catch(_){}});
stage.addEventListener('pointermove',function(e){if(drag)set(r0+(e.clientX-x0)*.35)});
['pointerup','pointercancel'].forEach(function(ev){stage.addEventListener(ev,function(){drag=false})});
function stop(){spin=false;sb.setAttribute('aria-pressed','false');cancelAnimationFrame(raf)}
function loop(t){if(!spin)return;if(!t0)t0=t;set(Math.sin((t-t0)/900)*42);raf=requestAnimationFrame(loop)}
sb.addEventListener('click',function(){if(is3d()){T3.spin();return}if(spin){stop();return}spin=true;t0=0;sb.setAttribute('aria-pressed','true');raf=requestAnimationFrame(loop)});

/* ---------- the design as a picture ----------
   Everything (3D picture, drawing, words and reference) is taken from one frozen copy of the design, at once, before any waiting.
   Always closed and always seen from outside, like the words beside it. The 3D view is first brought to that same design;
   if that is not certain, only the drawing is used. cb gets the PNG, or null if it could not be made in time. */
function makePng(cb,s){
  s=copy(s||st);var ref=refCode(s),rw=rows(s),shot=null,over=false,done=function(b){if(!over){over=true;clearTimeout(tm);cb(b)}},tm=setTimeout(function(){done(null)},8000);
  if(T3)try{shot=T3.snapshot(920,440,view3(s))}catch(e){shot=null}
  var box=document.createElement('div');box.innerHTML=draw(s,{view:'out'});
  var svg=box.querySelector('svg'),vb=svg.getAttribute('viewBox').split(' '),vw=+vb[2],vh=+vb[3],W=1000,H=1400,cv=document.createElement('canvas'),c=cv.getContext('2d'),im=new Image();
  var wrap=function(t,max){var out=[],l='';t.split(' ').forEach(function(w){var n=l?l+' '+w:w;if(l&&c.measureText(n).width>max){out.push(l);l=w}else l=n});out.push(l);return out};
  im.onerror=function(){done(null)};
  im.onload=function(){try{
    c.font='400 26px Poppins, sans-serif';
    var rs=rw.map(function(r){return[wrap(r[0],250),wrap(r[1],W-330-60)]}),n=rs.reduce(function(a,r){return a+Math.max(r[0].length,r[1].length)},0),y0=820,yR=y0+130+n*38+rs.length*4;
    H=Math.max(1400,yR+185);cv.width=W;cv.height=H;
    c.fillStyle='#F4F6F8';c.fillRect(0,0,W,H);
    var bx=shot?{y:500,h:275}:{y:60,h:690};if(shot)c.drawImage(shot,40,30,920,440);
    var sc=Math.min(760/vw,bx.h/vh),dw=vw*sc,dh=vh*sc;c.drawImage(im,(W-dw)/2,bx.y+(bx.h-dh)/2,dw,dh);
    c.fillStyle='#10294B';c.font='600 22px Poppins, sans-serif';c.textAlign='center';c.fillText('Seen from outside',W/2,y0-16);c.textAlign='left';
    c.fillStyle='#10294B';c.fillRect(0,y0,W,H-y0);c.fillStyle='#fff';c.font='700 40px Poppins, sans-serif';c.fillText('Sam Double Glazing Ltd — my design',60,y0+75);
    c.font='400 26px Poppins, sans-serif';var y=y0+130;rs.forEach(function(r){c.fillStyle='#9fb0c4';r[0].forEach(function(l,i){c.fillText(l,60,y+i*38)});c.fillStyle='#fff';r[1].forEach(function(l,i){c.fillText(l,330,y+i*38)});y+=Math.max(r[0].length,r[1].length)*38+4});
    c.fillStyle='#fff';c.font='700 28px Poppins, sans-serif';c.fillText('Reference '+ref,60,y+26);
    c.fillStyle='#9fb0c4';c.font='400 22px Poppins, sans-serif';c.fillText('Left and right are as seen from outside. Sizes and final design are confirmed at your free survey.',60,y+64,W-120);
    c.fillStyle='#ff8a90';c.font='600 28px Poppins, sans-serif';c.fillText('07399 331633  ·  samdoubleglazingltd.co.uk',60,y+110);
    cv.toBlob(done,'image/png')}catch(e){done(null)}};
  im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(new XMLSerializer().serializeToString(svg).replace('<svg ','<svg width="'+vw+'" height="'+vh+'" '));
}
function saveBlob(blob,name){var a=document.createElement('a');a.download=name;a.href=URL.createObjectURL(blob);document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},1000)}
/* one count for each design and action, however often a button is pressed */
var counted={};function once(k,f){if(!counted[k]){counted[k]=1;f()}}
function say(btn,t){var o=btn.parentNode.querySelector('.cfg-upload-msg');if(!t){if(o)o.remove();return}if(!o){o=document.createElement('p');o.setAttribute('role','status');o.className='cfg-upload-msg';btn.parentNode.insertBefore(o,btn.nextSibling)}o.textContent=t}
var dl=$('.go-dl'),dlBusy=false;
dl.addEventListener('click',function(){if(dlBusy)return;dlBusy=true;say(dl,'');var s=copy(st),ref=refCode(s);makePng(function(b){dlBusy=false;if(!b){say(dl,'We could not make the picture on this device. Your design is safe: send it on WhatsApp or with the form.');return}
  saveBlob(b,'my-design-'+ref+'.png');once('dl'+ref,function(){track('design_download',{product:cur(s).id})})},s)});

/* ---------- WhatsApp: opens with the whole design written out; the customer presses send ---------- */
function waText(img,s,pc){s=s||st;return'Hi Sam Double Glazing Ltd, I\'d like a free quote for this design.\nReference: '+refCode(s)+'\n'+rows(s).map(function(r){return'• '+r[0]+': '+r[1]}).join('\n')+'\n('+LR+')\nPostcode: '+(pc||goodPc(pcEl.value))+(img?'\nDesign picture: '+img:'')}
/* upload the design PNG (server stores it in Blob and returns a public URL); null if unavailable */
function uploadDesign(blob){
  var ctl=typeof AbortController!=='undefined'?new AbortController():null,t=setTimeout(function(){if(ctl)ctl.abort()},9000);
  return fetch('/api/design-image',{method:'POST',headers:{'Content-Type':'image/png'},body:blob,signal:ctl?ctl.signal:undefined})
    .then(function(r){return r.ok?r.json():null}).then(function(j){clearTimeout(t);return j&&/^https:\/\//.test(j.url||'')?j.url:null})
    .catch(function(){clearTimeout(t);return null});
}
var sent={},waBusy=false,wa=$('.go-wa'); /* sent: picture links, kept by the full description of the design, not by the short reference */
wa.addEventListener('click',function(e){
  e.preventDefault();if(waBusy)return;if(!goodPc(pcEl.value)){badPc();return}
  var orig=wa.innerHTML,s=copy(st),key=spec(s),ref=refCode(s);waBusy=true;say(wa,'');wa.setAttribute('aria-busy','true');wa.textContent='Preparing your design…';
  var free=function(){waBusy=false;wa.removeAttribute('aria-busy');wa.innerHTML=orig};
  /* Checked again at the last moment. A design changed in the meantime is not sent, and nothing opens or is counted without a valid postcode.
     The page stays open behind WhatsApp, so the button has to work again. */
  var open=function(url){
    if(spec(st)!==key){free();say(wa,'Your design changed while we were preparing it. Press the button again to send the new one.');return}
    var pc=goodPc(pcEl.value);if(!pc){free();say(wa,'');badPc();return}
    once('wa'+key,function(){track('send_design_whatsapp',{location:'configurator',product:cur(s).id});if(window.sdgWaConversion)window.sdgWaConversion()});
    location.href='https://wa.me/'+root.dataset.wa+'?text='+encodeURIComponent(waText(url,s,pc));setTimeout(free,1500)};
  if(sent[key]){open(sent[key]);return}
  makePng(function(b){(b?uploadDesign(b):Promise.resolve(null)).then(function(url){
    if(url){sent[key]=url;open(url);return}
    /* no link available: say so, save the picture so it can be attached by hand, then open WhatsApp with the text */
    if(b)saveBlob(b,'my-design-'+ref+'.png');
    say(wa,'We could not add the picture link just now. Your full design still opens in WhatsApp'+(b?', and the picture has been saved to your device so you can attach it.':'.'));setTimeout(function(){open('')},2500);
  })},s);
});

/* 3D buttons */
$('.open3').addEventListener('click',function(){if(!T3)return;touched();T3.toggle();labels3()});
$('.one3').addEventListener('click',function(){if(!T3)return;touched();T3.toggleOne();labels3()});
$('.flat3').addEventListener('click',function(){flat=!flat;paint()});
$('.try3').addEventListener('click',function(){saver=false;paint()});
$('.again').addEventListener('click',function(){try{localStorage.removeItem(KEY)}catch(e){}started=false;location.href=location.pathname});

/* start: a link such as ?product=bifold wins, then the design from the last visit */
var q=new URLSearchParams(location.search).get('product'),want=PRODUCTS.filter(function(p){return p.id===q||(p.product===q&&q!=='windows')})[0]||(q==='windows'?PRODUCTS[0]:null),back2=1;
var rs=restore();if(want&&(!rs||(q==='windows'?st.product!=='windows':cur(st)!==want)))pick(want);else if(rs){back2=rs;started=true}else pick(PRODUCTS[0]);
track('configurator_visit',{product:cur(st).id});
var stuck=form&&document.querySelector('#wz .fail:not([hidden])');if(stuck)back2=8;
go(back2,true);sync();if(started)$('.again').hidden=false;
/* the 3D part loads after the page itself, or as soon as somebody starts */
if(document.readyState==='complete')setTimeout(wake3,300);else window.addEventListener('load',function(){setTimeout(wake3,500)});
root.addEventListener('pointerdown',wake3,{once:true});
})();
