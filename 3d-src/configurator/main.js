/* Real 3D bi-fold doors for the configurator. Everything is built from the customer's own choices.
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
const sun=new T.DirectionalLight(0xfff3dd,2.1),sun2=new T.DirectionalLight(0xeaf2ff,1.7);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.radius=5;sun.shadow.bias=-.0003;sun.shadow.normalBias=.015;
sun2.position.set(-3,3,-6);S.add(sun,sun.target,sun2,new T.HemisphereLight(0xf2f7ff,0xcdbfa8,.55));
const std=(c,r=.5,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,...o});
const rubber=std(0x15171a,.85),steel=std(0xc6ccd1,.3,{metalness:.9}),dark=std(0x22262a,.6),spacer=std(0x3a3e42,.6);

/* ---------- colours, wood grain, glass ---------- */
const mats={};
function paintMat(v){if(mats[v])return mats[v];const wood=v.startsWith('wood:'),hex=v.replace('wood:','');
  if(!wood)return mats[v]=new T.MeshPhysicalMaterial({color:hex==='#f7f7f5'?0xf4f4f1:hex,roughness:.46,clearcoat:.2,clearcoatRoughness:.5});
  const base=new T.Color(hex),rnd=seeded(77),t=canvasTex(1024,256,(x,w,h)=>{x.fillStyle=hex;x.fillRect(0,0,w,h);for(let i=0;i<230;i++){const y=rnd()*h,a=2+rnd()*7,p=rnd()*6;x.strokeStyle=rnd()>.42?`rgba(38,16,4,${.07+rnd()*.24})`:`rgba(255,214,150,${.05+rnd()*.13})`;x.lineWidth=.6+rnd()*2.4;for(const o of[-h,0,h]){x.beginPath();for(let k=0;k<=w;k+=32)x.lineTo(k,y+o+Math.sin(k/w*Math.PI*2+p)*a);x.stroke()}}});
  t.colorSpace=T.SRGBColorSpace;return mats[v]=new T.MeshPhysicalMaterial({map:t,roughness:.55,clearcoat:.15,clearcoatRoughness:.6})}
const HC={White:[0xf2f2f0,.4,0],Chrome:[0xd5d9dd,.14,1],Black:[0x191b1d,.45,.1],Gold:[0xd2a544,.22,1]},hm={};
const handleMat=n=>hm[n]||(hm[n]=std(HC[n][0],HC[n][1],{metalness:HC[n][2]}));
const bump=canvasTex(512,512,(x,w,h)=>{const rnd=seeded(5);x.fillStyle='#808080';x.fillRect(0,0,w,h);for(let i=0;i<2600;i++){const r=5+rnd()*11,a=rnd()*w,b=rnd()*h,up=rnd()>.45;for(const ox of[-w,0,w])for(const oy of[-h,0,h]){const X=a+ox,Y=b+oy;if(X<-r||X>w+r||Y<-r||Y>h+r)continue;const g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,up?'rgba(255,255,255,.5)':'rgba(0,0,0,.45)');g.addColorStop(1,'rgba(128,128,128,0)');x.fillStyle=g;x.fillRect(X-r,Y-r,2*r,2*r)}}});
const glassMat={
  Clear:new T.MeshPhysicalMaterial({color:0xcfe4ee,roughness:.04,transparent:true,opacity:.17,envMapIntensity:1.5,depthWrite:false,side:T.DoubleSide}),
  Satin:new T.MeshPhysicalMaterial({color:0xeef3f5,roughness:.75,transparent:true,opacity:.72,envMapIntensity:.8,depthWrite:false,side:T.DoubleSide}),
  Stippolyte:new T.MeshPhysicalMaterial({color:0xd9e5ea,roughness:.22,transparent:true,opacity:.58,bumpMap:bump,bumpScale:5,envMapIntensity:1.5,depthWrite:false,side:T.DoubleSide})};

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
let N=null,leaves=[],stacks=[],spec=null,key='',O=null,leafW=1,cars=[];
const F=.055,TH=.07,YB=.052;
const half={ // left half of each profile is the room side, right half the outside
  frame:[[0,0],[.044,0],[.044,.024],[F,.024],[F,.030],[F-.012,.030],[F-.012,.039],[.003,.039],[0,.036]],
  leaf:[[0,0],[.052,0],[.052,.0150],[.062,.0150],[.062,.020],[.052,.029],[.046,.035],[.002,.035],[0,.033]],
  sill:[[0,0],[.026,0],[.026,.028],[.040,.034],[.040,.040],[.030,.046],[.012,.056],[0,.052]]};
