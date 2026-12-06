// earth101 shared 3D helpers (three r149 globals + three-extras: EffectComposer, RenderPass, UnrealBloomPass, BokehPass)
const W=1080,H=1920;
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),ramp=(t,a,b)=>cl((t-a)/(b-a)),sm=x=>x*x*(3-2*x);
const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, eout=x=>1-Math.pow(1-x,3), popS=x=>{const c1=1.70158,c3=c1+1,y=x-1;return 1+c3*y*y*y+c1*y*y};
const lerp=(a,b,k)=>a+(b-a)*k;
function mulberry32(a){return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;}}
function off(w,h,d){const c=document.createElement('canvas');c.width=w;c.height=h;d(c.getContext('2d'),w,h);return c;}
function ctex(c,srgb=true){const t=new THREE.CanvasTexture(c);if(srgb)t.encoding=THREE.sRGBEncoding;t.anisotropy=4;return t;}
// value-noise 3D + fbm (deterministic)
const NP=(()=>{const r=mulberry32(1234),p=new Uint8Array(512),a=[];for(let i=0;i<256;i++)a.push(i);for(let i=255;i>0;i--){const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]];}for(let i=0;i<512;i++)p[i]=a[i&255];return p;})();
function hash3(x,y,z){return NP[(NP[(NP[x&255]+y)&255]+z)&255]/255;}
function vnoise(x,y,z){const xi=Math.floor(x),yi=Math.floor(y),zi=Math.floor(z),xf=x-xi,yf=y-yi,zf=z-zi;const u=xf*xf*(3-2*xf),v=yf*yf*(3-2*yf),w=zf*zf*(3-2*zf);
  const L=(a,b,k)=>a+(b-a)*k;
  return L(L(L(hash3(xi,yi,zi),hash3(xi+1,yi,zi),u),L(hash3(xi,yi+1,zi),hash3(xi+1,yi+1,zi),u),v),L(L(hash3(xi,yi,zi+1),hash3(xi+1,yi,zi+1),u),L(hash3(xi,yi+1,zi+1),hash3(xi+1,yi+1,zi+1),u),v),w)*2-1;}
function fbm(x,y,z,o=5){let s=0,a=.5,f=1;for(let i=0;i<o;i++){s+=a*vnoise(x*f,y*f,z*f);a*=.5;f*=2.03;}return s;}
function ridged(x,y,z,o=6){let s=0,a=.5,f=1,w=1;for(let i=0;i<o;i++){let n=1-Math.abs(vnoise(x*f,y*f,z*f));n*=n;n*=w;w=cl(n*1.6);s+=a*n;a*=.5;f*=2.1;}return s;}
// renderer + env + composer
function setup3d(opts={}){
  const stage=document.getElementById('stage');
  const ren=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});ren.setPixelRatio(1);ren.setSize(W,H);
  ren.outputEncoding=THREE.sRGBEncoding;ren.toneMapping=THREE.ACESFilmicToneMapping;ren.toneMappingExposure=opts.exposure||1.0;
  ren.localClippingEnabled=true;if(opts.shadows){ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFSoftShadowMap;}
  stage.prepend(ren.domElement);
  const sc=new THREE.Scene();
  // simple studio environment
  const es=new THREE.Scene();const eg=new THREE.BoxGeometry(1,1,1);
  const room=new THREE.Mesh(new THREE.BoxGeometry(20,10,20),new THREE.MeshBasicMaterial({color:opts.envColor||0x404858,side:THREE.BackSide}));es.add(room);
  for(const [x,y,z,sx,sy,sz,c] of [[0,4.9,0,8,.1,8,0xffffff],[-9.9,2,0,.1,4,8,0xbfd4ff],[9.9,1,0,.1,3,6,0xfff0dd],[0,1,-9.9,6,3,.1,0xffffff]]){const m=new THREE.Mesh(eg,new THREE.MeshBasicMaterial({color:c}));m.position.set(x,y,z);m.scale.set(sx,sy,sz);es.add(m);}
  const pm=new THREE.PMREMGenerator(ren);sc.environment=pm.fromScene(es,0.04).texture;
  const cam=new THREE.PerspectiveCamera(opts.fov||35,W/H,opts.near||0.05,opts.far||5000);
  const comp=new THREE.EffectComposer(ren);comp.addPass(new THREE.RenderPass(sc,cam));
  let bok=null;if(opts.dof){bok=new THREE.BokehPass(sc,cam,{focus:10,aperture:opts.dof,maxblur:0.01});comp.addPass(bok);}
  const bloom=new THREE.UnrealBloomPass(new THREE.Vector2(W,H),opts.bloom??0.45,0.5,opts.bloomT??0.85);comp.addPass(bloom);
  return {stage,ren,sc,cam,comp,bloom,bok};
}
function gradientSky(sc,top,mid,bot,r=2000){
  const m=new THREE.Mesh(new THREE.SphereGeometry(r,48,24),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,
    uniforms:{a:{value:new THREE.Color(top)},b:{value:new THREE.Color(mid)},c:{value:new THREE.Color(bot)}},
    vertexShader:'varying vec3 vP;void main(){vP=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}',
    fragmentShader:'uniform vec3 a,b,c;varying vec3 vP;void main(){float h=vP.y;vec3 col=h>0.0?mix(b,a,pow(clamp(h,0.0,1.0),0.55)):mix(b,c,clamp(-h*4.0,0.0,1.0));gl_FragColor=vec4(col,1.0);}'}));
  m.renderOrder=-10;sc.add(m);return m;}
