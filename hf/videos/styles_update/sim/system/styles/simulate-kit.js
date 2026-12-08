// simulate-kit.js — the fixed look + physics toolbox of the /simulate style (Viral Styles Launchpad).
// Paste this whole file, unchanged, at the top of the page's <script type="module"> (see styles/simulate.md).
// It gives you: the renderer with the film-lite pass (bloom, halation, grain, vignette, flash, fade), a starfield, planets (texture +
// limb darkening + atmosphere + optional surface decals), glowing / dusty particles, real physics helpers (gravity integrator, ballistic
// ejecta, atmospheric entry, blast radius), the HUD (SIMULATION badge, physics line, live readouts, scale bar, labels, note), captions
// word by word with amber key words, and the engine (?export=1, ?t=, READY). You build the bodies, the shots and render(t).
import * as THREE from 'three';

// ---------- maths ----------
const W = 1080, H = 1920;
const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), ramp = (t, a, b) => cl((t - a) / (b - a)), sm = x => x * x * (3 - 2 * x);
const V = (x, y, z) => new THREE.Vector3(x, y, z);
function mulberry32(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function gauss(R) { return Math.sqrt(-2 * Math.log(R() + 1e-9)) * Math.cos(6.2832 * R()); }
const fmt = (n, d = 0) => n.toLocaleString('en-US', { maximumFractionDigits: d, minimumFractionDigits: d });
const $ = id => document.getElementById(id);

// ---------- physics constants (SI) ----------
const PHYS = { G: 6.674e-11, g0: 9.81, MT_TNT: 4.184e15, // joules per megaton
  JUPITER: { GM: 1.26687e17, R: 7.1492e7, g: 24.79 }, EARTH: { GM: 3.986e14, R: 6.371e6, g: 9.81 }, MOON: { GM: 4.905e12, R: 1.7374e6, g: 1.62 },
  MARS: { GM: 4.283e13, R: 3.3895e6, g: 3.72 }, SUN: { GM: 1.327e20, R: 6.957e8 } };

// ---------- page + HUD (call once, first) ----------
const CSS = `
html,body{margin:0;background:#000;overflow:hidden}#stage{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;font-family:Inter,Arial,sans-serif;transform-origin:0 0}
#stage canvas{position:absolute;inset:0}#ov{position:absolute;inset:0;pointer-events:none}
.sk-cap{position:absolute;left:70px;right:70px;top:210px;text-align:center;color:#fff;font-weight:800;font-size:66px;line-height:1.15;letter-spacing:-1.5px;text-shadow:0 4px 30px rgba(0,0,0,.9)}
.sk-cap b{color:#ffb14a;font-weight:800}
.sk-badge{position:absolute;left:56px;top:70px;font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:3px;color:#e9eef5;display:flex;gap:14px;align-items:center}
.sk-badge i{width:14px;height:14px;border-radius:50%;background:#ff3b30;box-shadow:0 0 12px #ff3b30}
.sk-phys{position:absolute;right:56px;top:72px;font-family:'JetBrains Mono',monospace;font-size:19px;letter-spacing:2px;color:rgba(220,228,240,.6);text-align:right;line-height:1.5}
.sk-hud{position:absolute;left:56px;bottom:150px;font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:1px;color:#e9eef5;line-height:1.55;text-shadow:0 2px 10px #000}
.sk-hud span{color:rgba(220,228,240,.55);display:inline-block;width:150px}.sk-hud em{font-style:normal;color:#ffb14a}
.sk-note{position:absolute;left:56px;bottom:70px;font-family:'JetBrains Mono',monospace;font-size:18px;letter-spacing:2px;color:rgba(220,228,240,.42)}
.sk-bar{position:absolute;height:3px;background:#e9eef5;display:none}.sk-bar::before,.sk-bar::after{content:'';position:absolute;top:-9px;width:3px;height:21px;background:#e9eef5}.sk-bar::before{left:0}.sk-bar::after{right:0}
.sk-barl{position:absolute;font-family:'JetBrains Mono',monospace;font-size:22px;color:#e9eef5;transform:translateX(-50%);white-space:nowrap}
.sk-lab{position:absolute;font-family:'JetBrains Mono',monospace;font-size:21px;letter-spacing:2px;color:#e9eef5;white-space:nowrap;transform:translate(-50%,-50%);text-shadow:0 2px 10px #000}`;
function page() {
  document.head.insertAdjacentHTML('beforeend', `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=JetBrains+Mono:wght@400;700&display=swap"><style>${CSS}</style>`);
  document.body.insertAdjacentHTML('afterbegin', `<div id="stage"><div id="ov"><div class="sk-cap" id="sk-cap"></div><div class="sk-badge"><i></i>SIMULATION</div><div class="sk-phys" id="sk-phys"></div>
  <div class="sk-hud" id="sk-hud"></div><div class="sk-note" id="sk-note"></div><div class="sk-bar" id="sk-bar"></div><div class="sk-barl" id="sk-barl"></div><div class="sk-lab" id="sk-lab1"></div><div class="sk-lab" id="sk-lab2"></div></div></div>`); }
async function fontsReady() { await Promise.race([Promise.all(['800 60px Inter', '400 20px "JetBrains Mono"'].map(f => document.fonts.load(f))), new Promise(r => setTimeout(r, 3000))]); }
// hud.clear() first in render(t); then hud.phys('REAL GRAVITY · N-BODY', '1,521 PARTICLES'), hud.rows([['SPEED', '47.7 km/s', true], ...]),
// hud.note('PARTICLE SIZE EXAGGERATED'), hud.bar(pxWidth, '100 km'), hud.label(1, [x, y], 'IMPACT')
const hud = {
  clear() { $('sk-hud').innerHTML = ''; $('sk-note').textContent = ''; $('sk-bar').style.display = 'none'; $('sk-barl').textContent = ''; $('sk-lab1').textContent = ''; $('sk-lab2').textContent = ''; },
  phys(...lines) { $('sk-phys').innerHTML = lines.join('<br>'); },
  rows(rows) { $('sk-hud').innerHTML = rows.map(([k, v, hot]) => `<span>${k}</span>${hot ? `<em>${v}</em>` : v}`).join('<br>'); },
  note(t) { $('sk-note').textContent = t; },
  bar(px, label, y = 1560) { const b = $('sk-bar'); b.style.display = 'block'; b.style.width = px + 'px'; b.style.left = (540 - px / 2) + 'px'; b.style.top = y + 'px'; const l = $('sk-barl'); l.style.left = '540px'; l.style.top = (y + 18) + 'px'; l.textContent = label; },
  label(n, [x, y], text) { const e = $('sk-lab' + n); e.style.left = x + 'px'; e.style.top = y + 'px'; e.textContent = text; } };

// ---------- renderer + film-lite pass ----------
function simStudio() {
  const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true, logarithmicDepthBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(W, H); renderer.outputColorSpace = THREE.LinearSRGBColorSpace; renderer.toneMapping = THREE.NoToneMapping;
  $('stage').prepend(renderer.domElement);
  const RT = new THREE.WebGLRenderTarget(W, H, { samples: 4, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, type: THREE.HalfFloatType });
  const post = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { tD: { value: RT.texture }, uT: { value: 0 }, uFlash: { value: 0 }, uFade: { value: 0 } },
    vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
    fragmentShader: `uniform sampler2D tD; uniform float uT,uFlash,uFade; varying vec2 vUv; float h2(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
    void main(){ vec2 dc=vUv-.5; float e=dot(dc,dc); vec2 ca=dc*e*.012; vec3 c=vec3(texture(tD,vUv+ca).r,texture(tD,vUv).g,texture(tD,vUv-ca).b);
      vec3 b=vec3(0.); for(int i=0;i<8;i++){ float an=float(i)*.785; vec2 o=vec2(cos(an),sin(an)*.5625); b+=textureLod(tD,vUv+o*.006,3.).rgb*.06+textureLod(tD,vUv+o*.018,4.5).rgb*.05+textureLod(tD,vUv+o*.04,5.5).rgb*.04; }
      c+=max(b-.35,0.)*vec3(1.,.82,.62)*.9; c=c/(1.+c*.35); c=pow(c,vec3(.95)); c=mix(c,vec3(1.,.95,.88),uFlash);
      float v=length(dc*vec2(1.,1.2)); c*=1.-smoothstep(.4,1.,v)*.6; c+=(h2(gl_FragCoord.xy*.71+floor(uT*24.)*13.)-.5)*.045;
      gl_FragColor=vec4(clamp(c*(1.-uFade),0.,1.),1.); }` }));
  const postScene = new THREE.Scene(), postCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); postScene.add(post);
  return { renderer, U: post.material.uniforms,
    draw(scene, cam, t, { flash = 0, fade = 0 } = {}) { const U = post.material.uniforms; U.uT.value = t; U.uFlash.value = flash; U.uFade.value = fade; renderer.setRenderTarget(RT); renderer.render(scene, cam); renderer.setRenderTarget(null); renderer.render(postScene, postCam); } }; }