const flip=a=>a.map(([d,z])=>[d,-z]).reverse();
function freeGroup(g){g.traverse(o=>{if(o.geometry)o.geometry.dispose()});g.parent?.remove(g)}
function leafMesh(W,H,mo,mi,glass){const g=new T.Group(),b={x0:0,x1:W-.004,y0:YB,y1:H-F-.004},s=.062;
  ring(b,poly(half.leaf),mo,g);ring(b,poly(flip(half.leaf)),mi,g);
  for(const z of[-1,1])ring(b,poly(box(s-.004,z*.014-.0015,s+.0035,z*.014+.0015,.0006)),rubber,g);
  ring(b,poly(box(s-.012,-.010,s+.009,.010,.0004)),spacer,g);
  const w=b.x1-2*s+.01,h=b.y1-b.y0-2*s+.01,geo=new T.PlaneGeometry(w,h),uv=geo.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*w*3.2,uv.getY(i)*h*3.2);
  for(const z of glass==='Clear'?[-.0125,.0125]:[0]){const m=new T.Mesh(geo,glassMat[glass]);m.position.set(b.x1/2,(b.y0+b.y1)/2,z);m.renderOrder=3;g.add(m)}
  bx(.0052,b.y1-b.y0,.016,rubber,W-.002,(b.y0+b.y1)/2,0,g);bx(W-.004,.016,.012,rubber,b.x1/2,YB-.006,0,g);return g}
/* lever handle and lock on both faces */
function lever(g,W,mat){const x=W-.036,y=1.0;for(const s of[1,-1]){const z=s*.036,pl=new T.Mesh(new T.CapsuleGeometry(.0165,.20,8,24),mat);pl.scale.z=.32;pl.position.set(x,y-.02,z+s*.002);g.add(pl);
  cyl(.0105,.03,mat,x,y+.045,z+s*.018,g,'z');const lv=new T.Mesh(new T.CapsuleGeometry(.0088,.105,8,20),mat);lv.rotation.z=Math.PI/2;lv.position.set(x-.052,y+.045,z+s*.034);lv.castShadow=true;g.add(lv);
  cyl(.0095,.012,steel,x,y-.055,z+s*.006,g,'z');bx(.0022,.0085,.013,dark,x,y-.055,z+s*.0065,g)}}