function starfield(sc,n=2500,r=1800){const g=new THREE.BufferGeometry(),p=[],rr=mulberry32(5);for(let i=0;i<n;i++){const u=rr()*2-1,a=rr()*6.283,s=Math.sqrt(1-u*u);p.push(r*s*Math.cos(a),r*u,r*s*Math.sin(a));}
  g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));const m=new THREE.Points(g,new THREE.PointsMaterial({color:0xffffff,size:2.2,sizeAttenuation:false,transparent:true,opacity:.8,depthWrite:false,fog:false}));sc.add(m);return m;}
function fresnelShell(radius,color,power=2.5,intensity=1.2,side=THREE.BackSide){
  return new THREE.Mesh(new THREE.SphereGeometry(radius,64,32),new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side,
    uniforms:{c:{value:new THREE.Color(color)},p:{value:power},k:{value:intensity}},
    vertexShader:'varying vec3 vN;varying vec3 vV;void main(){vec4 mv=modelViewMatrix*vec4(position,1.0);vN=normalize(normalMatrix*normal);vV=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}',
    fragmentShader:'uniform vec3 c;uniform float p,k;varying vec3 vN;varying vec3 vV;void main(){float f=pow(1.0-abs(dot(vN,vV)),p);gl_FragColor=vec4(c*f*k,f);}'}));}
// overlays
const E=id=>document.getElementById(id);
function showEl(id,a,x,y,s=1){const el=E(id);el.style.opacity=a;if(x!=null){el.style.left=x+'px';el.style.top=y+'px';}el.style.transform=`translate(-50%,-50%) scale(${s})`;}
function capShow(id,a){const el=E(id);el.style.opacity=a;el.style.transform=`translateY(${(1-a)*26}px)`;}
const _tv=new THREE.Vector3();function toScreen(cam,x,y,z){_tv.set(x,y,z).project(cam);return [(_tv.x+1)/2*W,(1-_tv.y)/2*H];}
const OVCSS=`body{margin:0;background:#000;overflow:hidden}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;font-family:"Inter",system-ui,Arial,sans-serif}
canvas{position:absolute;inset:0;display:block}
.cap{position:absolute;left:70px;right:70px;top:205px;text-align:center;color:#fff;font-weight:800;font-size:62px;line-height:1.16;letter-spacing:-1px;opacity:0;text-shadow:0 4px 24px rgba(0,0,0,.85),0 0 60px rgba(0,0,0,.6)}
.hb{background:#ffd23f;color:#141414;padding:0 .2em;border-radius:12px;text-shadow:none}.hb.c{background:#bfe6ff;color:#0d1b2a}
.pill{position:absolute;left:0;top:0;opacity:0;transform:translate(-50%,-50%);background:rgba(6,12,22,.88);border:2.5px solid #9fdcff;border-radius:18px;padding:10px 26px 12px;color:#fff;white-space:nowrap;box-shadow:0 0 26px rgba(120,200,255,.35),0 8px 30px rgba(0,0,0,.5);font-weight:800;font-size:42px;letter-spacing:-.5px;text-align:center}
.pill small{display:block;font-size:27px;font-weight:600;color:#cfe3f2;margin-top:2px}
.pill.w{border-color:#e8eef5;box-shadow:0 0 22px rgba(255,255,255,.22),0 8px 30px rgba(0,0,0,.5)}
.pill.hot{border-color:#ffb547;box-shadow:0 0 30px rgba(255,170,60,.42),0 8px 30px rgba(0,0,0,.5)}
.note{position:absolute;left:0;right:0;top:1790px;text-align:center;font-family:"JetBrains Mono",ui-monospace,monospace;font-size:25px;color:rgba(225,232,242,.8);text-shadow:0 2px 10px rgba(0,0,0,.8)}
.tag{position:absolute;left:50%;transform:translateX(-50%);background:rgba(6,12,22,.85);border:2px solid rgba(255,255,255,.45);border-radius:14px;padding:6px 20px 8px;color:#fff;font-family:"JetBrains Mono",ui-monospace,monospace;font-size:28px;white-space:nowrap}
#svg{position:absolute;inset:0}`;
(function(){const s=document.createElement('style');s.textContent=OVCSS;document.head.appendChild(s);})();
function ready(render,speed=1.22,DUR=6.33){window.DUR=DUR;window.renderAt=t=>render(Math.min(DUR,t*speed));
  (async()=>{await Promise.race([document.fonts.load('800 46px "Inter"'),new Promise(r=>setTimeout(r,1200))]);
   const q=new URLSearchParams(location.search);render(q.has('t')?parseFloat(q.get('t')):4);requestAnimationFrame(()=>{document.title='ok';});})();}
