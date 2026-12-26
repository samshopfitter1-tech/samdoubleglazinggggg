/* Real 3D windows and doors for the configurator. Everything is built from the customer's own choices.
   World: x = left to right seen from outside, y = up, +z = outside. Metres. */
import * as T from 'three';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
import {toCreasedNormals} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,soft=k=>k*k*(3-2*k),seg=(t,a,b)=>soft(clamp((t-a)/(b-a)));
const poly=pts=>new T.Shape(pts.map(p=>new T.Vector2(...p)));
const box=(d0,z0,d1,z1,r=.002)=>[[d0+r,z0],[d1-r,z0],[d1,z0+r],[d1,z1-r],[d1-r,z1],[d0+r,z1],[d0,z1-r],[d0,z0+r]];
const place={bottom:(b,s,d,z)=>[b.x0+s,b.y0+d,z],top:(b,s,d,z)=>[b.x1-s,b.y1-d,z],left:(b,s,d,z)=>[b.x0+d,b.y1-s,z],right:(b,s,d,z)=>[b.x1-d,b.y0+s,z]};
/* one rail of a mitred frame: the profile (depth into the frame d, thickness z) swept along a side */
function rail(b,side,shape,mat){const L=side==='bottom'||side==='top'?b.x1-b.x0:b.y1-b.y0;let g=new T.ExtrudeGeometry(shape,{depth:1,bevelEnabled:false});const p=g.attributes.position,uv=new Float32Array(p.count*2);
  for(let i=0;i<p.count;i++){const d=p.getX(i),z=p.getY(i),s=mix(d,L-d,p.getZ(i));uv[i*2]=s*1.1;uv[i*2+1]=(d+z)*7;p.setXYZ(i,...place[side](b,s,d,z))}
  g.setAttribute('uv',new T.BufferAttribute(uv,2));g=toCreasedNormals(g,.6);const m=new T.Mesh(g,mat);m.castShadow=m.receiveShadow=true;return m}
const ring=(b,shape,mat,g,sides=['left','right','top','bottom'])=>sides.forEach(s=>g.add(rail(b,s,shape,mat)));
const bx=(w,h,d,mat,x,y,z,g)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),mat);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;g.add(m);return m};
const cyl=(r,l,mat,x,y,z,g,ax='y')=>{const m=new T.Mesh(new T.CylinderGeometry(r,r,l,20),mat);if(ax==='z')m.rotation.x=Math.PI/2;m.position.set(x,y,z);m.castShadow=true;g.add(m);return m};
const canvasTex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;return t};
const seeded=s=>()=>{s=(s*16807)%2147483647;return s/2147483647};

window.SamDoors3D=function(host,opt={}){
const R=new T.WebGLRenderer({antialias:true,alpha:true});R.toneMapping=T.NeutralToneMapping;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
const canvas=R.domElement;canvas.setAttribute('aria-hidden','true');host.appendChild(canvas);host.tabIndex=0;host.setAttribute('role','img');
const S=new T.Scene(),cam=new T.PerspectiveCamera(32,1,.1,60);
S.environment=new T.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.62;
const sun=new T.DirectionalLight(0xfffaf2,1.65),sun2=new T.DirectionalLight(0xeaf2ff,2.7);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.radius=5;sun.shadow.bias=-.0003;sun.shadow.normalBias=.015;
sun2.position.set(-3,3,-6);S.add(sun,sun.target,sun2,new T.HemisphereLight(0xf2f7ff,0xcdbfa8,.42));
const std=(c,r=.5,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,...o});
const rubber=std(0x15171a,.85),steel=std(0xc6ccd1,.3,{metalness:.9}),dark=std(0x22262a,.6),spacer=std(0x3a3e42,.6);

/* ---------- colours, wood grain, glass ---------- */
const mats={};
function paintMat(v){if(mats[v])return mats[v];const wood=v.startsWith('wood:'),hex=v.replace('wood:','');
  if(!wood)return mats[v]=new T.MeshPhysicalMaterial({color:hex==='#f7f7f5'?0xeeeeeb:hex,roughness:.46,clearcoat:.2,clearcoatRoughness:.5});
  const base=new T.Color(hex),rnd=seeded(77),t=canvasTex(1024,256,(x,w,h)=>{x.fillStyle=hex;x.fillRect(0,0,w,h);for(let i=0;i<230;i++){const y=rnd()*h,a=2+rnd()*7,p=rnd()*6;x.strokeStyle=rnd()>.42?`rgba(38,16,4,${.07+rnd()*.24})`:`rgba(255,214,150,${.05+rnd()*.13})`;x.lineWidth=.6+rnd()*2.4;for(const o of[-h,0,h]){x.beginPath();for(let k=0;k<=w;k+=32)x.lineTo(k,y+o+Math.sin(k/w*Math.PI*2+p)*a);x.stroke()}}});
  t.colorSpace=T.SRGBColorSpace;return mats[v]=new T.MeshPhysicalMaterial({map:t,roughness:.55,clearcoat:.15,clearcoatRoughness:.6})}
const HC={White:[0xf2f2f0,.4,0],Chrome:[0xd5d9dd,.14,1],Black:[0x191b1d,.45,.1],Gold:[0xd2a544,.22,1]},hm={};
const handleMat=n=>hm[n]||(hm[n]=std(HC[n][0],HC[n][1],{metalness:HC[n][2]}));
const bump=canvasTex(512,512,(x,w,h)=>{const rnd=seeded(5);x.fillStyle='#808080';x.fillRect(0,0,w,h);for(let i=0;i<2600;i++){const r=5+rnd()*11,a=rnd()*w,b=rnd()*h,up=rnd()>.45;for(const ox of[-w,0,w])for(const oy of[-h,0,h]){const X=a+ox,Y=b+oy;if(X<-r||X>w+r||Y<-r||Y>h+r)continue;const g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,up?'rgba(255,255,255,.5)':'rgba(0,0,0,.45)');g.addColorStop(1,'rgba(128,128,128,0)');x.fillStyle=g;x.fillRect(X-r,Y-r,2*r,2*r)}}});
const glassMat={
  Clear:new T.MeshPhysicalMaterial({color:0xcfe4ee,roughness:.04,transparent:true,opacity:.17,envMapIntensity:1.5,depthWrite:false,side:T.DoubleSide}),
  Satin:new T.MeshPhysicalMaterial({color:0xeef3f5,roughness:.75,transparent:true,opacity:.90,envMapIntensity:.8,depthWrite:false,side:T.DoubleSide}),
  Stippolyte:new T.MeshPhysicalMaterial({color:0xd9e5ea,roughness:.22,transparent:true,opacity:.84,bumpMap:bump,bumpScale:5,envMapIntensity:1.5,depthWrite:false,side:T.DoubleSide})};