// ---------- bodies ----------
// starfield(scene, radius, count, seed)
function starfield(scene, R, n = 5000, seed = 3) { const rnd = mulberry32(seed), pos = new Float32Array(n * 3), col = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { const v = V(gauss(rnd), gauss(rnd), gauss(rnd)).normalize().multiplyScalar(R); pos.set([v.x, v.y, v.z], i * 3); const b = .25 + Math.pow(rnd(), 3) * .9, w = rnd(); col.set([b * (w < .3 ? .8 : 1), b, b * (w > .7 ? .8 : 1)], i * 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const p = new THREE.Points(g, new THREE.PointsMaterial({ size: 2.2, sizeAttenuation: false, vertexColors: true, transparent: true, depthWrite: false })); scene.add(p); return p; }
// planet(canvas, radius, { sun: V, atmo: [r,g,b], detail: 1 }) -> group. Paint the canvas yourself (equirectangular, 2:1): bands, oceans, craters.
// detail adds domain-warped fine clouds so close-ups stay sharp. Units are yours (e.g. 1 = 1000 km).
function planet(canvas, R, o = {}) { const g = new THREE.Group(), sun = o.sun || V(.8, .25, .55).normalize(); const tex = new THREE.CanvasTexture(canvas); tex.anisotropy = 8;
  const LDV = `#include <common>
  #include <logdepthbuf_pars_vertex>
  varying vec2 vUv; varying vec3 vN, vV; void main(){ vUv=uv; vec4 wp=modelMatrix*vec4(position,1.); vN=normalize(mat3(modelMatrix)*normal); vV=normalize(cameraPosition-wp.xyz); gl_Position=projectionMatrix*viewMatrix*wp;
  #include <logdepthbuf_vertex>
  }`;
  const m = new THREE.Mesh(new THREE.SphereGeometry(R, 192, 128), new THREE.ShaderMaterial({ uniforms: { map: { value: tex }, uSun: { value: sun }, uDet: { value: o.detail ?? 1 } }, vertexShader: LDV,
    fragmentShader: `#include <common>
    #include <logdepthbuf_pars_fragment>
    uniform sampler2D map; uniform vec3 uSun; uniform float uDet; varying vec2 vUv; varying vec3 vN, vV;
    float hs(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); } float ns(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y); }
    void main(){
    #include <logdepthbuf_fragment>
      vec2 q=vUv*vec2(700.,380.); vec2 w=vec2(ns(q)+ns(q*2.1+3.)*.5, ns(q+7.)+ns(q*2.3+11.)*.5)-.75; vec2 q2=vUv*vec2(2600.,1500.)+w*3.; vec2 w2=vec2(ns(q2),ns(q2+5.))-.5;
      vec2 uv2=vUv+uDet*(w*vec2(.0016,.0009)+w2*vec2(.00035,.0002)); vec3 a=pow(texture2D(map,uv2).rgb,vec3(2.2));
      float d=ns(q2*1.3+w2*2.)*.5+ns(vUv*vec2(7000.,4000.)+w*6.)*.3+ns(vUv*vec2(16000.,9000.))*.2; a*=1.+uDet*(.26*d-.13);
      float ndl=dot(normalize(vN),uSun); float lit=smoothstep(-.08,.35,ndl)*(.25+.75*clamp(ndl,0.,1.)); float mu=max(dot(normalize(vN),normalize(vV)),0.);
      gl_FragColor=vec4(a*lit*pow(mu,.28)*1.25,1.); }` })); g.add(m);
  const ac = o.atmo || [1, .82, .6]; const atm = new THREE.Mesh(new THREE.SphereGeometry(R * 1.018, 96, 64), new THREE.ShaderMaterial({ transparent: true, side: THREE.BackSide, blending: THREE.AdditiveBlending, depthWrite: false, uniforms: { uSun: { value: sun }, uC: { value: new THREE.Color(...ac) } }, vertexShader: LDV,
    fragmentShader: `#include <common>
    #include <logdepthbuf_pars_fragment>
    uniform vec3 uSun, uC; varying vec2 vUv; varying vec3 vN, vV; void main(){
    #include <logdepthbuf_fragment>
      float f=pow(1.-abs(dot(vN,vV)),3.); float l=smoothstep(-.2,.5,dot(vN,uSun)); gl_FragColor=vec4(uC*f*l*.9,1.); }` })); g.add(atm);
  g.userData.R = R; g.userData.sun = sun; return g; }
// decals(planet, canvas, reveal?) -> mesh: a transparent shell for scars, craters, storms, burn marks (paint them on a transparent 2:1 canvas;
// draw each round mark with a gradient centred at (0,0) AFTER translate). mesh.material.uniforms.uRev.value reveals marks left -> right (u).
function decals(pl, canvas) { const R = pl.userData.R * 1.0015, tex = new THREE.CanvasTexture(canvas); tex.anisotropy = 8;
  const m = new THREE.Mesh(new THREE.SphereGeometry(R, 192, 128), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { map: { value: tex }, uRev: { value: 1 }, uSun: { value: pl.userData.sun } },
    vertexShader: `#include <common>
    #include <logdepthbuf_pars_vertex>
    varying vec2 vUv; varying vec3 vN; void main(){ vUv=uv; vN=normalize(mat3(modelMatrix)*normal); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
    #include <logdepthbuf_vertex>
    }`, fragmentShader: `#include <common>
    #include <logdepthbuf_pars_fragment>
    uniform sampler2D map; uniform float uRev; uniform vec3 uSun; varying vec2 vUv; varying vec3 vN; void main(){
    #include <logdepthbuf_fragment>
      vec4 c=texture2D(map,vUv); float lit=smoothstep(-.08,.35,dot(vN,uSun)); gl_FragColor=vec4(c.rgb*.6*lit,c.a*(1.-smoothstep(uRev-.004,uRev,vUv.x))); }` }));
  pl.add(m); return m; }
