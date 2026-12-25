/* Sam Double Glazing Ltd — window & door configurator (8 steps) */
(function(){
'use strict';
var root=document.getElementById('wz');if(!root)return;
var $=function(s,c){return (c||root).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||root).querySelectorAll(s))};
var RULES=JSON.parse(root.getAttribute('data-rules')||'{}');
var COLOURS={};$$('.sw[data-k=out]').forEach(function(b){COLOURS[b.dataset.v]=b.title});
var HANDLES={White:'#f2f2f2',Chrome:'#c9ccd1',Black:'#222',Gold:'#c9a24a'};
var PRODUCTS={
  windows:{name:'Window',full:'Casement window',svc:{uPVC:'uPVC Windows',Aluminium:'Aluminium Windows'},w:1200,h:1200,dir:'Outward'},
  french:{name:'French doors',full:'French doors',svc:{uPVC:'French Doors',Aluminium:'French Doors'},w:1500,h:2100,dir:'Outward'},
  bifold:{name:'Bi-fold doors',full:'Bi-fold doors',svc:{uPVC:'Bi-fold Doors',Aluminium:'Bi-fold Doors'},w:2400,h:2100,dir:'Outward',mat:'Aluminium'},
  sliding:{name:'Sliding doors',full:'Sliding patio doors',svc:{uPVC:'Patio Doors',Aluminium:'Aluminium Sliding Doors'},w:2400,h:2100,dir:'Sliding'}
};
var st={toplightLayout:'Full width',frenchToplight:'Fixed',product:'windows',material:'uPVC',style:'Casement',w:1200,h:1200,panels:2,open:[true,false],fan:null,pw:null,out:'#f7f7f5',in:'#f7f7f5',glass:'Clear',bars:'No',handle:'Chrome',dir:'Outward',hand:'Right',bifoldMode:'330',masterSide:'Right',foldSide:'Left',view:'out',step:1};
var started=false;function track(n,p){if(window.sdgTrack)window.sdgTrack(n,p||{})}
function touched(){if(!started){started=true;track('configurator_start',{product:st.product})}}