/* a tag that names the main door while the customer chooses it */
const tagTex=canvasTex(512,160,(x,w,h)=>{x.fillStyle='#d92732';x.beginPath();x.roundRect(6,6,w-12,h-12,70);x.fill();x.fillStyle='#fff';x.font='700 74px Poppins, Arial, sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('Main door',w/2,h/2+4)});tagTex.colorSpace=T.SRGBColorSpace;
const tag=new T.Sprite(new T.SpriteMaterial({map:tagTex,depthTest:false,transparent:true,toneMapped:false}));tag.renderOrder=20;
/* ---------- ground: patio outside, wood floor inside ---------- */
const ground=new T.Group();S.add(ground);
const patio=canvasTex(1024,1024,(x,w,h)=>{const rnd=seeded(9),n=2,q=w/n;for(let i=0;i<n;i++)for(let j=0;j<n;j++){const b=196+rnd()*16;x.fillStyle=`rgb(${b+4},${b},${b-8})`;x.fillRect(i*q,j*q,q,q);for(let k=0;k<1500;k++){x.fillStyle=`rgba(${rnd()>.5?'255,252,245':'105,98,86'},${rnd()*.1})`;const r=1+rnd()*4;x.fillRect(i*q+rnd()*q,j*q+rnd()*q,r,r)}x.strokeStyle='#a9a294';x.lineWidth=6;x.strokeRect(i*q,j*q,q,q)}});
const oak=canvasTex(1024,1024,(x,w,h)=>{const rnd=seeded(21),n=6,pw=w/n;for(let i=0;i<n;i++){let y=-rnd()*400;while(y<h){const l=380+rnd()*300,b=168+rnd()*26;x.fillStyle=`rgb(${b+40},${b+6},${b-36})`;x.fillRect(i*pw,y,pw,l);for(let k=0;k<22;k++){x.strokeStyle=`rgba(${rnd()>.5?'110,70,34':'244,212,164'},${.05+rnd()*.12})`;x.lineWidth=.7+rnd()*1.6;const a=i*pw+rnd()*pw;x.beginPath();x.moveTo(a,y);x.bezierCurveTo(a+rnd()*12-6,y+l*.3,a+rnd()*12-6,y+l*.6,a+rnd()*8-4,y+l);x.stroke()}x.fillStyle='rgba(70,42,18,.45)';x.fillRect(i*pw,y,pw,2);y+=l}x.fillRect(i*pw,0,2,h)}});
patio.colorSpace=oak.colorSpace=T.SRGBColorSpace;
const mPatio=std(0xffffff,.9,{map:patio}),mOak=std(0xffffff,.5,{map:oak}),mWall=std(0xe4dfd5,.95);
const brick=canvasTex(1024,1024,(x,w,h)=>{const rnd=seeded(33),rows=12,cols=4,bh=h/rows,bw=w/cols;x.fillStyle='#b9b0a2';x.fillRect(0,0,w,h);for(let j=0;j<rows;j++)for(let i=-1;i<cols;i++){const X=i*bw+(j%2?bw/2:0),k=rnd(),c=[150+k*34,106+k*30,76+k*24];for(const ox of i===-1||i===cols-1?[0,w]:[0]){x.fillStyle=`rgb(${c.map(v=>v|0).join()})`;x.fillRect(X+ox+6,j*bh+6,bw-12,bh-12)}for(let q=0;q<90;q++){x.fillStyle=`rgba(${rnd()>.5?'236,206,168':'70,42,28'},${rnd()*.16})`;x.fillRect(X+8+rnd()*(bw-20),j*bh+8+rnd()*(bh-18),1+rnd()*5,1+rnd()*4)}}});
brick.colorSpace=T.SRGBColorSpace;const mBrick=std(0xffffff,.95,{map:brick});

/* ---------- doors ---------- */
let N=null,X=null,ops=[],leaves=[],stacks=[],spec=null,key='',shape='',O=null,leafW=1,cars=[],plan=[],midDir=1,midUsed=false;
const F=.055,TH=.07,YB=.052;
const half={ // left half of each profile is the room side, right half the outside
  frame:[[0,0],[.044,0],[.044,.024],[F,.024],[F,.030],[F-.012,.030],[F-.012,.039],[.003,.039],[0,.036]],
  leaf:[[0,0],[.052,0],[.052,.0150],[.062,.0150],[.062,.020],[.052,.029],[.046,.035],[.002,.035],[0,.033]],
  sill:[[0,0],[.026,0],[.026,.028],[.040,.034],[.040,.040],[.030,.046],[.012,.056],[0,.052]]};
const flip=a=>a.map(([d,z])=>[d,-z]).reverse();
function freeGroup(g){g.traverse(o=>{if(o.geometry)o.geometry.dispose()});g.parent?.remove(g)}
/* double glazing: two sheets and one spacer; triple: three sheets and two spacers. Obscure glass is the outer sheet. */
const sheets=v=>v.triple?[[-.015,'Clear'],[0,'Clear'],[.015,v.glass]]:v.glass==='Clear'?[[-.0125,'Clear'],[.0125,'Clear']]:[[0,v.glass]],spacers=v=>v.triple?[[-.0140,-.0012],[.0012,.0140]]:[[-.010,.010]];
function leafMesh(W,H,mo,mi,v){const g=new T.Group(),b={x0:0,x1:W-.004,y0:YB,y1:H-F-.004},s=.062;
  ring(b,poly(half.leaf),mo,g);ring(b,poly(flip(half.leaf)),mi,g);
  for(const z of[-1,1])ring(b,poly(box(s-.004,z*.014-.0015,s+.0035,z*.014+.0015,.0006)),rubber,g);
  for(const[a,c]of spacers(v))ring(b,poly(box(s-.012,a,s+.009,c,.0004)),spacer,g);
  const w=b.x1-2*s+.01,h=b.y1-b.y0-2*s+.01,geo=new T.PlaneGeometry(w,h),uv=geo.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*w*3.2,uv.getY(i)*h*3.2);
  for(const[z,k]of sheets(v)){const m=new T.Mesh(geo,glassMat[k]);m.position.set(b.x1/2,(b.y0+b.y1)/2,z);m.renderOrder=3;g.add(m)}
  bx(.0052,b.y1-b.y0,.016,rubber,W-.002,(b.y0+b.y1)/2,0,g);bx(W-.004,.016,.012,rubber,b.x1/2,YB-.006,0,g);return g}
/* lever handle and lock on both faces */
function lever(g,W,mat){const x=W-.036,y=1.0;for(const s of[1,-1]){const z=s*.036,pl=new T.Mesh(new T.CapsuleGeometry(.0165,.20,8,24),mat);pl.scale.z=.32;pl.position.set(x,y-.02,z+s*.002);g.add(pl);
  cyl(.0105,.03,mat,x,y+.045,z+s*.018,g,'z');const lv=new T.Mesh(new T.CapsuleGeometry(.0088,.105,8,20),mat);lv.rotation.z=Math.PI/2;lv.position.set(x-.052,y+.045,z+s*.034);lv.castShadow=true;g.add(lv);
  cyl(.0095,.012,steel,x,y-.055,z+s*.006,g,'z');bx(.0022,.0085,.013,dark,x,y-.055,z+s*.0065,g)}}
function pull(g,x,mat,s){for(const y of[-.055,.055])cyl(.006,.03,mat,x,1.02+y,s*.05,g,'z');const c=new T.Mesh(new T.CapsuleGeometry(.0072,.115,8,18),mat);c.position.set(x,1.02,s*.066);c.castShadow=true;g.add(c)}
function hinge(g,s,H,mat){for(const y of[.28,H/2,H-.30]){cyl(.0085,.11,mat,-.002,y,s*.041,g);for(const q of[-1,1])bx(.034,.09,.006,mat,-.002+q*.018,y,s*.036,g)}}
/* view: how far things swing out, on which side, and the height the opening starts at (windows sit on a low wall) */
let VW={reach:1,out:1,yb:0,m:.34};
function build(v){
  tag.removeFromParent();if(N)freeGroup(N);if(X)freeGroup(X);N=new T.Group();X=new T.Group();S.add(N,X);ops=[];leaves=[];stacks=[];cars=[];plan=[];
  if(v.product==='bifold')buildBifold(v);else buildOther(v);
  host.setAttribute('aria-label',`3D view of your design, ${v.w} by ${v.h} mm. Use the left and right arrow keys to turn it.`);
}
/* brick outside, plaster inside, and the ground on both sides */
function surround(W,H,yb,m,reach){
  /* two leaves: brick outside, plaster inside, so the reveals look right from both sides */
  const D=.11,wl=(w,h,x,y)=>{bx(w,h,D,mWall,x,y,-D/2,X);const o=bx(w,h,D,mBrick,x,y,D/2,X),p=o.geometry.attributes.position,u=o.geometry.attributes.uv,n=o.geometry.attributes.normal;
    for(let i=0;i<p.count;i++)u.setXY(i,((Math.abs(n.getX(i))>.5?p.getZ(i):p.getX(i))+x)/.9,(p.getY(i)+y)/.9)};
  const top=m*.7,full=yb+H+top;wl(m,full,-W/2-m/2-.002,full/2);wl(m,full,W/2+m/2+.002,full/2);wl(W+.004,top-.002,0,yb+H+top/2+.001);if(yb)wl(W+.004,yb-.032,0,(yb-.032)/2);
  ground.children.slice().forEach(o=>{o.geometry.dispose();ground.remove(o)});
  const gw=W+2*m+(yb?.7:1.7),gd=reach,slab=(mat,z,tw)=>{const g=new T.BoxGeometry(gw,.07,gd),uv=g.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*gw/tw,uv.getY(i)*gd/tw);const o=new T.Mesh(g,mat);o.position.set(0,-.036,z);o.receiveShadow=true;ground.add(o)};
  slab(mPatio,gd/2,1.2);slab(mOak,-gd/2,1.1);
  const r=Math.max(gw,full)*.62;sun.position.set(-r*.75,full+r*.9,r*1.25);sun.target.position.set(0,full*.35,0);Object.assign(sun.shadow.camera,{left:-r*1.25,right:r*1.25,top:r*1.2,bottom:-r*1.1,near:.2,far:r*5});sun.shadow.camera.updateProjectionMatrix();
}
function buildBifold(v){const W=v.w/1000,H=v.h/1000,inward=v.dir==='Inward';
  O={x0:-W/2,x1:W/2,y0:0,y1:H};leafW=(W-2*F-.008)/v.panels;
  /* everything is built opening outwards; for doors that open inwards the set is turned over, so the two face colours swap */
  const mo=paintMat(inward?v.inn:v.out),mi=paintMat(inward?v.out:v.inn),hw=handleMat(v.handleName);
  for(const s of['left','right','top']){N.add(rail(O,s,poly(half.frame),mo),rail(O,s,poly(flip(half.frame)),mi));
    N.add(rail(O,s,poly(box(.040,-.0445,F+.0145,-.0365)),mi),rail(O,s,poly(box(F-.002,-.0372,F+.0115,-.0345,.0006)),rubber))}
  ring(O,poly(box(.0435,-.0236,.0458,.0236,.0004)),rubber,N,['left','right','top']);N.add(rail(O,'bottom',poly(box(.0255,-.0118,.0275,.0172,.0004)),dark));
  N.add(rail(O,'bottom',poly(half.sill),mo),rail(O,'bottom',poly(flip([[0,0],[.026,0],[.026,.012],[.040,.012],[.040,.036],[.036,.040],[0,.040]])),mi));
  N.add(rail({...O,y0:.0},'bottom',poly([[.026,.0175],[.036,.0188],[.0385,.021],[.036,.0232],[.026,.0245]]),steel));
  /* first = the end the panels fold to. A set that folds the other way is the same set in a mirror. */
  const add=(m,right,main)=>{const g=new T.Group();g.scale.x=right?-1:1;g.position.x=right?O.x1-F-.004:O.x0+F+.004;N.add(g);const st={g,L:[],m,main,cars:[]};
    for(let i=0;i<m;i++){const l=leafMesh(leafW,H,mo,mi,v);hinge(l,i%2?-1:1,H,i%2?mi:mo);g.add(l);st.L.push(l);plan.push({g:l,x0:.002,x1:leafW-.004,z0:-.033,z1:.033})}
    const last=st.L[m-1];if(main)lever(last,leafW,hw);if(main&&v.traffic){const k=Math.min(.85,leafW*1.02);tag.scale.set(k,k*.3125,1);tag.position.set(leafW/2,H*.74,0);last.add(tag)}if(m>1)pull(st.L[0],leafW-.034,hw,inward?1:-1);if(!main&&m>1)pull(last,leafW-.034,hw,inward?1:-1);
    for(let j=2;j<=m;j+=2){const c=new T.Group();bx(.088,.010,.026,steel,0,.0445,0,c);cyl(.007,.03,steel,0,.05,0,c);g.add(c);st.cars.push(c)}
    stacks.push(st)};
  v.stacks.forEach(q=>add(q.n,q.side==='Right',q.main));
  if(inward)N.scale.z=-1;
  VW={reach:leafW*.95,out:inward?-1:1,yb:0,m:.34};surround(W,H,0,.34,Math.max(1.9,leafW*1.35+.9));
}