// uvToPos(u, v, R): point on a sphere for texture coords (matches SphereGeometry + CanvasTexture: v = 0 north pole)
const uvToPos = (u, v, R) => { const ph = u * Math.PI * 2, th = v * Math.PI; return V(-R * Math.cos(ph) * Math.sin(th), R * Math.cos(th), R * Math.sin(ph) * Math.sin(th)); };

// ---------- particles ----------
// particles(scene, n, scale, { dust: false, maxPx: 180, onTop: false }) -> Points with attributes position, size, color (write them, set needsUpdate).
// On screen a particle is size*scale/distance px (clamped). glow = additive (hot, light); dust: true = normal blend (smoke, debris, dark scars).
// onTop: true for flashes and fireballs (never clipped by a planet surface).
const PV = `#include <common>
  #include <logdepthbuf_pars_vertex>
  attribute float size; attribute vec3 color; varying vec3 vC; uniform float uScale, uMax; void main(){ vC=color; vec4 mv=modelViewMatrix*vec4(position,1.); gl_PointSize=clamp(size*uScale/-mv.z,1.5,uMax); gl_Position=projectionMatrix*mv;
  #include <logdepthbuf_vertex>
  }`;
const PF = `#include <common>
  #include <logdepthbuf_pars_fragment>
  uniform float uNorm; varying vec3 vC; void main(){
  #include <logdepthbuf_fragment>
  vec2 q=gl_PointCoord-.5; float d=length(q)*2.; float a=exp(-d*d*4.)+exp(-d*14.)*1.5; if(d>1.) discard; gl_FragColor = uNorm>.5 ? vec4(vC, clamp(a*.38,0.,1.)) : vec4(vC*a,1.); }`;