function pull(g,x,mat,s){for(const y of[-.055,.055])cyl(.006,.03,mat,x,1.02+y,s*.05,g,'z');const c=new T.Mesh(new T.CapsuleGeometry(.0072,.115,8,18),mat);c.position.set(x,1.02,s*.066);c.castShadow=true;g.add(c)}
function hinge(g,s,H,mat){for(const y of[.28,H/2,H-.30]){cyl(.0085,.11,mat,-.002,y,s*.041,g);for(const q of[-1,1])bx(.034,.09,.006,mat,-.002+q*.018,y,s*.036,g)}}
function build(v){
  tag.removeFromParent();if(N)freeGroup(N);N=new T.Group();S.add(N);const W=v.w/1000,H=v.h/1000,inward=v.dir==='Inward';
  O={x0:-W/2,x1:W/2,y0:0,y1:H};leafW=(W-2*F-.008)/v.panels;
  /* everything is built opening outwards; for doors that open inwards the set is turned over, so the two face colours swap */
  const mo=paintMat(inward?v.inn:v.out),mi=paintMat(inward?v.out:v.inn),hw=handleMat(v.handleName);
  for(const s of['left','right','top']){N.add(rail(O,s,poly(half.frame),mo),rail(O,s,poly(flip(half.frame)),mi));
    N.add(rail(O,s,poly(box(.040,-.0445,F+.0145,-.0365)),mi),rail(O,s,poly(box(F-.002,-.0372,F+.0115,-.0345,.0006)),rubber))}
  ring(O,poly(box(.0435,-.0236,.0458,.0236,.0004)),rubber,N,['left','right','top']);N.add(rail(O,'bottom',poly(box(.0255,-.0118,.0275,.0172,.0004)),dark));
  N.add(rail(O,'bottom',poly(half.sill),mo),rail(O,'bottom',poly(flip([[0,0],[.026,0],[.026,.012],[.040,.012],[.040,.036],[.036,.040],[0,.040]])),mi));
  N.add(rail({...O,y0:.0},'bottom',poly([[.026,.0175],[.036,.0188],[.0385,.021],[.036,.0232],[.026,.0245]]),steel));
  leaves=[];stacks=[];cars=[];
  /* first = the end the panels fold to. A set that folds the other way is the same set in a mirror. */
  const add=(m,right,main)=>{const g=new T.Group();g.scale.x=right?-1:1;g.position.x=right?O.x1-F-.004:O.x0+F+.004;N.add(g);const st={g,L:[],m,main,cars:[]};
    for(let i=0;i<m;i++){const l=leafMesh(leafW,H,mo,mi,v.glass);hinge(l,i%2?-1:1,H,i%2?mi:mo);g.add(l);st.L.push(l)}
    const last=st.L[m-1];if(main){lever(last,leafW,hw);const k=Math.min(.85,leafW*1.02);tag.scale.set(k,k*.3125,1);tag.position.set(leafW/2,H*.74,0);last.add(tag)}if(m>1)pull(st.L[0],leafW-.034,hw,-1);if(!main&&m>1)pull(last,leafW-.034,hw,-1);
    for(let j=2;j<=m;j+=2){const c=new T.Group();bx(.088,.010,.026,steel,0,.0445,0,c);cyl(.007,.03,steel,0,.05,0,c);g.add(c);st.cars.push(c)}
    stacks.push(st)};
  if(v.master){add(v.panels-1,v.master==='Left',false);add(1,v.master==='Right',true)}else add(v.panels,v.fold==='Right',true);
  if(inward)N.scale.z=-1;
  /* a little wall on both sides and above, so the doors stand in an opening */
  const D=.22,m=.34,wl=(w,h,x,y)=>{const o=bx(w,h,D,mWall,x,y,0,N),p=o.geometry.attributes.position,u=o.geometry.attributes.uv,n=o.geometry.attributes.normal;
    for(let i=0;i<p.count;i++)u.setXY(i,((Math.abs(n.getX(i))>.5?p.getZ(i):p.getX(i))+x)/.9,(p.getY(i)+y)/.9);o.material=[mBrick,mBrick,mBrick,mBrick,inward?mWall:mBrick,inward?mBrick:mWall]};wl(m,H+.24,O.x0-m/2-.002,(H+.24)/2);wl(m,H+.24,O.x1+m/2+.002,(H+.24)/2);wl(W+.004,.238,0,H+.121);
  /* ground sized to the doors */
  ground.children.slice().forEach(o=>{o.geometry.dispose();ground.remove(o)});
  const gw=W+2.4,gd=Math.max(1.9,leafW*(v.panels>1?1.35:1)+.9),slab=(mat,z,tw)=>{const g=new T.BoxGeometry(gw,.07,gd),uv=g.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*gw/tw,uv.getY(i)*gd/tw);const o=new T.Mesh(g,mat);o.position.set(0,-.036,z);o.receiveShadow=true;ground.add(o)};
  slab(mPatio,gd/2,1.2);slab(mOak,-gd/2,1.1);
  const r=Math.max(gw,H)*.62;sun.position.set(-r*.75,H+r*1.0,r*1.25);sun.target.position.set(0,H*.3,0);Object.assign(sun.shadow.camera,{left:-r*1.25,right:r*1.25,top:r*1.2,bottom:-r*1.1,near:.2,far:r*5});sun.shadow.camera.updateProjectionMatrix();
  host.setAttribute('aria-label',`3D view: ${v.panels} panel bi-fold doors, ${v.w} by ${v.h} mm. Use the left and right arrow keys to turn.`);
}
/* th: all panels folded 0..1, o: everyday door 0..1 */
const rot=(q,u,n)=>[u*Math.cos(q)-n*Math.sin(q),u*Math.sin(q)+n*Math.cos(q)];
function pose(th,o){const t2=TH/2,a=th*Math.PI/2*.985;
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
  const oneGoal=Math.max(oneT,openT>.5?1:0);
  /* the everyday door goes first and comes back last */
  const hasOne=stacks.some(s=>s.main&&s.m%2===1);
  if(openT>open&&hasOne&&one<.55)one=step(one,oneGoal,.62);else{if(openT!==open)open=step(open,openT,.30);if(!(openT<open)||open<.02)one=step(one,oneGoal,.62);else busy=true}
  if(azT!==null){const d=azT-az;if(Math.abs(d)<.004){az=azT;azT=null}else{az+=d*Math.min(1,dt*5);busy=true}}
  if(spinLeft>0){const d=Math.min(spinLeft,dt*1.05);az+=d;spinLeft-=d;busy=true}
  draw();
  if(busy&&raw<400&&++frames>6&&raw>70&&++slow===8&&px>1){px=1;sun.shadow.mapSize.set(1024,1024);sun.shadow.map?.dispose();sun.shadow.map=null;size(true)}
  if(busy)wake()}
function wake(){if(!raf){last=performance.now();raf=requestAnimationFrame(t=>frame(t))}}
function camSet(aspect){cam.aspect=aspect;const W=O.x1-O.x0,H=O.y1,k=soft(open),reach=mix(.35,leafW*.95,k),out=spec.dir==='Inward'?-1:1;
  const v=Math.tan(cam.fov*Math.PI/360),ca=Math.abs(Math.cos(az)),sa=Math.abs(Math.sin(az)),w=(W+.75)*ca+(1.3+reach)*sa,h=H+.55+.25*sa;
  const near=(W/2+.2)*sa+reach*.6*ca,d=(Math.max(h/2/v,w/2/(v*aspect))+near)*zoom,c=new T.Vector3(0,H/2-.04,out*reach*.25);
  cam.position.set(Math.sin(az)*Math.cos(el)*d,Math.sin(el)*d,Math.cos(az)*Math.cos(el)*d).add(c);cam.position.y=Math.max(.12,cam.position.y);cam.lookAt(c);cam.near=Math.max(.05,d*.05);cam.far=d*4+10;cam.updateProjectionMatrix()}