/* ================= windows, French doors, sliding doors ================= */
/* a straight bar with the grain running along it */
function bar(x0,x1,y0,y1,z0,z1,mat,g){const w=x1-x0,h=y1-y0,d=z1-z0,m=bx(w,h,d,mat,(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,g),p=m.geometry.attributes.position,u=m.geometry.attributes.uv,up=h>w;
  for(let i=0;i<p.count;i++)u.setXY(i,(up?p.getY(i):p.getX(i))*1.1,((up?p.getX(i):p.getY(i))+p.getZ(i))*7);return m}
/* glass unit in a rectangle, with its spacer and optional Georgian bars */
function pane(g,b,z,v,gr){
  const w=b.x1-b.x0,h=b.y1-b.y0,geo=new T.PlaneGeometry(w+.008,h+.008),uv=geo.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*w*3.2,uv.getY(i)*h*3.2);
  for(const[q,k]of sheets(v)){const m=new T.Mesh(geo,glassMat[k]);m.position.set((b.x0+b.x1)/2,(b.y0+b.y1)/2,z+q);m.renderOrder=3;g.add(m)}
  for(const[a,c]of spacers(v))ring(b,poly(box(-.008,z+a,.009,z+c,.0004)),spacer,g);
  if(gr){const[cols,rows]=gr,t=.011; // columns and rows come from the configurator, the same ones as in the drawing
    const o=v.triple?.0025:0;for(const[a,c,m]of[[.0135+o,.0205+o,v.mo],[-.0205-o,-.0135-o,v.mi]]){for(let i=1;i<cols;i++){const x=b.x0+w*i/cols;bar(x-t,x+t,b.y0,b.y1,z+a,z+c,m,g)}for(let i=1;i<rows;i++){const y=b.y0+h*i/rows;bar(b.x0,b.x1,y-t,y+t,z+a,z+c-.0004,m,g)}}}}
const dims=(alu,door)=>alu?{F:.045,MU:.052,S:door?.080:.056,D:.034}:{F:.058,MU:.070,S:door?.108:.080,D:.035}; // D is half the frame depth
const inset=(b,q)=>({x0:b.x0+q,x1:b.x1-q,y0:b.y0+q,y1:b.y1-q});
/* outer frame of one window */
function frameRing(g,w,h,d,v){const b={x0:0,x1:w,y0:0,y1:h},{F,D}=d;
  ring(b,poly([[0,0],[F-.012,0],[F-.012,.008],[F,.008],[F,D-.006],[F-.006,D],[.002,D],[0,D-.002]]),v.mo,g);
  ring(b,poly([[0,0],[F-.012,0],[F-.012,-.008],[F,-.008],[F,-D+.006],[F-.006,-D],[.002,-D],[0,-D+.002]]),v.mi,g)}