/* ---------- drawing ---------- */
function shade(hex,f){var n=parseInt(hex.slice(1),16),r=n>>16,g=n>>8&255,b=n&255;var m=function(c){return Math.max(0,Math.min(255,Math.round(f<0?c*(1+f):c+(255-c)*f)))};return 'rgb('+m(r)+','+m(g)+','+m(b)+')'}
function hasFrenchToplight(design){
  return design.product==='french' && design.h>(RULES.french.toplight_from||2200);
}
/* the top window is never a sliver: at least 250 mm, and the doors stay at 2100 mm or less */
function toplightH(h){return Math.max(250,h-2100)}
/* share of the width taken by each fixed panel beside a pair of doors */
function sideShare(W){return Math.max(((RULES.french||{}).side_min||300)/W,Math.min(.3,(W-1300)/2/W))}
/* sizes that can really be made (data/configurator.json) */
function limits(s){
  var r=RULES[s.product]||{},l=s.product==='windows'?(s.style==='Bay Window'?r.bay:s.style==='Sash Window'?r.sash:null)||r.limits:r.limits;
  l=l||{w:[300,8000],h:[300,3000]};return{w0:l.w[0],w1:l.w[1],h0:l.h[0],h1:l.h[1]};
}
function onePanelHand(s){return s.product==='windows'&&s.panels===1&&s.open[0]===true&&(s.style==='Casement'||s.style==='Tilt & Turn')}
var uid=0;
/* the main (everyday) door, seen from outside: always at the end the other panels fold away from */
function mainSide(s){return foldTo(s)==='Left'?'Right':'Left'}
/* side the bi-fold panels stack to, seen from outside */
function foldTo(s){return s.bifoldMode==='321'&&s.panels>2?(s.masterSide==='Right'?'Left':'Right'):s.foldSide}
function draw(s,opt){
  opt=opt||{};var id='w'+(uid++);
  var col=(opt.view||s.view)==='in'?s.in:s.out,wood=col.indexOf('wood:')===0,base=col.replace('wood:',''),edge=shade(base,base==='#f7f7f5'||base==='#efe6cf'?-.25:-.35),hi=shade(base,.15);
  var frame=wood?'url(#wd'+id+')':base,hc=HANDLES[s.handle]||'#c9ccd1';
  var OBS=s.glass==='Stippolyte'||s.glass==='Satin'||s.glass==='Obscure',GF=s.glass==='Satin'?'url(#sa'+id+')':OBS?'url(#sb'+id+')':'url(#gl'+id+')';
  var PLAIN=!!opt.plain&&(s.product==='windows'||s.product==='sliding');
  var MAX=opt.size||340,W=s.w,H=s.h,sc=Math.min(MAX/W,MAX/H),w=W*sc,h=H*sc,P=14,isDoor=s.product!=='windows';
  var F=Math.max(7,Math.min(16,70*sc)),S=Math.max(5,Math.min(12,55*sc));
  var o=[],X=P,Y=P;
  var defs='<defs><linearGradient id="gl'+id+'" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2f1fb"/><stop offset=".55" stop-color="#b9d9ee"/><stop offset="1" stop-color="#8dbcd9"/></linearGradient>'+
   '<linearGradient id="rf'+id+'" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'+
   '<linearGradient id="sa'+id+'" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3f6f8"/><stop offset="1" stop-color="#dde5eb"/></linearGradient>'+
   '<linearGradient id="sb'+id+'" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6edf2"/><stop offset="1" stop-color="#cbd8e1"/></linearGradient>'+
   '<filter id="st'+id+'" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.32" numOctaves="2" seed="4" result="n"/><feDiffuseLighting in="n" surfaceScale="2.6" lighting-color="#ffffff" result="l"><feDistantLight azimuth="225" elevation="48"/></feDiffuseLighting><feComposite in="l" in2="SourceGraphic" operator="in"/></filter>'+
   '<pattern id="fr'+id+'" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#e8eef3"/><circle cx="2" cy="2" r="1.1" fill="#fff"/><circle cx="5" cy="4.5" r=".8" fill="#d0dbe4"/></pattern>'+
   '<pattern id="wd'+id+'" width="44" height="12" patternUnits="userSpaceOnUse"><rect width="44" height="12" fill="'+base+'"/><path d="M0 3Q11 1 22 3T44 3M0 8Q13 10 24 8T44 9" stroke="'+shade(base,-.3)+'" stroke-width="1.1" fill="none" opacity=".55"/></pattern></defs>';
  function R(x,y,ww,hh,f,ex){o.push('<rect x="'+x.toFixed(1)+'" y="'+y.toFixed(1)+'" width="'+Math.max(0,ww).toFixed(1)+'" height="'+Math.max(0,hh).toFixed(1)+'" fill="'+f+'" '+(ex||'')+'/>')}
  function glass(x,y,ww,hh){
    R(x,y,ww,hh,GF,'stroke="'+edge+'" stroke-width="1"');
    if(s.glass==='Satin')R(x,y,ww,hh,'#fff','opacity=".3"');
    if(OBS&&s.glass!=='Satin')R(x,y,ww,hh,'#fff','filter="url(#st'+id+')" style="mix-blend-mode:multiply" opacity=".75"');
    if(!OBS)o.push('<polygon points="'+(x+ww*.12)+','+y+' '+(x+ww*.4)+','+y+' '+(x+ww*.04)+','+(y+hh*.5)+' '+x+','+(y+hh*.36)+'" fill="url(#rf'+id+')" opacity=".85"/>');
    if(s.bars==='Yes'){var b=Math.max(2,S*.35),cols=Math.max(2,Math.round(ww/(hh>ww*1.6?ww/2:70))),rows=Math.max(2,Math.round(hh/(ww/cols)));cols=Math.min(cols,4);rows=Math.min(rows,6);
      for(var i=1;i<cols;i++)R(x+ww*i/cols-b/2,y,b,hh,frame);for(var j=1;j<rows;j++)R(x,y+hh*j/rows-b/2,ww,b,frame)}
  }
  function handle(x,y,vert){var L=Math.max(14,Math.min(30,180*sc));if(vert){R(x-2.5,y-L/2,5,L,hc,'rx="2.5" stroke="rgba(0,0,0,.25)"')}else{o.push('<rect x="'+(x-3)+'" y="'+(y-7)+'" width="6" height="14" rx="3" fill="'+hc+'" stroke="rgba(0,0,0,.25)"/>');o.push('<rect x="'+(x-2)+'" y="'+y+'" width="4" height="'+L*.7+'" rx="2" fill="'+hc+'" stroke="rgba(0,0,0,.25)"/>')}}
  function vmark(x,y,ww,hh,hinge){if(PLAIN)return; /* dashed opening lines point to the hinge side */
    var dash=s.dir==='Inward'?'2 0':'6 5',a=hinge==='left'?x:x+ww,b=hinge==='left'?x+ww:x;
    var tt=s.product==='windows'&&s.style==='Tilt & Turn';
    /* Tilt & Turn: tilt triangle in the top band, turn V on the hinge side in the lower band, so the two marks never cross. */
    if(tt){
      o.push('<path d="M'+x+' '+y+' L'+(x+ww/2)+' '+(y+hh*.42)+' L'+(x+ww)+' '+y+'" stroke="'+(OBS?'#7a8794':'#5b7489')+'" stroke-width="1.2" fill="none" stroke-dasharray="6 5" opacity=".75"/>');
      o.push('<path d="M'+b+' '+(y+hh*.42)+' L'+a+' '+(y+hh*.71)+' L'+b+' '+(y+hh)+'" stroke="'+(OBS?'#7a8794':'#5b7489')+'" stroke-width="1.2" fill="none" stroke-dasharray="6 5" opacity=".75"/>');
    }else if(!(s.product==='windows'&&s.style==='Push Opening'))o.push('<path d="M'+b+' '+y+' L'+a+' '+(y+hh/2)+' L'+b+' '+(y+hh)+'" stroke="'+(OBS?'#7a8794':'#5b7489')+'" stroke-width="1.2" fill="none" stroke-dasharray="'+dash+'" opacity=".75"/>');
    if(s.product==='windows'&&s.style==='Push Opening')o.push('<path d="M'+x+' '+(y+hh)+' L'+(x+ww/2)+' '+y+' L'+(x+ww)+' '+(y+hh)+'" stroke="#5b7489" stroke-width="1.4" fill="none" stroke-dasharray="6 5" opacity=".75"/>');
  }
  function tmark(x,y,ww,hh){if(PLAIN)return;o.push('<path d="M'+x+' '+(y+hh)+' L'+(x+ww/2)+' '+y+' L'+(x+ww)+' '+(y+hh)+'" stroke="#5b7489" stroke-width="1.3" fill="none" stroke-dasharray="'+(s.dir==='Inward'?'2 0':'6 5')+'" opacity=".8"/>')}
  function hbar(x,y){var L=Math.max(12,Math.min(26,150*sc));R(x-L/2,y-2.5,L,5,hc,'rx="2.5" stroke="rgba(0,0,0,.25)"')}
  /* outer frame */
  R(X,Y,w,h,frame,'stroke="'+edge+'" stroke-width="1.5" rx="2"');
  if(isDoor)R(X-3,Y+h-Math.max(4,F*.5),w+6,Math.max(4,F*.5),'#9aa3ad','rx="1"');
  else R(X-6,Y+h-2,w+12,Math.max(6,F*.8),hi,'stroke="'+edge+'" stroke-width="1" rx="2"');
  var n=s.panels,ix=X+F,iy=Y+F,iw=w-2*F,ih=h-2*F-(isDoor?F*.2:0),pw=[],i,tot=0;
  if(hasFrenchToplight(s)){
    var lightHeight=toplightH(H)*sc;
    var lights=s.toplightLayout==='Two equal panels'?2:1;
    var barWidth=lights===2?F:0;
    var paneWidth=(iw-barWidth)/lights;
    for(var pane=0;pane<lights;pane++){
      var paneX=ix+pane*(paneWidth+barWidth);
      glass(paneX,iy,paneWidth,lightHeight);
      if(s.frenchToplight==='Push-opening'){
        tmark(paneX,iy,paneWidth,lightHeight);
        hbar(paneX+paneWidth/2,iy+lightHeight-2);
      }
    }
    var transom=lightHeight+F;
    iy+=transom;
    ih-=transom;
  }
  /* panel widths (French doors: side panels narrower) */
  if(s.product==='french'&&n===4){var side=sideShare(s.w);pw=[side,(1-2*side)/2,(1-2*side)/2,side]}
  else if(s.pw&&s.pw.length===n)pw=s.pw.slice();
  else for(i=0;i<n;i++)pw.push(1/n);
  /* top lights (transom) for casement windows */
  var WR=RULES.windows||{},fan=s.product==='windows'&&s.style==='Casement'&&s.fan&&s.fan.length===n?s.fan:null;
  var fanH=fan?Math.max(ih*.18,Math.min(ih*.4,ih*((WR.fanlight_height||300)/s.h))):0,tb=fan?Math.max(3,S*.65):0;
  var mir=(opt.view||s.view)==='in';
  var order=[];for(i=0;i<n;i++)order.push(mir?n-1-i:i);
  var cx=ix;
  if(s.product==='windows'&&s.style==='Sash Window'){
    /* Vertical sliding sash: the upper sash sits on the outside face, the lower sash inside.
       Each sash has a thick meeting rail; the upper sash has run-through horns; the lower sash has lifts. */
    var outV=(opt.view||s.view)!=='in',mr=Math.max(5,S*1.15),half=(ih+mr*0)/2,sh='rgba(0,0,0,.18)';
    var up={y:iy,h:half+mr*.5},lo={y:iy+half-mr*.5,h:half+mr*.5};
    function sashBox(b,front){
      if(front)R(ix-1,b.y+2,iw+2,b.h,sh,'rx="1"');
      R(ix,b.y,iw,b.h,frame,'stroke="'+edge+'" stroke-width="1.4" rx="1"');
      var top=b===up?S:mr,bot=b===up?mr:S*1.25;
      glass(ix+S,b.y+top,iw-2*S,b.h-top-bot);
    }
    /* the sash nearer the viewer is drawn last */
    if(outV){sashBox(lo,false);sashBox(up,true)}else{sashBox(up,false);sashBox(lo,true)}
    /* horns on the upper sash stiles, just below its meeting rail */
    var hy=up.y+up.h,hl=Math.max(6,mr*1.3),hw=Math.max(4,S*.75);
    [ix,ix+iw-hw].forEach(function(x){o.push('<path d="M'+x+' '+hy+' h'+hw+' v'+(hl*.55)+' q0 '+(hl*.45)+' -'+(hw/2)+' '+(hl*.45)+' q-'+(hw/2)+' 0 -'+(hw/2)+' -'+(hl*.45)+'z" fill="'+frame+'" stroke="'+edge+'" stroke-width=".9"/>')});
    /* fitch catch on the meeting rail (both views); two lifts on the lower sash bottom rail (inside only) */
    handle(ix+iw*.5,lo.y+mr*.15,false);
    if(!outV){[ix+iw*.25,ix+iw*.75].forEach(function(x){R(x-6,lo.y+lo.h-S*1.05,12,4,hc,'rx="2" stroke="rgba(0,0,0,.25)"')})}
    var ax=ix+iw+F*.5,ay=iy+ih*.5;
    if(!PLAIN)o.push('<path d="M'+ax+' '+(ay-16)+' l-4 6 m4 -6 l4 6 M'+ax+' '+(ay-16)+' V'+(ay+16)+' l-4 -6 m4 6 l4 -6" stroke="#5b7489" stroke-width="1.4" fill="none" stroke-linecap="round" opacity=".8"/>');
  }else if(s.product==='windows'&&s.style==='Bay Window'){
    /* Three-part bay: fixed centre, two opening sides that lean away from you outside and towards you inside. */
    var side=iw*.22,mid=iw-side*2,depth=Math.min(ih*.12,iw*.055),inn=(opt.view||s.view)==='in',top=iy,bottom=iy+ih,midX=ix+side,rightX=midX+mid;
    var dO=inn?0:depth,dC=inn?depth:0; /* drop at the outer edges / at the centre part */
    function part(x0,d0,x1,d1){
      var e=S/(x1-x0),lerp=function(k){return d0+(d1-d0)*k},pts=function(a,b,i){return a.toFixed(1)+','+(top+lerp(i?e:0)+b).toFixed(1)+' '+(x1-(a-x0)).toFixed(1)+','+(top+lerp(i?1-e:1)+b).toFixed(1)+' '+(x1-(a-x0)).toFixed(1)+','+(bottom-lerp(i?1-e:1)-b).toFixed(1)+' '+a.toFixed(1)+','+(bottom-lerp(i?e:0)-b).toFixed(1)};
      o.push('<polygon points="'+pts(x0,0)+'" fill="'+frame+'" stroke="'+edge+'" stroke-width="1.4"/>');
      var g=pts(x0+S,S,1);o.push('<polygon points="'+g+'" fill="'+GF+'" stroke="'+edge+'"/>');
      if(OBS&&s.glass!=='Satin')o.push('<polygon points="'+g+'" fill="#fff" filter="url(#st'+id+')" style="mix-blend-mode:multiply" opacity=".75"/>');
      if(s.bars==='Yes'){var bw=Math.max(2,S*.35),gw=x1-x0-2*S,gh=ih-2*Math.max(d0,d1)-2*S,cols=Math.max(1,Math.min(3,Math.round(gw/60))),rows=Math.max(2,Math.min(5,Math.round(gh/Math.max(30,gw/cols)))),at=function(k,f){var d=lerp(k),t=top+d+S,b=bottom-d-S;return t+(b-t)*f};
        for(var i=1;i<cols;i++){var k=e+(1-2*e)*i/cols,x=x0+(x1-x0)*k;R(x-bw/2,at(k,0),bw,at(k,1)-at(k,0),frame)}
        for(var j=1;j<rows;j++)o.push('<path d="M'+(x0+S)+' '+at(e,j/rows).toFixed(1)+' L'+(x1-S)+' '+at(1-e,j/rows).toFixed(1)+'" stroke="'+frame+'" stroke-width="'+bw+'" fill="none"/>')}
      return{y:function(k,f){var d=lerp(k),t=top+d+S,b=bottom-d-S;return t+(b-t)*f},e:e};
    }
    var L=part(ix,dO,midX,dC);part(midX,dC,rightX,dC);var Rr=part(rightX,dC,rightX+side,dO);
    /* side casements hinge on the outer edge, handle on the edge next to the centre */
    if(!PLAIN){
      o.push('<path d="M'+(midX-S)+' '+L.y(1-L.e,0)+' L'+(ix+S)+' '+L.y(L.e,.5)+' L'+(midX-S)+' '+L.y(1-L.e,1)+'" stroke="'+(OBS?'#7a8794':'#5b7489')+'" stroke-width="1.2" fill="none" stroke-dasharray="6 5" opacity=".8"/>');
      o.push('<path d="M'+(rightX+S)+' '+Rr.y(Rr.e,0)+' L'+(rightX+side-S)+' '+Rr.y(1-Rr.e,.5)+' L'+(rightX+S)+' '+Rr.y(Rr.e,1)+'" stroke="'+(OBS?'#7a8794':'#5b7489')+'" stroke-width="1.2" fill="none" stroke-dasharray="6 5" opacity=".8"/>');
    }
    handle(midX-S*.55,top+ih*.5,true);handle(rightX+S*.55,top+ih*.5,true);
  }else order.forEach(function(k,pos){
    var wd=iw*pw[k],x=cx,isOpen=s.open[k],last=pos===n-1;cx+=wd;
    var gap=pos<n-1?Math.max(2,F*.35):0;
    if(pos<n-1)R(x+wd-gap/2,iy,gap,ih,frame,'stroke="'+edge+'" stroke-width=".6"');
    var px=x+(pos?gap/2:0),pww=wd-(pos?gap/2:0)-(pos<n-1?gap/2:0);
    if(s.product==='sliding'){
      var ov=isOpen?2:0;R(px-ov,iy,pww+ov*2,ih,frame,'stroke="'+edge+'" stroke-width="1.2" rx="1"');glass(px-ov+S,iy+S,pww+ov*2-2*S,ih-2*S);
      if(isOpen){
        /* a moving panel runs over the fixed panel next to it; its handle is on the edge that closes last */
        var opn=order.map(function(q){return s.open[q]}),left=pos<n/2,inner=opn[left?pos+1:pos-1],outer=opn[left?pos-1:pos+1];
        var ad=left?1:-1;if(inner&&outer===false)ad=-ad;
        var sideX=ad>0?px+S*.72:px+pww-S*.72;
        R(sideX-2.5,iy+ih*.42,5,Math.max(24,ih*.16),hc,'rx="2.5" stroke="rgba(0,0,0,.25)"');
        /* Sliding movement: horizontal shaft with arrowhead, only on moving panels. */
        var acx=px+pww/2;
        var half=Math.max(0,Math.min(pww*.28,(pww-2*S)*.4)),head=Math.min(half*.6,ih*.055);
        var ax=acx+ad*half,ay=iy+ih*.5;
        if(half>0&&!PLAIN)o.push('<path d="M'+(acx-ad*half)+' '+ay+' L'+ax+' '+ay+' M'+(ax-ad*head)+' '+(ay-head*.65)+' L'+ax+' '+ay+' L'+(ax-ad*head)+' '+(ay+head*.65)+'" stroke="'+(OBS?'#7a8794':'#5b7489')+'" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>');
      }
      return;
    }
    var by=iy,bh=ih;
    if(fan){
      if(fan[k]){R(px,iy,pww,fanH,frame,'stroke="'+edge+'" stroke-width="1.2" rx="1"');glass(px+S,iy+S,pww-2*S,fanH-2*S);tmark(px+S,iy+S,pww-2*S,fanH-2*S);hbar(px+pww/2,iy+fanH-S*.55)}
      else glass(px,iy,pww,fanH);
      by=iy+fanH+tb;bh=ih-fanH-tb;
    }
    if(isOpen||s.product==='bifold'||(s.product==='french'&&(n===2||(k===1||k===2)))){
      R(px,by,pww,bh,frame,'stroke="'+edge+'" stroke-width="1.2" rx="1"');
      glass(px+S,by+S,pww-2*S,bh-2*S);
      if(s.product==='bifold'){
        var masterIndex=s.masterSide==='Left'?0:n-1;
        var isMaster=s.bifoldMode==='321'&&n>2&&k===masterIndex;
        if(isMaster){
          var masterHinge=s.masterSide==='Left'?'left':'right';
          if(mir)masterHinge=masterHinge==='left'?'right':'left';
          vmark(px+S,by+S,pww-2*S,bh-2*S,masterHinge);
          var mhx=masterHinge==='left'?px+pww-S*.55:px+S*.55;
          handle(mhx,by+bh*.52,true);
        }else{
          var side=foldTo(s);var lead=side==='Left'?(s.bifoldMode==='321'&&n>2?n-2:n-1):(s.bifoldMode==='321'&&n>2?1:0);
          if(mir)side=side==='Left'?'Right':'Left';
          var hingeX=side==='Left'?px+S:px+pww-S;
          o.push('<path d="M'+(side==='Left'?px+pww-S:px+S)+' '+(by+S)+' L'+hingeX+' '+(by+bh*.5)+' L'+(side==='Left'?px+pww-S:px+S)+' '+(by+bh-S)+'" stroke="#5b7489" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/>');
          var midX=px+pww*.5,arrowEnd=side==='Left'?px+S*2:px+pww-S*2,arrowY=by+bh*.5;
          o.push('<path d="M'+midX+' '+arrowY+' L'+arrowEnd+' '+arrowY+' m'+(side==='Left'?7:-7)+' -5 l'+(side==='Left'?-7:7)+' 5 l'+(side==='Left'?7: -7)+' 5" stroke="#5b7489" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>');
          /* the panel that closes last: pull handle next to the everyday door, or the main handle when every panel folds */
          if(k===lead){var free=side==='Left'?px+pww-S*.55:px+S*.55;handle(free,by+bh*(s.bifoldMode==='321'&&n>2?.5:.52),true);if(!(s.bifoldMode==='321'&&n>2))handle(side==='Left'?px+S*.55:px+pww-S*.55,by+bh*.5,true)}
        }
        if(!opt.size&&!opt.plain&&k===(mainSide(s)==='Left'?0:n-1)){var fz=Math.max(8,Math.min(13,pww*.15));o.push('<text x="'+(px+pww/2).toFixed(1)+'" y="'+(by+bh*.2).toFixed(1)+'" font-family="Poppins, Arial, sans-serif" font-size="'+fz.toFixed(1)+'" font-weight="700" fill="#10294B" text-anchor="middle"><tspan x="'+(px+pww/2).toFixed(1)+'">MAIN</tspan><tspan x="'+(px+pww/2).toFixed(1)+'" dy="'+(fz*1.1).toFixed(1)+'">DOOR</tspan></text>')}
        return;
      }
      /* hinge side */
      var hinge;
      if(s.product==='french'){hinge=(k===0||(n===4&&k===1))?'left':'right'}
      else if(n===1){hinge=s.hand==='Left'?'right':'left'}
      else hinge=(s.product==='windows')?(k<n/2?'left':'right'):(k<n/2?'right':'left');
      if(mir)hinge=hinge==='left'?'right':'left';
      var showH=true;
      if(isOpen==='top'){tmark(px+S,by+S,pww-2*S,bh-2*S);hbar(px+pww/2,by+bh-S*.55);return}
      vmark(px+S,by+S,pww-2*S,bh-2*S,hinge);
      if(showH){var hx2=hinge==='left'?px+pww-S*.55:px+S*.55;handle(hx2,by+(isDoor?bh*.52:bh*.5),isDoor&&s.product!=='french')}
      if(s.product==='french'&&!opt.size&&!opt.plain&&k===(n===4?1:0)+(s.masterSide==='Right'?1:0)){var fq=Math.max(8,Math.min(13,pww*.15)),tx=(px+pww/2).toFixed(1);o.push('<text x="'+tx+'" y="'+(by+bh*.2).toFixed(1)+'" font-family="Poppins, Arial, sans-serif" font-size="'+fq.toFixed(1)+'" font-weight="700" fill="#10294B" text-anchor="middle"><tspan x="'+tx+'">MAIN</tspan><tspan x="'+tx+'" dy="'+(fq*1.1).toFixed(1)+'">DOOR</tspan></text>')}
    }else glass(px,by,pww,bh);
  });
  if(fan&&!(s.style==='Sash Window'||s.style==='Bay Window'))R(ix,iy+fanH,iw,tb,frame,'stroke="'+edge+'" stroke-width=".8"');
  if(s.product==='bifold'){var zy=Y+h+Math.max(10,F)+4,seg=w/n;var zz='M'+X+' '+(zy+(foldTo(s)===(mir?'Left':'Right')&&!(s.bifoldMode==='321'&&n>2)&&n%2?7:0));/* plan line: folding panels zigzag, the everyday door stays straight */
    var ms=s.bifoldMode==='321'&&n>2?(s.masterSide==='Left'?0:n-1):-1,first=foldTo(s)==='Left';if(mir){if(ms>=0)ms=n-1-ms;first=!first}
    var nf=ms>=0?n-1:n,st0=ms===0?1:0;for(i=0;i<n;i++){var fi=first?i-st0:st0+nf-1-i,dn=function(q){return zy+(q%2?7:0)};zz+=i===ms?' L'+(X+seg*i)+' '+zy+' L'+(X+seg*(i+1))+' '+zy:' L'+(X+seg*(i+1))+' '+(first?dn(fi+1):dn(fi))}o.push('<path d="'+zz+'" stroke="#10294B" stroke-width="1.6" fill="none" opacity=".5"/>')}
  var VW=w+P*2,VH=h+P*2+(s.product==='bifold'?26:10);
  return '<svg viewBox="0 0 '+VW.toFixed(0)+' '+VH.toFixed(0)+'" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'+summaryText().replace(/"/g,'')+'">'+defs+o.join('')+'</svg>';
}

/* ---------- layout suggestions from size rules ---------- */
function openPattern(p,n){
  if(p==='bifold')return Array(n).fill(true);
  if(p==='french')return n===2?[true,true]:[false,true,true,false];
  if(p==='sliding')return n===2?[true,false]:n===3?[true,false,true]:[false,true,true,false];
  if(n===1)return[true];if(n===2)return[true,false];if(n===3)return[true,false,true];if(n===4)return[true,false,false,true];
  var a=Array(n).fill(false);a[0]=a[n-1]=true;return a;
}
/* Windows: ready-made UK casement styles from width/height rules (data/configurator.json). */
function winRules(){var r=RULES.windows||{};return{min:r.min_panel||450,max:r.max_panel||800,two:r.two_panel_max||1300,three:r.three_panel_max||2000,fanFrom:r.fanlight_from||1000,fanH:r.fanlight_height||300,sideMinH:r.side_hung_min_height||700,lim:r.max_panels||6}}
function winCount(W){var R=winRules();if(W<=R.max)return 1;if(W<=R.two)return 2;if(W<=R.three)return 3;return Math.min(R.lim,Math.max(4,Math.ceil(W/R.max)))}
function winWidths(W,n,ends){ /* equal panels; if too narrow, keep end openers at the minimum and give the rest to the fixed centre */
  var R=winRules(),e=W/n;if(!ends||n<3||e>=R.min)return null;var o=R.min/W,m=(1-2*o)/(n-2),a=[o];for(var i=1;i<n-1;i++)a.push(m);a.push(o);return a}
function winLayouts(){
  var R=winRules(),W=st.w,H=st.h,n=winCount(W),tt=st.style==='Tilt & Turn',fanOK=!tt&&H>=R.fanFrom,side=H>=R.sideMinH,S=true,T='top',F=false,L=[];
  function add(open,fan,label){if(!side)open=open.map(function(v){return v===true?(tt?true:T):v});if(tt)open=open.map(function(v){return v===T?true:v});L.push({n:open.length,open:open,fan:fan||null,label:label})}
  function fill(v){return Array(n).fill(v)}
  function ends(){var a=fill(F);a[0]=a[n-1]=S;return a}
  if(n===1){
    add([S],null,side?'Side-hung':'Top-hung');
    if(!tt)add([T],null,'Top-hung');
    if(fanOK){add([S],[T],'Side-hung with top opener');add([F],[T],'Top opener over fixed light')}
    else add([F],null,'Fixed light');
  }else if(n===2){
    add([S,F],null,'Side-hung + fixed light');
    add([S,S],null,'Two side-hung');
    if(fanOK){add([S,F],[F,T],'Side-hung + top opener over fixed light');add([S,S],[T,T],'Two side-hung with top openers')}
    else if(!tt){add([T,F],null,'Top-hung + fixed light');add([T,T],null,'Two top-hung')}
  }else{
    var mid=fill(F);mid[0]=mid[n-1]=F;
    add(ends(),null,'Side-hung each end, fixed centre');
    if(fanOK){
      var tc=fill(F);for(var i=1;i<n-1;i++)tc[i]=T;
      add(ends(),tc,'Side-hung each end, top opener over centre');
      add(ends(),fill(T),'Side-hung each end, top openers over all');
      add(fill(F),fill(T),'Top openers over fixed lights');
    }else{
      add(fill(S),null,n+' side-hung');
      if(!tt){var te=fill(F);te[0]=te[n-1]=T;add(te,null,'Top-hung each end, fixed centre')}
      var cs=fill(F);for(var j=1;j<n-1;j++)cs[j]=S;add(cs,null,'Side-hung centre, fixed ends');
    }
  }
  var seen={};return L.filter(function(x){var k=x.open.join()+'|'+(x.fan||'').toString();if(seen[k])return false;seen[k]=1;return true}).slice(0,4).map(function(x){
    var pw=winWidths(W,x.n,x.open[0]&&x.open[x.n-1]&&!x.open[1]),each=pw?Math.round(W*pw[0]/10)*10:Math.round(W/x.n/10)*10;
    x.pw=pw;x.sub=(x.n===1?'Width '+W+' mm':(pw?'Openers about ':'Each panel about ')+each+' mm')+(x.fan?' · top lights about '+R.fanH+' mm':'');return x});
}
/* which panel counts can be made at this width */
function countOK(n){
  var p=st.product,W=st.w,r=RULES[p]||{};
  if(p==='windows'){if(st.style==='Bay Window')return n===3;if(st.style==='Sash Window')return n===2;var R=winRules();return n===winCount(W)||(n<=R.lim&&W/n>=R.min&&W/n<=(r.max_fixed||1200))}
  if(p==='french')return n===2?W<=(r.door_max||1600):n===4&&W>=(r.door_min||1000)+2*(r.side_min||300);
  return n>=2&&n<=(r.max_panels||4)&&W/n>=(r.min_panel||600)&&W/n<=(r.max_panel||1000);
}
function panelW(k){return st.w*(st.pw&&st.pw.length===st.panels?st.pw[k]:1/st.panels)}
/* what one casement panel may do at its size */
function kinds(k){var R=winRules(),w=panelW(k),a=[];if(w<=R.max+.5&&st.h>=R.sideMinH)a.push(true);if(w<=((RULES.windows||{}).max_fixed||1200)+.5)a.push('top');a.push(false);return a}
/* keep the customer's layout when the size changes; only change what no longer fits. Returns a message when something had to change. */
function refit(){
  if(!countOK(st.panels)||st.open.length!==st.panels){var was=st.panels;applySug(suggestions()[0]);return was!==st.panels?'Your layout now has '+st.panels+(st.panels===1?' panel':' panels')+' to suit the new size.':''}
  if(st.product==='windows'&&st.style==='Casement'){
    var msg='';st.pw=winWidths(st.w,st.panels,st.open[0]&&st.open[st.panels-1]&&!st.open[1]);
    st.open=st.open.map(function(v,k){var a=kinds(k);if(a.indexOf(v)>=0)return v;msg='One or more openings changed to suit the new size.';return a[0]});
    if(st.fan&&st.h<winRules().fanFrom){st.fan=null;msg='The top lights were removed: the window is not tall enough for them.'}
    return msg}
  return'';
}
function note(t){$$('.wz-note').forEach(function(e){e.textContent=t||'';e.hidden=!t})}
function suggestions(){
  var p=st.product,W=st.w,r=RULES[p]||{},out=[];
  if(p==='windows'){
    if(st.style==='Sash Window')return[{n:2,open:[true,true],fan:null,pw:null,label:'Vertical sliding sash',sub:'Upper and lower sash with a central meeting rail'}];
    if(st.style==='Bay Window')return[{n:3,open:[true,false,true],fan:null,pw:null,label:'Three-part bay',sub:'Opening side casements, fixed centre'}];
    return winLayouts();
  }
  if(p==='french'){
    if(W<=(r.door_max||1600))out.push(2);
    if(W>=(r.door_min||1000)+2*(r.side_min||300))out.push(4);
    if(!out.length)out.push(W<(r.door_min||1000)?2:4);
  }else{
    var mn=r.min_panel||500,mx=r.max_panel||1000,lim=r.max_panels||(p==='sliding'?4:6),lo=Math.max(2,Math.ceil(W/mx)),hi=Math.min(lim,Math.floor(W/mn));
    if(hi<lo)hi=lo;for(var n=lo;n<=hi&&out.length<3;n++)out.push(Math.min(n,lim));
  }
  if(p==='sliding'){ /* each panel count two ways: the usual one, and every panel sliding */
    var L=[];out.forEach(function(n){var each='Each panel about '+Math.round(W/n/10)*10+' mm',op=openPattern(p,n),no=op.filter(Boolean).length;
      L.push({n:n,open:op,fan:null,pw:null,label:n+' panels – '+no+' opening, '+(n-no)+' fixed',sub:each});
      L.push({n:n,open:Array(n).fill(true),fan:null,pw:null,label:n===2?'2 panels – both opening':n+' panels – all opening',sub:(n===2?'Left slides right, right slides left':'Every panel slides')+' · '+each})});
    return L;
  }
  return out.filter(function(v,i,a){return a.indexOf(v)===i}).map(function(n){
    var op=openPattern(p,n),no=op.filter(Boolean).length,each=Math.round(W/n/10)*10;
    var label=p==='bifold'?n+' folding panels':p==='french'?(n===2?'Pair of doors':'Pair of doors + 2 side panels'):n+(n===1?' panel – opening':' panels – '+no+' opening, '+(n-no)+' fixed');
    return{n:n,open:op,fan:null,pw:null,label:label,sub:p==='french'&&n===4?'Doors '+Math.round((W*(1-2*sideShare(W)))/10)*10+' mm':'Each panel about '+each+' mm'};
  });
}
function applyLayout(n,op,fan,pw){st.panels=n;st.open=op.slice();st.fan=fan?fan.slice():null;st.pw=pw?pw.slice():null}
function applySug(sg){
  if(!sg)return;
  applyLayout(sg.n,sg.open,sg.fan,sg.pw);
  if(sg.frenchToplight){st.frenchToplight=sg.frenchToplight;st.toplightLayout=sg.toplightLayout}
}

/* ---------- summary ---------- */
function openText(){
  if(st.product==='sliding')return'Sliding';
  if(st.product==='windows'){
    if(st.style==='Sash Window')return'Slides up and down';
    if(st.style==='Tilt & Turn')return'Inward (tilts at the top, turns like a door)'+(onePanelHand(st)?', handle '+st.hand.toLowerCase():'');
    if(!st.open.some(Boolean)&&!(st.fan&&st.fan.some(Boolean)))return'Fixed, does not open';
  }
  return st.dir+(onePanelHand(st)?', handle '+st.hand.toLowerCase()+' (seen from outside)':'');
}
function rows(){
  var P=PRODUCTS[st.product],no=st.open.filter(Boolean).length;
  var KIND=function(v){return v==='top'?'top-hung':v?'side-hung':'fixed'};
  var winLayout=st.panels+(st.panels===1?' panel: ':' panels: ')+st.open.map(KIND).join(', ')+(st.fan?'; top lights: '+st.fan.map(function(v){return v?'top opener':'fixed'}).join(', '):'');
  var layout=st.product==='windows'&&st.style==='Sash Window'?'Two vertically sliding sashes':st.product==='windows'&&st.style==='Bay Window'?'Three-part bay (opening sides, fixed centre)':st.product==='windows'&&st.style==='Casement'?winLayout:st.product==='bifold'?(st.panels+' panels, main door on the '+mainSide(st).toLowerCase()+'; '+(st.bifoldMode==='321'&&st.panels>2?'main door opens to the '+mainSide(st).toLowerCase()+', other '+(st.panels-1)+' fold to the '+foldTo(st).toLowerCase():'all '+st.panels+' fold to the '+foldTo(st).toLowerCase()))+' (seen from outside)':st.product==='french'?(st.panels===2?'Pair of doors':'Pair of doors + 2 side panels')+', main door on the '+st.masterSide.toLowerCase()+' (seen from outside)':st.product==='sliding'&&no===st.panels?st.panels+' panels, '+(no===2?'both slide':'all slide'):st.product==='sliding'&&st.panels===2?'2 panels, '+(st.open[0]?'left':'right')+' one slides, the other is fixed (seen from outside)':st.panels+(st.panels===1?' panel (':' panels (')+no+' '+(st.product==='sliding'?'sliding':'opening')+', '+(st.panels-no)+' fixed)';
  if(hasFrenchToplight(st))layout+='; '+st.frenchToplight+' toplight ('+st.toplightLayout+')';
  return[['Product',st.product==='windows'?(/window$/i.test(st.style)?st.style:st.style+' window'):P.full],['Material',st.material],['Size',st.w+' mm (W) × '+st.h+' mm (H)'],['Layout',layout],
    ['Opening',openText()],['Colour (outside)',COLOURS[st.out]],['Colour (inside)',COLOURS[st.in]],
    ['Glass',(st.glass==='Clear'?'Clear':'Obscure – '+st.glass)+(st.bars==='Yes'?', Georgian bars':'')],['Handles',st.handle]];
}
function summaryText(){return rows().map(function(r){return r[0]+': '+r[1]}).join('; ')}

/* ---------- UI ---------- */
var view=$('.wz-svg'),steps=$$('.wz-steps button'),panes=$$('.wz-pane'),back=$('.btn-back'),next=$('.btn-next');
function pickProduct(k){
  var P=PRODUCTS[k];st.product=k;st.material=P.mat||'uPVC';st.style='Casement';st.w=P.w;st.h=P.h;st.dir=P.dir;st.bars='No';st.hand='Right';st.bifoldMode='330';st.masterSide='Right';st.foldSide='Left';st.prev=null;
  applySug(suggestions()[0]);
}
function pickStyle(v){
  if(st.style===v)return;
  /* bay and sash windows start from their own size; the earlier size comes back afterwards unless it was changed */
  var p=st.prev;if(p&&st.w===p.aw&&st.h===p.ah){st.w=p.w;st.h=p.h}st.prev=null;
  st.style=v;st.dir=v==='Tilt & Turn'?'Inward':'Outward';if(v==='Sash Window')st.material='uPVC';
  var L=limits(st),w=v==='Bay Window'?Math.max(st.w,2400):st.w,h=v==='Bay Window'?1500:st.h;
  w=Math.max(L.w0,Math.min(L.w1,w));h=Math.max(L.h0,Math.min(L.h1,h));
  if(w!==st.w||h!==st.h){st.prev={w:st.w,h:st.h,aw:w,ah:h};st.w=w;st.h=h;note('Size set to '+w+' × '+h+' mm to suit this style. You can change it in the Size step.')}
  applySug(suggestions()[0]);
}
function renderProducts(){
  var box=$('.prods');box.innerHTML='';
  Object.keys(PRODUCTS).forEach(function(k){
    var P=PRODUCTS[k],t=JSON.parse(JSON.stringify(st));t.product=k;t.w=P.w;t.h=P.h;var sg;
    var n=k==='windows'?2:k==='french'?2:k==='bifold'?3:2;t.panels=n;t.open=openPattern(k,n);t.fan=null;t.pw=null;t.out='#f7f7f5';t.view='out';t.glass='Clear';t.bars='No';t.style='Casement';
    var b=document.createElement('button');b.type='button';b.className='prod';b.setAttribute('aria-pressed',st.product===k);
    b.innerHTML='<span class="pv">'+draw(t,{size:150,view:'out'})+'</span><b>'+(k==='windows'?'Windows':P.full)+'</b><small>'+({windows:'Casement and tilt & turn',french:'Classic pair of doors',bifold:'Fold the whole wall open',sliding:'Big glass panels that slide'})[k]+'</small>';
    b.addEventListener('click',function(){touched();note('');if(st.product!==k)pickProduct(k);sync()});
    box.appendChild(b);
  });
}
function renderSugs(){
  var box=$('.sugs');box.innerHTML='';
  var cards=suggestions();
  if(hasFrenchToplight(st)){
    cards=cards.flatMap(function(layout){
      return ['Push-opening','Fixed'].flatMap(function(opening){
        return ['Full width','Two equal panels'].map(function(division){
          return Object.assign({},layout,{frenchToplight:opening,toplightLayout:division,
            label:opening+' top window',sub:division+' · '+layout.label});
        });
      });
    });
  }
  cards.forEach(function(sg){
    var b=document.createElement('button');b.type='button';b.className='sug';var on=sg.n===st.panels&&sg.open.join()===st.open.join()&&String(sg.fan||'')===String(st.fan||'');if(sg.frenchToplight)on=on&&sg.frenchToplight===st.frenchToplight&&sg.toplightLayout===st.toplightLayout;b.setAttribute('aria-pressed',on);
    var t=JSON.parse(JSON.stringify(st));if(sg.frenchToplight){t.frenchToplight=sg.frenchToplight;t.toplightLayout=sg.toplightLayout}t.panels=sg.n;t.open=sg.open;t.fan=sg.fan;t.pw=sg.pw;t.view='out';
    b.innerHTML='<span class="pv">'+draw(t,{size:90})+'</span><span><b>'+sg.label+'</b><small>'+sg.sub+'</small></span>';
    b.addEventListener('click',function(){touched();applySug(sg);sync()});box.appendChild(b);
  });
}
// Keep the same choices available on both Size and Panel layout.
var toplightGroups=[$('.dim-msg'),$('.standard-layout-controls')].map(function(anchor){
  var group=document.createElement('div');
  group.innerHTML='<h3>Window above French doors</h3><div class="opts"><button type="button" data-k="frenchToplight" data-v="Fixed">Fixed</button><button type="button" data-k="frenchToplight" data-v="Push-opening">Push-opening</button></div>'+
    '<h3>Top window layout</h3><div class="opts"><button type="button" data-k="toplightLayout" data-v="Full width">One full-width panel</button><button type="button" data-k="toplightLayout" data-v="Two equal panels">Two equal panels with centre bar</button></div>';
  anchor.after(group);
  return group;
});
function renderLayout(){
  var p=st.product,bay=p==='windows'&&st.style==='Bay Window',sash=p==='windows'&&st.style==='Sash Window',max=bay?3:p==='french'?4:(RULES[p]||{}).max_panels||4,min=bay?3:p==='windows'?1:2;
  var pc=$('.pcount');pc.innerHTML='';
  for(var n=min;n<=max;n++){if((p==='french'&&n===3)||!countOK(n))continue;(function(n){var b=document.createElement('button');b.type='button';b.textContent=n+(n===1?' panel':' panels');b.setAttribute('aria-pressed',st.panels===n);
    b.addEventListener('click',function(){touched();applyLayout(n,openPattern(p,n),null,null);note(refit());sync()});pc.appendChild(b)})(n)}
  var pt=$('.ptoggles');pt.innerHTML='';var can=(p==='windows'&&!bay&&!sash)||p==='sliding';$('.op-h').hidden=!can;pt.hidden=!(can||bay||sash);$('.pc-h').hidden=pc.hidden=bay||sash;
  var bcs=$$('.bifold-controls'),bh='';
  if(p==='bifold'){
    var N=st.panels,bt=function(k,v,on,t){return '<button type="button" data-'+k+'="'+v+'" aria-pressed="'+on+'">'+t+'</button>'},m1=st.bifoldMode==='321'&&N>2;
    var M=mainSide(st),ot=M==='Left'?'right':'left';
    bh='<h3>Which is your main door? <small>(seen from outside)</small></h3><p class="hint" style="margin:-.3rem 0 .6rem">The one you will open and close every day.</p><div class="opts">'+bt('master-side','Left',M==='Left','Left door')+bt('master-side','Right',M==='Right','Right door')+'</div>';
    if(N>2)bh+='<h3>How do all the doors open? <small>(seen from outside)</small></h3><div class="opts">'+bt('bifold-mode','330',!m1,'All '+N+' panels to the '+ot+'<small>'+(N%2?'The main door opens on its own, or folds away with the others.':'The panels fold in pairs, so the main door does not open on its own.')+'</small>')+bt('bifold-mode','321',m1,'Main door to the '+M.toLowerCase()+', the other '+(N-1)+' to the '+ot+'<small>The main door opens on its own side. The others fold the opposite way.</small>')+'</div>';
  }
  if(p==='french')bh='<h3>Which is your main door? <small>(seen from outside)</small></h3><p class="hint" style="margin:-.3rem 0 .6rem">The one you will open first, every day.</p><div class="opts"><button type="button" data-master-side="Left" aria-pressed="'+(st.masterSide==='Left')+'">Left door</button><button type="button" data-master-side="Right" aria-pressed="'+(st.masterSide==='Right')+'">Right door</button></div>';
  if(p==='sliding'){
    var sn=st.panels,mask=function(a){return a.map(function(v){return v?'1':'0'}).join('')},all=mask(Array(sn).fill(1)),std=mask(openPattern(p,sn)),cur=mask(st.open);
    bh='<h3>Which panels slide open? <small>(seen from outside)</small></h3><div class="opts">'+(sn===2?[['11','Both panels','Left slides right, right slides left.'],['10','Left panel only','It slides across the right panel.'],['01','Right panel only','It slides across the left panel.']]:
      [[std,sn===3?'Both end panels':'Both middle panels',sn===3?'They slide over the fixed centre panel.':'They part in the middle and slide over the fixed end panels.'],[all,'All '+sn+' panels','Every panel slides.']]).map(function(q){return '<button type="button" data-slide="'+q[0]+'" aria-pressed="'+(cur===q[0])+'">'+q[1]+'<small>'+q[2]+'</small></button>'}).join('')+'</div>';
  }
  bcs.forEach(function(e){e.hidden=!bh;e.innerHTML=bh});
  if(bay){var info=document.createElement('p');info.className='note';info.textContent='Bay window: fixed centre section with opening side casements.';pt.appendChild(info)}if(sash){pt.hidden=false;var sinfo=document.createElement('p');sinfo.className='note';sinfo.textContent='Sash window: two vertically sliding sashes with a central meeting rail.';pt.appendChild(sinfo)}
  var cas=p==='windows'&&st.style==='Casement',WRr=winRules();
  if(can)st.open.forEach(function(v,k){var b=document.createElement('button');b.type='button';b.className='ptg'+(v?' on':'');b.innerHTML='<span>Panel '+(k+1)+'</span><b>'+(cas?(v==='top'?'Top-hung':v?'Side-hung':'Fixed'):v?(p==='sliding'?'Sliding':'Opening'):'Fixed')+'</b>';
    b.addEventListener('click',function(){touched();note('');
      if(cas){var a=kinds(k),at=a.indexOf(v);st.open[k]=a[(at+1)%a.length];if(a[0]!==true&&st.open[k]!==true&&at===a.length-1)note(st.h<WRr.sideMinH?'This window is too low for a side-hung opening.':'This panel is too wide for a side-hung opening. Choose more panels to make it narrower.')}
      else if(st.open[k]&&st.open.filter(Boolean).length===1)note(p==='sliding'?'At least one panel has to slide.':'At least one panel has to open.');
      else st.open[k]=!st.open[k];sync()});pt.appendChild(b)});
  if(cas&&st.fan)st.fan.forEach(function(v,k){var b=document.createElement('button');b.type='button';b.className='ptg'+(v?' on':'');b.innerHTML='<span>Top light '+(k+1)+'</span><b>'+(v?'Top opener':'Fixed')+'</b>';
    b.addEventListener('click',function(){touched();st.fan[k]=!st.fan[k];sync()});pt.appendChild(b)});
  if(cas&&st.h>=WRr.fanFrom){var fb=document.createElement('button');fb.type='button';fb.className='ptg';fb.innerHTML='<span>Top lights</span><b>'+(st.fan?'Remove':'Add')+'</b>';
    fb.addEventListener('click',function(){touched();st.fan=st.fan?null:Array(st.panels).fill(true);sync()});pt.appendChild(fb)}
  if(cas){var esc=document.createElement('p');esc.className='note';esc.textContent='Upstairs bedroom? Ask us about fire-escape hinges at your survey.';pt.appendChild(esc)}
  var dir=!(p==='sliding'||sash||bay||(p==='windows'&&st.style==='Tilt & Turn')),hand=onePanelHand(st);
  $$('.dir-opt').forEach(function(e){e.hidden=!dir});$$('.dir-first').forEach(function(e){e.hidden=!(p==='french'||p==='bifold')});$$('.hand-opt').forEach(function(e){e.hidden=!hand});$$('.tt-note').forEach(function(e){e.hidden=!(p==='windows'&&st.style==='Tilt & Turn')});
}
function setPressed(){
  toplightGroups.forEach(function(group){group.hidden=!hasFrenchToplight(st)});
  if(st.product==='bifold')st.material='Aluminium';
  $$('[data-k]').forEach(function(b){var k=b.dataset.k,v=b.dataset.v;b.setAttribute('aria-pressed',String(st[k])===v)});
  $$('.only-win').forEach(function(e){e.hidden=st.product!=='windows'});
  $$('[data-group=material] [data-v="uPVC"]').forEach(function(e){e.hidden=st.product==='bifold'});$$('[data-group=material] [data-v="Aluminium"]').forEach(function(e){e.hidden=st.product==='windows'&&st.style==='Sash Window'});
  $('.spin').setAttribute('aria-label',is3d()?'Turn the design all the way round':'Turn the picture');
  $('.cn-out').textContent=COLOURS[st.out];$('.cn-in').textContent=COLOURS[st.in];
  $$('[data-view]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.view===st.view)});
  $('.vlabel').textContent=st.view==='in'?'Internal view':'External view';
}
function renderSpec(){
  $('.wz-dl').innerHTML=rows().map(function(r){return '<dt>'+r[0]+'</dt><dd>'+r[1]+'</dd>'}).join('');
  $('.spec').innerHTML=rows().map(function(r,i){var stp=[1,2,4,5,5,3,3,6,6][i];return '<tr><th>'+r[0]+'</th><td>'+r[1]+'</td><td><button type="button" class="edit" data-go="'+stp+'">Edit</button></td></tr>'}).join('');
  $$('.spec .edit').forEach(function(b){b.addEventListener('click',function(){go(+b.dataset.go)})});
}
function fillForm(){
  var f=document.querySelector('#wz form.qform');if(!f)return;
  var svc=st.product==='windows'&&st.style==='Tilt & Turn'?'Tilt and Turn Windows':PRODUCTS[st.product].svc[st.material];
  var md=f.querySelector('details.more');if(md)md.open=true;
  var nr=f.querySelector('input[name=need][data-need=install]');if(nr&&!nr.checked){nr.checked=true;nr.dispatchEvent(new Event('change',{bubbles:true}))}
  if(f.product){Array.prototype.forEach.call(f.product.options,function(o){if(o.value===svc)f.product.value=svc})}
  if(f.width_mm)f.width_mm.value=st.w;if(f.height_mm)f.height_mm.value=st.h;
  if(f.design_details)f.design_details.value='Configurator design (ref '+refCode()+') — '+summaryText();
  /* these three always follow the design; notes go in the description box */
  [f.width_mm,f.height_mm,f.design_details].forEach(function(e){if(e)e.readOnly=true});
  if(f.postcode&&pcVal()&&!f.postcode.value)f.postcode.value=pcVal();
  /* the picture itself goes with the enquiry too */
  var pic=f.querySelector('input[name=design_picture]');if(!pic){pic=document.createElement('input');pic.type='file';pic.name='design_picture';pic.hidden=true;f.appendChild(pic)}
  clearTimeout(fillForm.t);fillForm.t=setTimeout(function(){makePng(function(b){if(!b)return;try{var dt=new DataTransfer();dt.items.add(new File([b],'design-'+refCode()+'.png',{type:'image/png'}));pic.files=dt.files}catch(e){}})},150);
  var setSel=function(sel,txt){if(!sel||!txt)return;Array.prototype.forEach.call(sel.options,function(o){if(txt.toLowerCase().indexOf(o.text.toLowerCase())===0)sel.value=o.value})};
  setSel(f.colour,COLOURS[st.out]);setSel(f.handles,st.handle);
}
function refCode(){var s=summaryText(),h=0;for(var i=0;i<s.length;i++){h=(h*31+s.charCodeAt(i))>>>0}return 'SDG-'+h.toString(36).toUpperCase().slice(0,6)}
function pcVal(){var el=$('.cfg-pc');return el?el.value.trim().toUpperCase().replace(/\s+/g,' '):''}
var UK_PC=/^[A-Z]{1,2}[0-9][A-Z0-9]?\s?[0-9][A-Z]{2}$/;
function waText(img){return 'Hi Sam Double Glazing Ltd, I\'d like a free quote for this design (ref '+refCode()+'):\n'+rows().map(function(r){return '• '+r[0]+': '+r[1]}).join('\n')+'\nPostcode: '+(pcVal()||'(not given)')+(img?'\nDesign photo: '+img:'')}
function sync(){
  var wv=$('.in-w'),hv=$('.in-h');if(document.activeElement!==wv)wv.value=st.w;if(document.activeElement!==hv)hv.value=st.h;
  if(st.open.length!==st.panels)st.open=openPattern(st.product,st.panels);
  var noBars=st.product==='bifold'||st.product==='sliding';if(noBars)st.bars='No';
  $$('.bars-opt').forEach(function(e){e.hidden=noBars});
  var casN=st.product==='windows'&&st.style==='Casement';
  if(st.fan&&(!casN||st.fan.length!==st.panels||st.h<winRules().fanFrom))st.fan=null;
  if(st.pw&&st.pw.length!==st.panels)st.pw=null;
  if(!casN)st.open=st.open.map(function(v){return v==='top'?true:v});
  paint();
  /* these lists are rebuilt, so put the keyboard focus back on the same button */
  var act=document.activeElement,lists=['.prods','.sugs','.pcount','.ptoggles','.bifold-controls'],li=null,ix=-1;
  lists.forEach(function(c){$$(c).forEach(function(b){if(b.contains(act)){li=b;ix=$$('button',b).indexOf(act)}})});
  renderProducts();renderSugs();renderLayout();setPressed();renderSpec();if(st.step===8)fillForm();
  if(li){var nb=$$('button',li)[ix];if(nb)nb.focus({preventScroll:true})}
  save();
}
/* ---------- keep the design if the page is refreshed ---------- */
var KEY='sdg-design';
function save(){if(!started)return;try{localStorage.setItem(KEY,JSON.stringify({t:Date.now(),s:st}))}catch(e){}var a=$('.again');if(a)a.hidden=false}
function restore(){
  try{
    var o=JSON.parse(localStorage.getItem(KEY)||'null'),d=o&&o.s;if(!d||Date.now()-o.t>14*864e5)return false;
    var one=function(v,a){return a.indexOf(v)>=0},t=JSON.parse(JSON.stringify(st));
    if(!PRODUCTS[d.product]||!one(d.style,['Casement','Tilt & Turn','Bay Window','Sash Window'])||!COLOURS[d.out]||!COLOURS[d['in']]||!HANDLES[d.handle]||!one(d.glass,['Clear','Stippolyte','Satin'])||!Array.isArray(d.open)||d.open.length!==d.panels)return false;
    var L=limits(d);if(!(d.w>=L.w0&&d.w<=L.w1&&d.h>=L.h0&&d.h<=L.h1))return false;
    Object.keys(t).forEach(function(k){if(k in d)st[k]=d[k]});st.prev=d.prev||null;
    if(!countOK(st.panels)){Object.keys(t).forEach(function(k){st[k]=t[k]});return false}
    st.masterSide=mainSide(st);st.foldSide=foldTo(st);st.step=1;return Math.max(1,Math.min(7,+d.step||1));
  }catch(e){return false}
}
/* ---------- picture: drawing, or real 3D for the products that have it ---------- */
var T3=null,t3state='',flat=false,wasOpen=0;
function can3d(){if(can3d.v===undefined){can3d.v=false;try{var c=document.createElement('canvas');can3d.v=!!(window.WebGL2RenderingContext&&c.getContext('webgl2',{failIfMajorPerformanceCaveat:!/[?&]gl=1/.test(location.search)}))&&!(navigator.connection&&navigator.connection.saveData)}catch(e){}}return can3d.v}
function is3d(){return !!T3&&!flat}
var ready3=false;function wake3(){if(!ready3){ready3=true;paint()}}
function paint(){
  view.innerHTML=draw(st,{plain:st.step<=3});
  if(ready3&&!flat&&!T3&&t3state!=='bad'&&can3d())load3d();
  var on=is3d();root.classList.toggle('is3d',on);$$('.only3d').forEach(function(e){e.hidden=!on});$('.turnhint').textContent=on?'Drag to turn · tap a window or door to open it':'Drag to turn';
  var f=$('.flat3');f.hidden=!T3;f.textContent=flat?'3D':'Drawing';
  if(on){T3.update(view3());labels3()}else if(T3)T3.stop();
}
function view3(){
  var n=st.panels,p=st.product,pw=p==='french'&&n===4?[sideShare(st.w),.5-sideShare(st.w)]:st.pw&&st.pw.length===n?st.pw:Array(n).fill(1/n),dir=p==='sliding'||(p==='windows'&&(st.style==='Bay Window'||st.style==='Sash Window'))?'Outward':st.dir;
  return{product:p,style:p==='windows'?st.style:'',material:st.material,w:st.w,h:st.h,panels:n,open:st.open,fan:p==='windows'&&st.style==='Casement'?st.fan:null,fanH:winRules().fanH,pw:pw,bars:st.bars==='Yes',hand:onePanelHand(st)?st.hand:'',
    light:hasFrenchToplight(st)?{h:toplightH(st.h),push:st.frenchToplight==='Push-opening',two:st.toplightLayout==='Two equal panels'}:null,
    main:p==='french'?st.masterSide:'',master:p==='bifold'&&st.bifoldMode==='321'&&n>2?st.masterSide:'',fold:p==='bifold'?foldTo(st):'',dir:dir,out:st.out,inn:st['in'],glass:st.glass,handleName:st.handle,view:st.view,label:(p==='bifold'||p==='french')&&(st.step===2||st.step===5)};
}
function labels3(){
  var i=T3.info(),o=$('.open3'),n=$('.one3');o.hidden=!i.can;o.textContent=i.open?'Close':'Open';
  var t={main:['One door','Close one'],tilt:['Tilt','Close tilt'],top:['Open top','Close top']}[i.one];
  n.hidden=!t||(i.open&&i.one==='main');if(t)n.textContent=t[i.oneOn?1:0];
}
function load3d(){
  if(t3state)return;t3state='load';root.classList.add('load3d');
  var sc=document.createElement('script');sc.src=root.dataset.three;sc.async=true;
  var fail=function(){t3state='bad';T3=null;root.classList.remove('load3d');paint()},tm=setTimeout(fail,20000);
  sc.onerror=function(){clearTimeout(tm);fail()};
  sc.onload=function(){clearTimeout(tm);if(t3state==='bad')return;try{T3=window.SamDoors3D($('.wz-3d'),{lost:fail,change:function(){touched();labels3()}});t3state='on';root.classList.remove('load3d');track('configurator_3d',{product:st.product});paint();setPressed();T3.hello()}catch(e){fail()}};
  document.head.appendChild(sc);
}
function go(n,quiet){
  if(st.step===4&&n!==4){if(n>4){if(!dims()){var bad=$('.dims [aria-invalid=true]');if(bad)bad.focus();return}}else{$('.in-w').value=st.w;$('.in-h').value=st.h;$('.dim-msg').hidden=true}}
  if(!quiet&&n!==st.step&&st.step!==2)note('');
  st.step=Math.max(1,Math.min(8,n));
  paint();save();
  panes.forEach(function(p){p.hidden=+p.dataset.step!==st.step});
  steps.forEach(function(b,i){var li=b.parentNode;li.className=i+1<st.step?'done':i+1===st.step?'cur':'';b.setAttribute('aria-current',i+1===st.step?'step':'false')});
  $('.wz-n').textContent=st.step;$('.pct').textContent=Math.round(st.step/8*100)+'% complete';$('.bar i').style.width=(st.step/8*100)+'%';
  back.style.visibility=st.step===1?'hidden':'visible';next.hidden=st.step===8;
  next.innerHTML=(st.step===7?'Get my free quote':'Next')+' <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>';
  $('.wz-mid').textContent=['','Product','Style & material','Colour','Size','Layout & opening','Glass & handles','Review','Your details'][st.step];
  root.classList.toggle('on-send',st.step===8);root.classList.toggle('pin',[2,3,5,6].indexOf(st.step)>=0);
  if(st.step===8)fillForm();
  if(st.step===7)track('design_review',{product:st.product});
  if(quiet)return;var el=window.innerWidth<=960&&st.step!==8?$('.wz-grid'):root,top=el.getBoundingClientRect().top+window.scrollY-(window.innerWidth<=960?78:90);if(window.scrollY>top||el!==root)window.scrollTo({top:top,behavior:'smooth'});
}
steps.forEach(function(b){b.addEventListener('click',function(){go(+b.dataset.go)})});
back.addEventListener('click',function(){go(st.step-1)});next.addEventListener('click',function(){go(st.step+1)});
root.addEventListener('click',function(e){var bm=e.target.closest('[data-bifold-mode]');if(bm){st.bifoldMode=bm.dataset.bifoldMode;sync()}var sl=e.target.closest('[data-slide]');if(sl){touched();note('');st.open=sl.dataset.slide.split('').map(function(c){return c==='1'});sync()}var ms=e.target.closest('[data-master-side]');if(ms){touched();st.masterSide=ms.dataset.masterSide;st.foldSide=st.masterSide==='Left'?'Right':'Left';st.view='out';sync()}var b=e.target.closest('[data-k]');if(b&&root.contains(b)){if(st.product==='bifold'&&b.dataset.k==='material'&&b.dataset.v==='uPVC')return;touched();note('');if(b.dataset.k==='style')pickStyle(b.dataset.v);else st[b.dataset.k]=b.dataset.v;sync()}
  var v=e.target.closest('[data-view]');if(v){st.view=v.dataset.view;sync()}});
function dims(){
  clearTimeout(window.__wd);var w=Math.round(parseFloat($('.in-w').value)),h=Math.round(parseFloat($('.in-h').value)),m=$('.dim-msg'),L=limits(st),okW=w>=L.w0&&w<=L.w1,okH=h>=L.h0&&h<=L.h1;
  m.hidden=okW&&okH;$('.in-w').setAttribute('aria-invalid',!okW);$('.in-h').setAttribute('aria-invalid',!okH);
  m.textContent=(okW?'':'Width has to be between '+L.w0+' and '+L.w1+' mm for this product. ')+(okH?'':'Height has to be between '+L.h0+' and '+L.h1+' mm for this product. ')+'Need another size? Send us a WhatsApp message and we will help.';
  if(okW&&okH&&(w!==st.w||h!==st.h)){touched();st.w=w;st.h=h;note(refit());sync()}
  return okW&&okH}
['change','input'].forEach(function(ev){$('.in-w').addEventListener(ev,function(){clearTimeout(window.__wd);window.__wd=setTimeout(dims,ev==='input'?500:0)});$('.in-h').addEventListener(ev,function(){clearTimeout(window.__wd);window.__wd=setTimeout(dims,ev==='input'?500:0)})});

/* turn: drag + 360 sway */
var stage=$('.stage'),turn=$('.turn'),ry=-14,drag=false,x0=0,r0=0,spin=false,raf=0,t0=0,sb=$('.spin');
function set(v){ry=Math.max(-50,Math.min(50,v));turn.style.transform='rotateY('+ry+'deg) rotateX(3deg)'}set(ry);
stage.addEventListener('pointerdown',function(e){drag=true;x0=e.clientX;r0=ry;stop();try{stage.setPointerCapture(e.pointerId)}catch(_){}});
stage.addEventListener('pointermove',function(e){if(drag)set(r0+(e.clientX-x0)*.35)});
['pointerup','pointercancel'].forEach(function(ev){stage.addEventListener(ev,function(){drag=false})});
function stop(){spin=false;sb.setAttribute('aria-pressed','false');cancelAnimationFrame(raf)}
function loop(t){if(!spin)return;if(!t0)t0=t;set(Math.sin((t-t0)/900)*42);raf=requestAnimationFrame(loop)}
sb.addEventListener('click',function(){if(is3d()){T3.spin();return}if(spin){stop();return}spin=true;t0=0;sb.setAttribute('aria-pressed','true');raf=requestAnimationFrame(loop)});

/* download image */
/* design image as PNG blob (shared by download and WhatsApp share) */
function makePng(cb){
  var svg=view.querySelector('svg'),vb=svg.viewBox.baseVal,W=1000,H=1400,cv=document.createElement('canvas'),c=cv.getContext('2d'),im=new Image();
  var wrap=function(t,max){var out=[],l='';t.split(' ').forEach(function(w){var n=l?l+' '+w:w;if(l&&c.measureText(n).width>max){out.push(l);l=w}else l=n});out.push(l);return out};
  im.onerror=function(){cb(null)};
  im.onload=function(){try{
    c.font='400 26px Poppins, sans-serif';
    var rs=rows().map(function(r){return[r[0],wrap(r[1],W-330-60)]}),n=rs.reduce(function(a,r){return a+r[1].length},0),y0=820,yR=y0+130+n*38+rs.length*4;
    H=Math.max(1400,yR+150);cv.width=W;cv.height=H;
    c.fillStyle='#F4F6F8';c.fillRect(0,0,W,H);
    var shot=null;if(is3d())try{shot=T3.snapshot(920,440)}catch(e){}
    var bx=shot?{y:500,h:290}:{y:60,h:700};if(shot)c.drawImage(shot,40,30,920,440);
    var sc=Math.min(760/vb.width,bx.h/vb.height),dw=vb.width*sc,dh=vb.height*sc;c.drawImage(im,(W-dw)/2,bx.y+(bx.h-dh)/2,dw,dh);
    c.fillStyle='#10294B';c.fillRect(0,y0,W,H-y0);c.fillStyle='#fff';c.font='700 40px Poppins, sans-serif';c.fillText('Sam Double Glazing Ltd — my design',60,y0+75);
    c.font='400 26px Poppins, sans-serif';var y=y0+130;rs.forEach(function(r){c.fillStyle='#9fb0c4';c.fillText(r[0],60,y);c.fillStyle='#fff';r[1].forEach(function(l){c.fillText(l,330,y);y+=38});y+=4});
    c.fillStyle='#9fb0c4';c.font='400 24px Poppins, sans-serif';c.fillText('Ref '+refCode()+'  ·  Final design confirmed at your free survey',60,y+22);
    c.fillStyle='#ff8a90';c.font='600 28px Poppins, sans-serif';c.fillText('07399 331633  ·  samdoubleglazingltd.co.uk',60,y+72);
    cv.toBlob(cb,'image/png')}catch(e){cb(null)}};
  im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(new XMLSerializer().serializeToString(svg).replace('<svg ','<svg width="'+vb.width+'" height="'+vb.height+'" '));
}
function saveBlob(blob,name){var a=document.createElement('a');a.download=name;a.href=URL.createObjectURL(blob);document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},1000)}
$('.go-dl').addEventListener('click',function(){makePng(function(b){if(b)saveBlob(b,'my-design-'+refCode()+'.png')})});