function draw(){if(!spec||!W0)return;pose(soft(open),soft(one));camSet(W0/H0);R.render(S,cam)}
function size(force){const w=host.clientWidth,h=host.clientHeight;if(!w||!h||(!force&&w===W0&&h===H0))return;W0=w;H0=h;R.setPixelRatio(Math.min(devicePixelRatio||1,px));R.setSize(w,h,false);draw()}
new ResizeObserver(()=>size()).observe(host);
/* turning by hand, keyboard and pinch */
const pt=new Map();let pd=0;
canvas.addEventListener('pointerdown',e=>{if(pt.size===0||e.pointerType==='touch'){try{canvas.setPointerCapture(e.pointerId)}catch(_){}pt.set(e.pointerId,[e.clientX,e.clientY]);spinLeft=0;azT=null}});
canvas.addEventListener('pointermove',e=>{const o=pt.get(e.pointerId);if(!o)return;const dx=e.clientX-o[0],dy=e.clientY-o[1];pt.set(e.pointerId,[e.clientX,e.clientY]);
  if(pt.size===2){const[a,b]=[...pt.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(pd)zoom=clamp(zoom*pd/d,.45,1.3);pd=d}else{az-=dx*.0075;if(e.pointerType!=='touch')el=clamp(el+dy*.004,-.03,.75)}wake()});
for(const n of['pointerup','pointercancel'])canvas.addEventListener(n,e=>{pt.delete(e.pointerId);pd=0});
canvas.addEventListener('wheel',e=>{if(!e.ctrlKey)return;e.preventDefault();zoom=clamp(zoom*Math.exp(e.deltaY*.004),.45,1.3);wake()},{passive:false});
host.addEventListener('keydown',e=>{const k={ArrowLeft:-.2,ArrowRight:.2}[e.key];if(k){e.preventDefault();azT=(azT??az)+k;wake()}});
canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();opt.lost&&opt.lost()});
const nearest=a=>{const base=view==='in'?Math.PI+a:a;return base+Math.round((az-base)/(2*Math.PI))*2*Math.PI};
return{
  update(v){const k=JSON.stringify([v.w,v.h,v.panels,v.master,v.fold,v.dir,v.out,v.inn,v.glass,v.handleName]),turn=v.view!==view;spec=v;tag.visible=!!v.label;if(k!==key){key=k;build(v)}if(turn){view=v.view;spinLeft=0;azT=nearest(-.42);if(calm){az=azT;azT=null}}size();draw();wake()},
  stop(){if(raf)cancelAnimationFrame(raf);raf=0},
  hello(){if(calm)return;az=-1.0;azT=-.42;wake()},
  toggle(){openT=openT>.5?0:1;if(openT===0)oneT=0;if(calm){open=openT;one=openT}wake()},target:()=>openT,
  toggleOne(){if(openT>.5){return}oneT=oneT>.5?0:1;if(calm)one=oneT;wake()},oneTarget:()=>oneT,
  spin(){azT=null;spinLeft=spinLeft>0?0:Math.PI*2;wake()},
  /* picture for the download and the enquiry */
  snapshot(w,h){const a=az,b=open,c=one,e=el,z=zoom,s=new T.Vector2(),p=R.getPixelRatio();R.getSize(s);const tv=tag.visible;tag.visible=false;az=view==='in'?Math.PI-.42:-.42;el=.13;open=one=0;zoom=1;R.setPixelRatio(1);R.setSize(w*2,h*2,false);pose(0,0);camSet(w/h);R.render(S,cam);
    const o=document.createElement('canvas');o.width=w*2;o.height=h*2;const x=o.getContext('2d'),g=x.createLinearGradient(0,0,0,h*2);g.addColorStop(0,'#dfe9f3');g.addColorStop(1,'#f4f6f8');x.fillStyle=g;x.fillRect(0,0,w*2,h*2);x.drawImage(canvas,0,0);
    tag.visible=tv;az=a;open=b;one=c;el=e;zoom=z;R.setPixelRatio(p);R.setSize(s.x,s.y,false);draw();return o},
  seek(o,d,a,e){open=openT=o;one=oneT=d;if(a!==undefined)az=a;if(e!==undefined)el=e;azT=null;spinLeft=0;draw()}
}};