const post=(g,x0,x1,y0,y1,d,v)=>{bar(x0,x1,y0,y1,0,d.D-.0006,v.mo,g);bar(x0,x1,y0,y1,-d.D+.0006,0,v.mi,g)};
function fixedCell(g,b,v,d,gr){ring(b,poly([[0,.0145],[.015,.0145],[.015,.019],[.004,d.D-.008],[0,d.D-.008]]),v.mo,g);ring(b,poly([[0,-.0145],[.015,-.0145],[.015,-.019],[.004,-d.D+.008],[0,-d.D+.008]]),v.mi,g);pane(g,inset(b,.013),0,v,gr)}
/* an opening sash: its lip laps over the frame outside, the rest sits in the opening */
const ZG=.011;
function sashMesh(o,v,d,S,gr){const g=new T.Group(),b=inset(o,-.012),D=d.D;
  ring(b,poly([[0,D+.002],[0,D+.017],[.003,D+.020],[S-.014,D+.020],[S,D+.006],[S,.026],[S-.010,.026],[S-.010,.010],[.016,.010],[.016,D+.002]]),v.mo,g);
  ring(b,poly([[.016,.010],[S-.010,.010],[S-.010,-.004],[S,-.004],[S,-.012],[S-.008,-.020],[.018,-.020],[.016,-.018]]),v.mi,g);
  ring(b,poly(box(S-.003,.0235,S+.003,.0262,.0005)),rubber,g);ring(b,poly(box(S-.003,-.0042,S+.003,-.0015,.0005)),rubber,g);
  ring(b,poly(box(.0125,.012,.0165,D+.001,.0004)),rubber,g);ring(b,poly([[-.0012,D+.0004],[.006,D+.0004],[.006,D+.0021],[-.0012,D+.0021]]),spacer,g);pane(g,inset(b,S-.002),ZG,v,gr);return{g,b}}
/* put a mesh group on a hinge line; returns the group that turns */
function onHinge(parent,g,x,y,z){const p=new T.Group();p.position.set(x,y,z);p.userData.p=[x,y,z];g.position.set(-x,-y,-z);p.add(g);parent.add(p);return p}
/* window handle on the face at z (s = side it stands out to); its lever turns as the window opens */
function winHandle(g,x,y,z,s,mat,flat){const q=new T.Group();q.position.set(x,y,z);const b=new T.Mesh(new T.CapsuleGeometry(.0135,.040,6,20),mat);b.scale.z=.42;b.position.z=s*.003;b.castShadow=true;q.add(b);if(flat)b.rotation.z=Math.PI/2;
  cyl(.0085,.026,mat,0,0,s*.014,q,'z');const l=new T.Group();const c=new T.Mesh(new T.CapsuleGeometry(.0074,.095,6,18),mat);c.scale.z=.8;c.position.set(0,-.050,s*.029);c.castShadow=true;l.add(c);l.rotation.z=flat?Math.PI/2:0;q.add(l);g.add(q);return l}
const markOp=(g,op)=>g.traverse(o=>{if(o.isMesh)o.userData.op=op});
const addOp=(g,set,o={})=>{const op={val:0,tgt:0,sp:.75,set,...o};ops.push(op);if(g)markOp(g,op);return op};
/* one opening casement in the opening o */
/* the handle is always on the room side: that is the front of a set that is turned over to open inwards */
function casement(parent,o,kind,hinge,v,d,gr){const{g,b}=sashMesh(o,v,d,d.S,gr),z=d.D+.020,mat=v.hw,fz=v.inward?z:-.020,fs=v.inward?1:-1;
  if(kind==='top'){const l=winHandle(g,(b.x0+b.x1)/2,b.y0+d.S*.5+.008,fz,fs,mat,true),p=onHinge(parent,g,0,b.y1,z);
    addOp(p,k=>{const a=k*.60;p.rotation.x=-a;p.position.y=b.y1-Math.sin(a)*.05;l.rotation.z=Math.PI/2+Math.min(1,k*6)*Math.PI/2});return}
  const left=hinge==='left',x=left?b.x0:b.x1,hx=left?b.x1-d.S*.5-.008:b.x0+d.S*.5+.008,l=winHandle(g,hx,(b.y0+b.y1)/2,fz,fs,mat),p=onHinge(parent,g,x,0,z);
  addOp(p,k=>{const a=k*1.25;p.rotation.y=left?-a:a;p.position.x=x+(left?1:-1)*Math.sin(a)*.06;l.rotation.z=(left?-1:1)*Math.min(1,k*6)*Math.PI/2})}
/* tilt and turn: built turned over like every inward-opening set, so the room side is +z here */
function tiltTurn(parent,o,hinge,v,d,gr){const{g,b}=sashMesh(o,v,d,d.S,gr),z=d.D+.020,left=hinge==='left',x=left?b.x0:b.x1,l=winHandle(g,left?b.x1-d.S*.5:b.x0+d.S*.5,(b.y0+b.y1)/2,z,1,v.hw);
  const tilt=onHinge(new T.Group(),g,0,b.y0,z),turn=onHinge(parent,tilt.parent,x,0,z);let kt=0,ki=0;const sd=left?-1:1,put=()=>{turn.rotation.y=left?-kt*1.45:kt*1.45;tilt.rotation.x=ki*.17;l.rotation.z=sd*(Math.min(1,kt*6)*Math.PI/2+Math.min(1,ki*5)*Math.PI)};
  const a=addOp(turn,k=>{kt=k;put()}),c=addOp(null,k=>{ki=k;put()},{one:true,sp:.9});a.not=c;c.not=a;return a}
/* door lever, plate and key on both faces; dir = way the lever points */
function doorLever(g,x,y,zo,zi,dir,mat,key){for(const[z,s]of[[zo,1],[zi,-1]]){const pl=new T.Mesh(new T.CapsuleGeometry(.0165,.20,8,24),mat);pl.scale.z=.32;pl.position.set(x,y-.02,z+s*.002);g.add(pl);cyl(.0105,.03,mat,x,y+.045,z+s*.018,g,'z');const lv=new T.Mesh(new T.CapsuleGeometry(.0088,.105,8,20),mat);lv.rotation.z=Math.PI/2;lv.position.set(x+dir*.052,y+.045,z+s*.034);lv.castShadow=true;g.add(lv);
  if(key){cyl(.0095,.012,steel,x,y-.055,z+s*.006,g,'z');bx(.0022,.0085,.013,dark,x,y-.055,z+s*.0065,g)}}}
/* a pair of French doors in the opening o; the main door opens first and closes last */
function pairOfDoors(parent,o,v,d,gr){const mid=(o.x0+o.x1)/2,S=d.S,z=d.D+.020,mk=(left)=>{
    const c={...o,...(left?{x1:mid-.013}:{x0:mid+.013})},{g,b}=sashMesh(c,v,d,S,gr),x=left?b.x0:b.x1,main=(v.main==='Left')===left;
    doorLever(g,left?b.x1-S*.5:b.x0+S*.5,o.y0+Math.min(.98,(o.y1-o.y0)*.5),z,-.020,left?-1:1,v.hw,main);
    if(main){bar(mid-.030,mid+.030,b.y0+.002,b.y1-.002,z-.001,z+.007,v.mo,g);bar(mid-.030,mid+.030,b.y0+.014,b.y1-.014,-.026,-.019,v.mi,g);const k=Math.min(.5,(b.x1-b.x0)*.95);tag.scale.set(k,k*.3125,1);tag.position.set((b.x0+b.x1)/2,o.y0+(o.y1-o.y0)*.76,ZG);g.add(tag)}
    for(const y of[.24,.5,.8])cyl(.010,.11,v.mo,x+(left?-.004:.004),o.y0+(o.y1-o.y0)*y,z-.004,g);
    const p=onHinge(parent,g,x,0,z);return addOp(p,k=>{p.rotation.y=(left?-1:1)*k*1.72},{main,sp:.62})};
  const a=mk(true),b=mk(false),m=a.main?a:b,s=a.main?b:a;m.one=true;m.first=s;s.after=m}