/* WhatsApp: needs a UK postcode first (if the field is on the page); on phones, share the PNG natively */
function waLink(img){return 'https://wa.me/'+root.dataset.wa+'?text='+encodeURIComponent(waText(img))}
/* upload the design PNG (server stores it in Blob and returns a public URL); null if unavailable */
function uploadDesign(blob){
  var ctl=typeof AbortController!=='undefined'?new AbortController():null,t=setTimeout(function(){if(ctl)ctl.abort()},9000);
  return fetch('/api/design-image',{method:'POST',headers:{'Content-Type':'image/png'},body:blob,signal:ctl?ctl.signal:undefined})
    .then(function(r){return r.ok?r.json():null}).then(function(j){clearTimeout(t);return j&&j.url?j.url:null})
    .catch(function(){clearTimeout(t);return null});
}
var sent=null;
$$('.go-wa',root).forEach(function(a){a.addEventListener('click',function(e){
  e.preventDefault();
  var pcEl=$('.cfg-pc'),msg=$('.cfg-pc-msg');
  if(pcEl&&!UK_PC.test(pcVal())){pcEl.setAttribute('aria-invalid','true');if(msg)msg.hidden=false;pcEl.focus();return}
  track('whatsapp_click',{product:st.product,ref:refCode(),postcode_given:!!pcVal()});
  var btn=a,orig=btn.innerHTML,ref=refCode(),old=btn.parentNode.querySelector('.cfg-upload-msg');if(old)old.remove();
  btn.setAttribute('aria-busy','true');btn.textContent='Preparing your design…';btn.style.pointerEvents='none';
  var free=function(){btn.removeAttribute('aria-busy');btn.innerHTML=orig;btn.style.pointerEvents=''};
  var open=function(url){location.href=waLink(url);setTimeout(free,1200)}; /* the page stays open behind WhatsApp, so the button has to work again */
  if(sent&&sent.ref===ref){open(sent.url);return}
  makePng(function(b){
    (b?uploadDesign(b):Promise.resolve(null)).then(function(url){
      track('design_upload',{ok:!!url,ref:ref});
      if(url){sent={ref:ref,url:url};open(url);return}
      /* no link available: say so, save the PNG so it can be attached by hand, then open WhatsApp with the text */
      if(b)saveBlob(b,'my-design-'+ref+'.png');
      var nt=document.createElement('p');nt.setAttribute('role','status');nt.className='cfg-upload-msg';
      nt.textContent='We could not attach your design photo just now. Your details will still open in WhatsApp'+(b?', and your design image has been saved to your device to send with it.':'.');
      btn.parentNode.insertBefore(nt,btn.nextSibling);setTimeout(function(){open('')},2500);
    });
  });
})});
if($('.cfg-pc'))$('.cfg-pc').addEventListener('input',function(){var m=$('.cfg-pc-msg');if(m)m.hidden=true;this.removeAttribute('aria-invalid')});

/* 3D buttons */
$('.open3').addEventListener('click',function(){if(!T3)return;touched();T3.toggle();labels3()});
$('.one3').addEventListener('click',function(){if(!T3)return;touched();T3.toggleOne();labels3()});
$('.flat3').addEventListener('click',function(){flat=!flat;paint();setPressed()});
$('.again').addEventListener('click',function(){try{localStorage.removeItem(KEY)}catch(e){}location.href=location.pathname});

/* start: a link such as ?product=bifold wins, then the design from the last visit */
var q=new URLSearchParams(location.search).get('product'),back2=1;
var rs=restore();if(q&&PRODUCTS[q]&&(!rs||st.product!==q))pickProduct(q);else if(rs){back2=rs;started=true}else applySug(suggestions()[0]);
track('configurator_visit',{product:st.product});
go(back2,true);sync();
/* the 3D part loads after the page itself, or as soon as somebody starts */
if(document.readyState==='complete')setTimeout(wake3,300);else window.addEventListener('load',function(){setTimeout(wake3,500)});
root.addEventListener('pointerdown',wake3,{once:true});
})();