function particles(scene, n, scale, o = {}) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); g.setAttribute('size', new THREE.BufferAttribute(new Float32Array(n), 1)); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(n * 3), 3));
  const p = new THREE.Points(g, new THREE.ShaderMaterial({ uniforms: { uScale: { value: scale }, uNorm: { value: o.dust ? 1 : 0 }, uMax: { value: o.maxPx || 180 } }, vertexShader: PV, fragmentShader: PF, transparent: true, depthWrite: false, depthTest: !o.onTop, blending: o.dust ? THREE.NormalBlending : THREE.AdditiveBlending }));
  p.frustumCulled = false; scene.add(p); p.dirty = () => ['position', 'size', 'color'].forEach(k => g.attributes[k].needsUpdate = true); return p; }

// ---------- physics (SI units inside, convert for display) ----------
// leapfrog(bodies, GM, dt, steps, onStep?) : test particles around ONE central mass at the origin. bodies = [{p:[x,y,z], v:[x,y,z]}] (mutated).
// Kick-drift-kick, energy-stable. For close passes use dt <= 10 s. onStep(stepIndex) to take snapshots.
function leapfrog(bodies, GM, dt, steps, onStep) { const acc = (p, a) => { const r = Math.hypot(p[0], p[1], p[2]), k = -GM / (r * r * r); a[0] = p[0] * k; a[1] = p[1] * k; a[2] = p[2] * k; }; const a = [0, 0, 0];
  for (let s = 0; s < steps; s++) { for (const b of bodies) { acc(b.p, a); for (let i = 0; i < 3; i++) b.v[i] += a[i] * dt / 2; for (let i = 0; i < 3; i++) b.p[i] += b.v[i] * dt; acc(b.p, a); for (let i = 0; i < 3; i++) b.v[i] += a[i] * dt / 2; } if (onStep) onStep(s); } }