/* a complete framed unit. cols: [{x0,x1 (clear opening),kind,hinge,top}] */
function unit(g,w,h,cols,v,d,tr){frameRing(g,w,h,d,v);const{F,MU}=d,y0=F,y1=h-F;
  cols.forEach((c,i)=>{if(i){post(g,cols[i-1].x1,c.x0,F-.004,h-F+.004,d,v)}
    let t=y1;if(tr&&c.top!==undefined){const yT=y1-tr;post(g,c.x0-.004,c.x1+.004,yT-MU,yT,d,v);t=yT-MU;const parts=c.topN===2?[[c.x0,(c.x0+c.x1-MU)/2],[(c.x0+c.x1+MU)/2,c.x1]]:[[c.x0,c.x1]];if(c.topN===2)post(g,(c.x0+c.x1-MU)/2,(c.x0+c.x1+MU)/2,yT-.004,y1+.004,d,v);
      parts.forEach(([a,b])=>{const o={x0:a,x1:b,y0:yT,y1};c.top?casement(g,o,'top','',v,{...d,S:v.door?dims(v.alu).S:d.S},c.topGr):fixedCell(g,o,v,d,c.topGr)})}
    const o={x0:c.x0,x1:c.x1,y0,y1:t};if(c.kind==='pair')pairOfDoors(g,o,v,d,c.gr);else if(c.kind==='tt')tiltTurn(g,o,c.hinge,v,d,c.gr);else if(c.kind)casement(g,o,c.kind,c.hinge,v,d,c.gr);else fixedCell(g,o,v,d,c.gr)})}
/* clear openings from width shares */
function columns(w,sh,d){const iw=w-2*d.F;let x=d.F;return sh.map((q,i)=>{const a=x+(i?d.MU/2:0);x+=iw*q;return{x0:a,x1:x-(i<sh.length-1?d.MU/2:0)}})}
/* sizes, tracks and travel come from the configurator (slideGeo), the same numbers it quotes the clear opening from */
function slidingDoors(g,W,H,v,d){
  const G=v.geo,F=G.F/1000,S=G.S/1000,n=v.panels,pitch=.052,pw=G.pw/1000,D=(G.tracks*pitch+.034)/2,b={x0:0,x1:W,y0:0,y1:H},zt=t=>D-.017-pitch*(t+.5),L=[],P=[];
  /* a panel with a handle that slides past a panel without one takes it along, as the interlock does on real doors */
  const lay=()=>P.forEach((a,k)=>{if(!a)return;let x=Math.abs(a.go*a.q);const o=P[k+(a.go>0?-1:1)];if(o&&!G.handle[k]&&!G.solo[k]&&o.go*a.go>0)x=Math.max(x,Math.abs(o.go*o.q)-(Math.abs(G.x[k]-G.x[k+(a.go>0?-1:1)])-G.S/2-25)/1000);a.p.position.x=Math.sign(a.go)*x});
  ring(b,poly([[0,0],[F,0],[F,D-.004],[F-.004,D],[.002,D],[0,D-.002]]),v.mo,g);ring(b,poly([[0,0],[F,0],[F,-D+.004],[F-.004,-D],[.002,-D],[0,-D+.002]]),v.mi,g);
  for(let t=0;t<G.tracks;t++)bar(F,W-F,F-.001,F+.007,zt(t)-.003,zt(t)+.003,steel,g);
  for(let k=0;k<n;k++){const p=new T.Group(),x0=G.x[k]/1000,c={x0,x1:x0+pw,y0:F+.004,y1:H-F-.002};
    ring(c,poly([[0,0],[S-.010,0],[S-.010,.0145],[S,.0145],[S,.017],[S-.006,.022],[.002,.022],[0,.020]]),v.mo,p);ring(c,poly([[0,0],[S-.010,0],[S-.010,-.0145],[S,-.0145],[S,-.017],[S-.006,-.022],[.002,-.022],[0,-.020]]),v.mi,p);
    ring(c,poly(box(S-.003,.0125,S+.002,.0147,.0004)),rubber,p);ring(c,poly(box(S-.003,-.0147,S+.002,-.0125,.0004)),rubber,p);pane(p,inset(c,S-.002),0,v);
    p.position.z=zt(G.track[k]);g.add(p);plan.push({g:p,x0,x1:x0+pw,z0:-.022,z1:.022});const go=G.go[k]/1000;if(!go){L.push(null);continue}
    if(G.handle[k]){const hx=go>0?x0+S*.5:x0+pw-S*.5,hy=Math.min(1.02,H*.5);plan.push({g:p,x0:hx-.009,x1:hx+.009,z0:-.055,z1:.055,h:1,of:p});
      for(const s of[1,-1]){for(const y of[-.085,.085])cyl(.007,.026,v.hw,hx,hy+y,s*.034,p,'z');const c2=new T.Mesh(new T.CapsuleGeometry(.0088,.19,8,18),v.hw);c2.position.set(hx,hy,s*.046);c2.castShadow=true;p.add(c2)}}
    P[k]={p,go,q:0};L.push(addOp(p,q=>{P[k].q=q;lay()},{sp:.42,full:G.full[k],solo:G.solo[k]}))}
  /* when every panel slides, some movements need the same space: opening one lets the other go back first */
  if(L.every(Boolean)){if(n===2)L.forEach(o=>{o.grp=L});if(n===3){const m=L[1],aim=()=>{P[1].go=Math.abs(P[1].go)*midDir;m.not=midDir>0?L[2]:L[0];lay()};L[0].not=L[2].not=m;aim();
      /* the middle panel goes to the right the first time, to the left the next time */
      m.mid=true;m.turn=()=>{if(m.val<.001&&m.used)midDir=-midDir;m.used=true;aim()};m.used=midUsed;m.mark=()=>{midUsed=true}}if(n===4)[[0,1],[3,2]].forEach(([a,q])=>{L[a].not=L[q];L[q].not=L[a]})}
  return D}
function sashWindow(g,W,H,v,d){const F=d.F,D=.062,b={x0:0,x1:W,y0:0,y1:H},S=.052,mr=.040;
  ring(b,poly([[0,0],[F,0],[F,D-.004],[F-.004,D],[.002,D],[0,D-.002]]),v.mo,g);ring(b,poly([[0,0],[F,0],[F,-D+.004],[F-.004,-D],[.002,-D],[0,-D+.002]]),v.mi,g);
  const mid=H*(1-v.sash),mk=(y0,y1,z,upper)=>{const p=new T.Group(),c={x0:F+.003,x1:W-F-.003,y0,y1};
    ring(c,poly([[0,0],[S-.010,0],[S-.010,.0145],[S,.0145],[S,.016],[S-.007,.0225],[.002,.0225],[0,.020]]),v.mo,p);ring(c,poly([[0,0],[S-.010,0],[S-.010,-.0145],[S,-.0145],[S,-.016],[S-.007,-.0225],[.002,-.0225],[0,-.020]]),v.mi,p);
    pane(p,{x0:c.x0+S-.002,x1:c.x1-S+.002,y0:c.y0+S-.002+(upper?0:.028),y1:c.y1-S+.002},0,v,upper?v.grids.up:v.grids.low);if(!upper){bar(c.x0+S-.004,c.x1-S+.004,c.y0+S-.004,c.y0+S+.030,.0002,.0218,v.mo,p);bar(c.x0+S-.004,c.x1-S+.004,c.y0+S-.004,c.y0+S+.030,-.0218,-.0002,v.mi,p)}
    p.position.z=z;g.add(p);return{p,c}};
  const up=mk(mid-mr/2-.004,H-F-.002,.026,true),lo=mk(F+.002,mid+mr/2+.004,-.026,false),upBy=H-F-mid-S-.05,downBy=(mid-F-S-.05)*.8;
  for(const x of[up.c.x0+.014,up.c.x1-.014]){const h=new T.Group();bar(-.013,.013,-.034,0,-.018,.018,v.mo,h);const q=cyl(.013,.036,v.mo,0,-.034,0,h,'z');q.scale.y=1;h.position.set(x,up.c.y0+.001,0);up.p.add(h)}
  const cx=W/2,fy=lo.c.y1;{const f=new T.Group();cyl(.013,.010,v.hw,0,.005,0,f);const c=new T.Mesh(new T.CapsuleGeometry(.0065,.042,6,14),v.hw);c.rotation.z=Math.PI/2;c.position.set(.008,.014,0);c.castShadow=true;f.add(c);f.position.set(cx,fy,-.004);lo.p.add(f)}
  for(const x of[W*.28,W*.72]){const c=new T.Mesh(new T.CapsuleGeometry(.006,.055,6,14),v.hw);c.rotation.z=Math.PI/2;c.position.set(x,lo.c.y0+.045,-.040);c.castShadow=true;lo.p.add(c);for(const q of[-.022,.022])cyl(.0045,.016,v.hw,x+q,lo.c.y0+.045,-.030,lo.p,'z')}
  addOp(lo.p,k=>{lo.p.position.y=k*upBy},{sp:.55});addOp(up.p,k=>{up.p.position.y=-k*downBy},{one:true,sp:.55});return D}
/* sill outside and window board inside */
function sills(g,x0,x1,y,D,v){bar(x0-.05,x1+.05,y-.030,y-.001,-D,D+.015,v.mo,g);bar(x0-.05,x1+.05,y-.028,y-.003,D+.010,.165,v.mo,g);bar(x0-.05,x1+.05,y-.026,y-.001,-.185,-D+.002,mBoard,g)}
const mBoard=std(0xfaf9f5,.45);
function bay(v,W,H,yb,d){ // three framed parts; the sides lean back to the wall
  const sp=v.bay.side/1000,a=v.bay.angle,n=v.panels,L=sp/Math.cos(a),dep=sp*Math.tan(a),c=W-2*sp,z0=.075,P=new T.Group();P.position.set(-W/2,yb,z0);N.add(P);
  const at=(x,z,rot,w,cols)=>{const g=new T.Group();g.position.set(x,0,z);g.rotation.y=rot;P.add(g);unit(g,w,H,cols,v,d,v.fan?v.fanH/1000-d.F-d.MU/2:0)};
  /* panel 0 is the left side, the last one the right side, the rest stand in the centre */
  const set=(w,from,m)=>columns(w,Array(m).fill(1/m),d).map((q,i)=>({...q,kind:v.open[from+i],hinge:v.hinge[from+i],gr:v.grids.bay[from+i],...(v.fan?{top:!!v.fan[from+i],topGr:v.grids.top[from+i]}:{})}));
  at(0,0,-a,L,set(L,0,1));at(sp,dep,0,c,set(c,1,n-2));at(W-sp,dep,a,L,set(L,n-1,1));
  for(const x of[sp,W-sp]){cyl(.043,H,v.mo,x,H/2,dep+.004,P);cyl(.040,H-.001,v.mi,x,H/2,dep-.012,P)}
  for(const x of[0,W])bar(x-.03,x+.03,0,H,-.05,.03,v.mo,P);
  const plate=(q,y,h,mat,zb)=>{const k=q/Math.cos(a)*.6,s=new T.Shape([[-q*1.2,zb],[W+q*1.2,zb],[W+q*1.2,q*.2],[W-sp+k,dep+q],[sp-k,dep+q],[-q*1.2,q*.2]].map(p=>new T.Vector2(p[0],-p[1]))),g=new T.ExtrudeGeometry(s,{depth:h,bevelEnabled:false});g.rotateX(-Math.PI/2);const m=new T.Mesh(g,mat);m.position.y=y;m.castShadow=m.receiveShadow=true;P.add(m);return m};
  plate(.085,-.032,.031,v.mo,-.02);plate(.075,H+.001,.050,v.mo,-.02);plate(.05,H+.052,.03,mWall,.03);
  {const q=new T.Shape([[0,-.27],[W,-.27],[W,0],[W-sp,dep],[sp,dep],[0,0]].map(p=>new T.Vector2(p[0],-p[1]))),f=new T.ExtrudeGeometry(q,{depth:.004,bevelEnabled:false});f.rotateX(-Math.PI/2);const m=new T.Mesh(f,mBoard);m.position.y=-.0005;m.receiveShadow=true;P.add(m)}plate(.012,-yb+.0,yb-.034,mBay,0);return dep+z0}
const mBay=(()=>{const t=brick.clone();t.repeat.set(1/.9,1/.9);t.needsUpdate=true;return std(0xffffff,.95,{map:t})})();
function buildOther(v0){
  const W=v0.w/1000,H=v0.h/1000,inward=v0.dir==='Inward',alu=v0.material==='Aluminium',door=v0.product!=='windows',st=v0.style;
  /* sets that open inwards are built turned over, so the two face colours swap */
  const v={...v0,alu,door,inward,mo:paintMat(inward?v0.inn:v0.out),mi:paintMat(inward?v0.out:v0.inn),hw:handleMat(v0.handleName)};
  const d=dims(alu,v0.product==='french'),yb=door?0:.42,m=door?.34:clamp(W*.2,.18,.34);let reach=.9,depth=.0;
  if(st==='Bay Window'&&!door){v.mo=paintMat(v0.out);v.mi=paintMat(v0.inn);depth=bay(v,W,H,yb,d);reach=depth+.45;VW={reach:depth+.35,out:1,yb,m};surround(W,H,yb,m,Math.max(1.15,depth+.65));pose();return}
  const g=new T.Group();g.position.set(-W/2,yb,0);N.add(g);let D=d.D;
  if(v0.product==='sliding'){D=slidingDoors(g,W,H,v,d);reach=.12}
  else if(st==='Sash Window'&&!door){D=sashWindow(g,W,H,v,d);reach=.1}
  else{const dr=v0.doors,parts=dr?[['l',dr.l],['door',dr.door],['r',dr.r]].filter(q=>q[1]):null,cols=columns(W,parts?parts.map(q=>q[1]):v0.pw,d),n=cols.length;
    if(door){let pr=null;cols.forEach((c,i)=>{const k=parts[i][0];c.gr=v0.grids[k];c.kind=k==='door'?'pair':false;if(c.kind)pr=c});reach=(pr.x1-pr.x0)/2;
      if(v0.light){ // window above the doors, right across
        /* it always opens outwards, whatever the doors do: when the doors are turned over, the window is turned back */
        const lh=v0.light.h/1000,sub=new T.Group();sub.position.y=H-lh;const lo=new T.Group();g.add(sub,lo);unit(lo,W,H-lh,cols,v,d);const m2=v0.light.n,q=columns(W,Array(m2).fill(1/m2),d);q.forEach((c,i)=>{c.kind=v0.light.open[i]?'top':false;c.gr=v0.grids.light});
        unit(sub,W,lh,q,{...v,inward:false,mo:paintMat(v0.out),mi:paintMat(v0.inn)},{...d,S:dims(alu).S});if(inward)sub.scale.z=-1}
      else unit(g,W,H,cols,v,d)}
    else{const tt=st==='Tilt & Turn';cols.forEach((c,k)=>{const o=v0.open[k];c.kind=tt?(o?'tt':false):o;c.hinge=v0.hinge[k];c.gr=v0.grids.main[k];if(v0.fan){c.top=!!v0.fan[k];c.topGr=v0.grids.top[k]}});
      reach=Math.max(.25,...cols.map(c=>c.kind===true||c.kind==='tt'?(c.x1-c.x0)*.95:c.kind==='top'?H*.5:.2));unit(g,W,H,cols,v,d,v0.fan?v0.fanH/1000-d.F-d.MU/2:0)}}
  if(inward)N.scale.z=-1;
  const sv=inward?{...v,mo:v.mi,mi:v.mo}:v;if(!door)sills(X,-W/2,W/2,yb,D,sv);else{bar(-W/2-.02,W/2+.02,-.0005,.018,-D-.02,D+.05,dark,X)}
  VW={reach,out:inward?-1:1,yb,m};surround(W,H,yb,m,door?Math.max(1.35,reach+.65):Math.max(.85,reach+.35));pose();
}
/* th: all panels folded 0..1, o: everyday door 0..1 */
const rot=(q,u,n)=>[u*Math.cos(q)-n*Math.sin(q),u*Math.sin(q)+n*Math.cos(q)];
function pose(th=0,o=0){if(!stacks.length){ops.forEach(p=>p.set(soft(p.val)));return}const t2=TH/2,a=th*Math.PI/2*.985;
  stacks.forEach(st=>{let J=[0,t2];const free=st.m%2===1; // an odd panel at the end swings by itself
    st.L.forEach((l,i)=>{const s=i%2?-1:1;let q=i%2?-a:a;
      if(free&&i===st.m-1)q=st.m===1?o*Math.PI*.56:-a+Math.PI*.985*(st.main?o:Math.max(o*0,seg(th,0,.35)*1));
      const r0=rot(q,0,s*t2),P=[J[0]-r0[0],J[1]-r0[1]];l.position.set(P[0],0,P[1]);l.rotation.y=-q;const r1=rot(q,leafW,-s*t2);J=[P[0]+r1[0],P[1]+r1[1]];
      if(i%2&&st.cars[(i-1)/2])st.cars[(i-1)/2].position.set(J[0],0,.021)})})}