// ballistic(v0Up, vSide, g, t) -> {h, x, landed}: a projectile on a flat surface (plumes, ejecta, eruptions). Max height = v0²/2g; range = 2·v0Up·vSide/g.
function ballistic(vu, vs, g, t) { const tl = 2 * vu / g, T = Math.min(t, tl); return { h: Math.max(0, vu * T - .5 * g * T * T), x: vs * T, landed: t >= tl }; }
// entry({ D, rho, v0, angleDeg, h0, hEnd, sigma }) -> samples [{t,h,v,x,m}] : drag + ablation through an exponential atmosphere (Earth, scale height 8 km)
function entry(o) { const A = Math.PI * o.D * o.D / 4, th = (o.angleDeg ?? 45) * Math.PI / 180, sig = o.sigma ?? 1.4e-8; let m = (o.rho ?? 3000) * Math.PI / 6 * o.D ** 3, v = o.v0, h = o.h0 ?? 100000, x = 0, t = 0; const out = [], dt = .01;
  while (h > (o.hEnd ?? 0) && v > 100) { const rho = 1.225 * Math.exp(-h / 8000), drag = .5 * rho * A * v * v; v += (-drag / m + 9.81 * Math.sin(th)) * dt; m -= sig * drag * v * dt; h -= v * Math.sin(th) * dt; x += v * Math.cos(th) * dt; t += dt; if (!out.length || t - out[out.length - 1].t >= .05) out.push({ t, h, v, x, m }); }
  out.push({ t, h, v, x, m }); return out; }
// kinetic energy in megatons of TNT: E = ½mv²
const megatons = (m, v) => .5 * m * v * v / PHYS.MT_TNT;
// sedov(E joules, t seconds, rhoAir=1.225) -> blast front radius in metres (point explosion, early phase)
const sedov = (E, t, rho = 1.225) => 1.03 * Math.pow(E * t * t / rho, .2);
// escape / impact speed at the surface of a body: sqrt(2GM/R)
const escapeSpeed = b => Math.sqrt(2 * b.GM / b.R);

// ---------- captions ----------
// captions(WORDS, SCRIPT, keyWords[]) -> (t) => void : phrases of up to 6 words, each word rises in on its start time; key words (numbers, the
// payoff) in amber. Make the HUD number that matches a spoken number land ON that word (drive the sim clock from the word times).
function captions(WORDS, SCRIPT, keys = []) { const words = SCRIPT.split(/\s+/), K = new Set(keys), el = $('sk-cap'), wt = i => WORDS[i] ? WORDS[i].start : 1e9; const PH = []; let cur = [];
  words.forEach((w, i) => { cur.push(i); if (/[.,?!]$/.test(w) && cur.length >= 2 || cur.length >= 6) { PH.push(cur); cur = []; } }); if (cur.length) PH.push(cur);
  return t => { let ph = null; for (const p of PH) if (t >= wt(p[0]) - .05) ph = p; if (!ph) { el.innerHTML = ''; return; }
    el.innerHTML = ph.map(i => { const a = sm(cl((t - wt(i) + .05) / .2)), w = words[i]; return `<span style="display:inline-block;margin:0 .12em;opacity:${a};transform:translateY(${(1 - a) * 16}px)">${K.has(w.replace(/[.,!?]$/, '')) ? '<b>' + w + '</b>' : w}</span>`; }).join(''); }; }
// project a world point to stage pixels
const toScreen = (v, cam) => { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H, p.z]; };

// ---------- engine ----------
async function start(render, duration) {
  window.DURATION = duration; window.renderAt = t => render(Math.min(duration, Math.max(0, t))); window.draw = render;
  const q = new URLSearchParams(location.search), st = $('stage');
  if (!q.has('export')) { const fit = () => { const s = Math.min(innerWidth / W, innerHeight / H); st.style.transform = `translate(${(innerWidth - W * s) / 2}px,${(innerHeight - H * s) / 2}px) scale(${s})`; }; addEventListener('resize', fit); fit(); }
  await fontsReady();
  if (q.has('export') || q.has('t')) render(q.has('t') ? parseFloat(q.get('t')) : 1);
  else { let t0 = performance.now(); const loop = () => { render(((performance.now() - t0) / 1000) % duration); requestAnimationFrame(loop); }; loop(); }
  window.READY = true; document.title = document.title || 'ok'; }
// ---------- end of simulate-kit.js ----------