/* ---------- movement ---------- */
let openT=0,oneT=0,open=0,one=0,az=-.42,el=.13,azT=null,spinLeft=0,zoom=1,run=false,raf=0,last=0,view='out',W0=0,H0=0,slow=0,frames=0,px=2;
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
function frame(t){raf=0;const dt=Math.min(.06,(t-last)/1000||.016);const raw=t-last;last=t;let busy=false;
  const step=(v,g,s)=>{if(v===g)return v;busy=true;const n=v+Math.sign(g-v)*dt*s;return(g-v)*(g-n)<=0?g:n};
  if(!stacks.length)for(const p of ops){ // each opening part moves on its own; doors that depend on another wait for it
    const wait=(p.tgt>p.val&&((p.after&&p.after.tgt>.01&&p.after.val<.3)||(p.not&&p.not.val>.001)))||(p.tgt<p.val&&p.first&&p.first.val>.25);
    if(wait)busy=true;else p.val=step(p.val,p.tgt,p.sp)}
  else{const oneGoal=Math.max(oneT,openT>.5?1:0);
  /* the everyday door goes first and comes back last */
  const hasOne=stacks.some(s=>s.main&&s.m%2===1);
  if(openT>open&&hasOne&&one<.55)one=step(one,oneGoal,.62);else{if(openT!==open)open=step(open,openT,.30);if(!(openT<open)||open<.02)one=step(one,oneGoal,.62);else busy=true}}
  if(azT!==null){const d=azT-az;if(Math.abs(d)<.004){az=azT;azT=null}else{az+=d*Math.min(1,dt*5);busy=true}}
  if(spinLeft>0){const d=Math.min(spinLeft,dt*1.05);az+=d;spinLeft-=d;busy=true}
  draw();
  if(busy&&raw<400&&++frames>6&&raw>70&&++slow===8&&px>1){px=1;sun.shadow.mapSize.set(1024,1024);sun.shadow.map?.dispose();sun.shadow.map=null;size(true)}
  if(busy)wake()}
function wake(){if(!raf){last=performance.now();raf=requestAnimationFrame(t=>frame(t))}}
const opened=()=>stacks.length?soft(open):ops.reduce((a,p)=>Math.max(a,soft(p.val)),0);
function camSet(aspect){cam.aspect=aspect;const W=spec.w/1000,H=spec.h/1000,{out,yb,m}=VW,k=opened(),bayD=spec.style==='Bay Window'&&spec.product==='windows'?VW.reach-.35:0,reach=mix(Math.max(.2,bayD),Math.max(.25,VW.reach),k),full=yb*.8+H+m*.7;
  const v=Math.tan(cam.fov*Math.PI/360),ca=Math.abs(Math.cos(az)),sa=Math.abs(Math.sin(az)),w=(W+2*m+.10)*ca+(.9+reach)*sa*(yb?.75:1.3),h=full+.24+.25*sa*(yb?.5:1);
  const near=(W/2+.1)*sa+reach*.6*ca;let d=(Math.max(h/2/v,w/2/(v*aspect))+near)*zoom*(yb?.92:1),c=new T.Vector3(0,yb*.2+full/2-(yb?.03:.08),out*reach*.25);
  cam.position.set(Math.sin(az)*Math.cos(el)*d,Math.sin(el)*d,Math.cos(az)*Math.cos(el)*d).add(c);cam.position.y=Math.max(.12,cam.position.y);cam.lookAt(c);
  /* the whole window or door stays in the picture at any size and from any side (unless the customer has zoomed in) */
  if(zoom>=1&&N){S.updateMatrixWorld();FB.setFromObject(N);for(let t=0;t<4;t++){cam.updateMatrixWorld();cam.updateProjectionMatrix();const f=fills();if(f<=.97)break;const e=cam.position.clone().sub(c);d*=Math.max(1.02,f/.96);cam.position.copy(e.setLength(d)).add(c);cam.position.y=Math.max(.12,cam.position.y);cam.lookAt(c)}}
  cam.near=Math.max(.05,d*.05);cam.far=d*4+10;cam.updateProjectionMatrix()}
const FB=new T.Box3(),FV=new T.Vector3();
function fills(){let m=0;for(const x of[FB.min.x,FB.max.x])for(const y of[FB.min.y,FB.max.y])for(const z of[FB.min.z,FB.max.z]){FV.set(x,y,z).project(cam);m=Math.max(m,Math.abs(FV.x),Math.abs(FV.y))}return m}
function draw(){if(!spec||!W0)return;pose(soft(open),soft(one));camSet(W0/H0);R.render(S,cam);
  if(azT===null&&spinLeft<=0){const c=Math.cos(az),s=c<-.06?'in':c>.06?'out':view;if(s!==view){view=s;opt.side&&opt.side(s)}}}
function size(force){const w=host.clientWidth,h=host.clientHeight;if(!w||!h||(!force&&w===W0&&h===H0))return;W0=w;H0=h;R.setPixelRatio(Math.min(devicePixelRatio||1,px));R.setSize(w,h,false);draw()}
new ResizeObserver(()=>size()).observe(host);
/* turning by hand, keyboard and pinch */
const pt=new Map();let pd=0;
let tap=null;const ray=new T.Raycaster();
canvas.addEventListener('pointerdown',e=>{tap=pt.size?null:[e.clientX,e.clientY,performance.now()];if(pt.size===0||e.pointerType==='touch'){try{canvas.setPointerCapture(e.pointerId)}catch(_){}pt.set(e.pointerId,[e.clientX,e.clientY]);spinLeft=0;azT=null}});
canvas.addEventListener('pointermove',e=>{const o=pt.get(e.pointerId);if(!o)return;const dx=e.clientX-o[0],dy=e.clientY-o[1];pt.set(e.pointerId,[e.clientX,e.clientY]);
  if(pt.size===2){const[a,b]=[...pt.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(pd)zoom=clamp(zoom*pd/d,.45,1.3);pd=d}else{az-=dx*.0075;if(e.pointerType!=='touch')el=clamp(el+dy*.004,-.03,.75)}wake()});
for(const n of['pointerup','pointercancel'])canvas.addEventListener(n,e=>{pt.delete(e.pointerId);pd=0;if(n==='pointerup'&&tap&&Math.hypot(e.clientX-tap[0],e.clientY-tap[1])<7&&performance.now()-tap[2]<450)tapAt(e);tap=null});
function tapAt(e){const q=canvas.getBoundingClientRect();ray.setFromCamera(new T.Vector2((e.clientX-q.left)/q.width*2-1,1-(e.clientY-q.top)/q.height*2),cam);
  const hit=ray.intersectObjects([N,X],true).find(h=>!h.object.isSprite);if(!hit)return;
  if(stacks.length){let o=hit.object,lf=null;while(o&&!lf){if(stacks.some(s=>s.L.includes(o)))lf=o;o=o.parent}if(!lf)return;const main=stacks.find(s=>s.main);if(openT<.5&&main.m%2===1&&main.L[main.m-1]===lf)api.toggleOne();else api.toggle()}
  else{const p=hit.object.userData.op;if(!p)return;const on=p.tgt>.01||(p.not&&p.not.one&&p.not.tgt>.01);if(on){p.tgt=0;if(p.not&&p.not.one)p.not.tgt=0;if(p.first)p.first.tgt=0}else{if(p.mid){p.turn();p.mark()}p.tgt=1;if(p.grp)p.grp.forEach(o=>{if(o!==p)o.tgt=0});if(p.not)p.not.tgt=0;if(p.after)p.after.tgt=1}finish()}
  opt.change&&opt.change()}
const finish=()=>{if(calm)ops.forEach(p=>{p.val=p.tgt});wake()};
canvas.addEventListener('wheel',e=>{if(!e.ctrlKey)return;e.preventDefault();zoom=clamp(zoom*Math.exp(e.deltaY*.004),.45,1.3);wake()},{passive:false});
host.addEventListener('keydown',e=>{const k={ArrowLeft:-.2,ArrowRight:.2}[e.key];if(k){e.preventDefault();azT=(azT??az)+k;wake()}});
canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();opt.lost&&opt.lost()});
const nearest=a=>{const base=view==='in'?Math.PI+a:a;return base+Math.round((az-base)/(2*Math.PI))*2*Math.PI};
const V3=new T.Vector3();
const api={
  /* set single movements by hand (tests only) */
  mid(d){midDir=d;const m=ops.find(p=>p.mid);m.used=false;m.val=0;m.turn()},
  put(a){ops.forEach((p,i)=>{p.val=p.tgt=a[i]||0});draw()},count:()=>ops.length,
  measure(){pose(soft(open),soft(one));S.updateMatrixWorld(true);camSet(W0/H0||1.12);cam.updateMatrixWorld(true);
    const pl=plan.map(q=>[[q.x0,q.z0],[q.x1,q.z0],[q.x1,q.z1],[q.x0,q.z1]].map(([x,z])=>{V3.set(x,1,z).applyMatrix4(q.g.matrixWorld);return[+(V3.x*1000).toFixed(1),+(V3.z*1000).toFixed(1)]}));
    let m=0;const bb=new T.Box3().setFromObject(N);for(const x of[bb.min.x,bb.max.x])for(const y of[bb.min.y,bb.max.y])for(const z of[bb.min.z,bb.max.z]){V3.set(x,y,z).project(cam);m=Math.max(m,Math.abs(V3.x),Math.abs(V3.y))}
    return{plan:pl,handle:plan.map(q=>q.h?plan.findIndex(o=>o.g===q.g&&!o.h):-1),fill:+m.toFixed(3)}},
  /* what is open stays open while only colour, glass, bars or size change; a different layout starts closed */
  update(v){const k=JSON.stringify({...v,view:0,label:0}),sh=JSON.stringify([v.product,v.style,v.panels,v.open,v.hinge,v.fan,v.dir,v.main,v.stacks,v.geo&&v.geo.track,v.geo&&v.geo.handle,v.light&&[v.light.n,v.light.open],v.doors&&[!!v.doors.l,!!v.doors.r],v.bay&&v.bay.angle]),same=sh===shape,was=ops.map(p=>[p.val,p.tgt]),turn=v.view!==view;spec=v;tag.visible=!!v.label;
    if(k!==key){key=k;shape=sh;if(!same){openT=oneT=open=one=0;midDir=1;midUsed=false}build(v);if(same)ops.forEach((p,i)=>{if(was[i]){p.val=was[i][0];p.tgt=was[i][1]}})}if(turn){view=v.view;spinLeft=0;azT=nearest(-.42);if(calm){az=azT;azT=null}}size();draw();wake()},
  stop(){if(raf)cancelAnimationFrame(raf);raf=0},
  hello(){if(calm)return;az=-1.0;azT=-.42;wake()},
  /* everything that opens */
  toggle(){if(stacks.length){openT=openT>.5?0:1;if(openT===0)oneT=0;if(calm){open=openT;one=openT}wake();return}
    const on=api.info().open;ops.forEach(p=>{p.tgt=on||(p.one&&!p.main)||p.solo?0:p.full||1});finish()},
  /* the extra movement: main door, tilt, or the top sash */
  toggleOne(){if(stacks.length){if(openT>.5)return;oneT=oneT>.5?0:1;if(calm)one=oneT;wake();return}
    const md=ops.find(p=>p.mid);if(md){if(md.tgt>.01)md.tgt=0;else{md.turn();md.mark();md.tgt=1;md.not.tgt=0}finish();return}
    const a=ops.filter(p=>p.one),on=a.some(p=>p.tgt>.01);a.forEach(p=>{p.tgt=on?0:1;if(!on&&p.not)p.not.tgt=0;if(on&&p.first)p.first.tgt=0});finish()},
  /* what the buttons should say */
  info(){if(stacks.length)return{can:true,open:openT>.5,one:stacks.some(q=>q.main&&q.m%2===1)?'main':'',oneOn:oneT>.5};
    const rest=ops.filter(p=>!p.one||p.main);const o=ops.filter(p=>p.one),md=ops.find(p=>p.mid);if(md)return{can:true,open:rest.some(p=>!p.solo&&p.tgt>.01),one:'mid',oneOn:md.tgt>.01,next:(md.used?-midDir:midDir)>0?'right':'left'};return{can:ops.length>0,open:o.length&&o[0].main?rest.every(p=>p.tgt>.01):rest.some(p=>p.tgt>.01),one:!o.length?'':o[0].main?'main':spec.style==='Sash Window'?'top':'tilt',oneOn:o.some(p=>p.tgt>.01)}},
  spin(){azT=null;spinLeft=spinLeft>0?0:Math.PI*2;wake()},
  /* picture for the download and the enquiry */
  snapshot(w,h,v){if(v)api.update(v);const a=az,b=open,c=one,e=el,z=zoom,s=new T.Vector2(),p=R.getPixelRatio(),keep=ops.map(q=>q.val);ops.forEach(q=>{q.val=0});R.getSize(s);const tv=tag.visible;tag.visible=false;az=-.42;el=.13;open=one=0;zoom=1;R.setPixelRatio(1);R.setSize(w*2,h*2,false);pose(0,0);camSet(w/h);R.render(S,cam);
    const o=document.createElement('canvas');o.width=w*2;o.height=h*2;const x=o.getContext('2d'),g=x.createLinearGradient(0,0,0,h*2);g.addColorStop(0,'#dfe9f3');g.addColorStop(1,'#f4f6f8');x.fillStyle=g;x.fillRect(0,0,w*2,h*2);x.drawImage(canvas,0,0);
    tag.visible=tv;ops.forEach((q,i)=>{q.val=keep[i]});az=a;open=b;one=c;el=e;zoom=z;R.setPixelRatio(p);R.setSize(s.x,s.y,false);draw();return o},
  seek(o,d,a,e){open=openT=o;one=oneT=d;ops.forEach(p=>{if(p.solo){p.val=p.tgt=0;return}p.val=p.tgt=p.one&&!p.main?d:p.main?Math.max(o,d):o*(p.full||1);if(p.one&&!p.main&&o)p.val=p.tgt=0});if(a!==undefined)az=a;if(e!==undefined)el=e;azT=null;spinLeft=0;draw()}
};
return api};