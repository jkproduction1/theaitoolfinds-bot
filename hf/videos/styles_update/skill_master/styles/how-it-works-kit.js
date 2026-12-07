// how-it-works-kit.js — the fixed look of the /how-it-works style (Viral Styles Launchpad).
// Paste this whole file, unchanged, at the top of the page's <script type="module"> (see styles/how-it-works.md).
// It gives you: the studio, the camera, captions with the selection box, leader labels, a ruler, a big number, a small note,
// field lines, x-ray helpers, easing and the engine (render loop, ?export=1, ?t=, READY). You only build the subject and the shots.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

// ---------- maths ----------
const W = 1080, H = 1920;
const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ramp = (t, a, b) => cl((t - a) / (b - a));
const sm = x => x * x * (3 - 2 * x);
const eio = x => x < .5 ? 16 * x ** 5 : 1 - Math.pow(-2 * x + 2, 5) / 2;          // quint in-out (camera)
const eout = x => 1 - Math.pow(1 - x, 5);                                          // expo-like out (arrivals)
const V = (x, y, z) => new THREE.Vector3(x, y, z);
function mulberry32(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

// ---------- page + overlay (call once, before anything else) ----------
const CSS = `
html,body{margin:0;background:#000;overflow:hidden}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;background:#08090b;font-family:"Inter",system-ui,Arial,sans-serif;transform-origin:0 0}
#stage canvas{position:absolute;inset:0;display:block}
#ov{position:absolute;inset:0;pointer-events:none}#ov svg{position:absolute;inset:0}
.hw-cap{position:absolute;left:80px;right:80px;top:210px;text-align:center;font-weight:600;font-size:60px;line-height:1.22;letter-spacing:-.5px;color:#7d828b}
.hw-cap .w{display:inline-block;margin:0 .13em}.hw-cap .on{color:#fff}
.hw-cap .k{position:relative;color:#fff;padding:0 .14em}
.hw-cap .k::before{content:'';position:absolute;inset:-4px -2px;border:2.5px solid #4b8dff;border-radius:3px}
.hw-cap .k i{position:absolute;width:11px;height:11px;background:#fff;border:2.5px solid #4b8dff;border-radius:50%}
.hw-lab{position:absolute;opacity:0;font-weight:700;font-size:30px;letter-spacing:2px;color:#e8ecf2;white-space:nowrap;text-transform:uppercase}
.hw-big{position:absolute;left:90px;top:400px;opacity:0;color:#fff}.hw-big b{display:block;font-size:96px;font-weight:800;letter-spacing:-2px;line-height:1.05}
.hw-big span{display:block;font-size:40px;font-weight:600;color:#cfd5de}.hw-big i{display:block;font-style:normal;font-size:24px;color:#8a919c;margin-top:8px;font-family:"JetBrains Mono",monospace}
.hw-ruler{position:absolute;opacity:0;height:44px;border:2px solid rgba(230,236,245,.85);border-top:none;background:repeating-linear-gradient(90deg,rgba(230,236,245,.85) 0 2px,transparent 2px 22px);background-size:22px 16px;background-repeat:repeat-x}
.hw-ruler span{position:absolute;left:50%;top:52px;transform:translateX(-50%);font-weight:700;font-size:34px;color:#fff;white-space:nowrap}
.hw-note{position:absolute;left:90px;top:1640px;font-size:24px;color:#7f8692;opacity:0}
.hw-light .hw-cap{color:#a3a8b0}.hw-light .hw-cap .on,.hw-light .hw-cap .k{color:#111!important}.hw-light .hw-big{color:#111}.hw-light .hw-big span{color:#3a3f47}
.hw-light .hw-ruler{border-color:rgba(20,22,26,.85);background-image:repeating-linear-gradient(90deg,rgba(20,22,26,.85) 0 2px,transparent 2px 22px)}.hw-light .hw-ruler span{color:#111}
.hw-light .hw-note{color:#6b717a}.hw-light .hw-lab{color:#16181c!important}`;
function page() {
  document.head.insertAdjacentHTML('beforeend', `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=JetBrains+Mono:wght@400;700&display=swap"><style>${CSS}</style>`);
  document.body.insertAdjacentHTML('beforeend', `<div id="stage"><div id="ov"><svg id="hw-lines" width="1080" height="1920"></svg><div class="hw-cap" id="hw-cap"></div><div class="hw-note" id="hw-note"></div></div></div>`);
  return document.getElementById('stage');
}

// ---------- fonts: await this BEFORE drawing any canvas texture (screens, printed cards, signs) ----------
async function fontsReady() { await Promise.race([Promise.all(['600 60px "Inter"', '800 96px "Inter"', '700 30px "Inter"', '400 24px "JetBrains Mono"', '700 24px "JetBrains Mono"'].map(f => document.fonts.load(f))), new Promise(r => setTimeout(r, 3000))]); }

// ---------- studio: renderer, camera, dark floor, key/rim/fill lights ----------
// mode 'dark' (default) or 'light' (the clean white studio for one "calm" shot). Units: 1 unit = 1 cm for hand-size things,
// 1 unit = 1 m for rooms and buildings; keep the subject 5-15 units big so the lights and floor fit.
function studio(opts = {}) {
  const stage = document.getElementById('stage');
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(W, H); renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0; renderer.localClippingEnabled = true;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  stage.prepend(renderer.domElement);
  const scene = new THREE.Scene();
  scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
  const camera = new THREE.PerspectiveCamera(opts.fov || 26, W / H, 0.1, 3000);
  const bgU = { uA: { value: new THREE.Color() }, uB: { value: new THREE.Color() } };
  const bg = new THREE.Mesh(new THREE.SphereGeometry(1500, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: bgU,
    vertexShader: 'void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: 'uniform vec3 uA,uB;void main(){vec2 p=gl_FragCoord.xy/vec2(1080.,1920.);vec2 q=(p-vec2(.5,.56))*vec2(1.,1.5);float v=1.-smoothstep(0.,.95,length(q));gl_FragColor=vec4(mix(uA,uB,v*v),1.);}' }));
  bg.renderOrder = -10; scene.add(bg);
  const floorM = new THREE.MeshStandardMaterial({ color: '#0b0c0f', roughness: .35, metalness: .2 });
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(800, 800), floorM); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
  const key = new THREE.SpotLight('#fff4e8', 900, 0, .5, .7, 2); key.position.set(-8, 22, 14); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
  key.target.position.set(0, 2, 0); scene.add(key, key.target);
  const rim = new THREE.SpotLight('#9fc8ff', 500, 0, .6, .8, 2); rim.position.set(12, 10, -14); scene.add(rim);
  const hemi = new THREE.HemisphereLight('#c8d4e6', '#050506', .35); scene.add(hemi);
  // scale the light rig to the subject size (s = 1 for a ~10-unit subject; light intensity grows with s², so the look stays the same)
  const s = opts.scale || 1; key.position.multiplyScalar(s); rim.position.multiplyScalar(s); key.intensity *= s * s; rim.intensity *= s * s; key.target.position.multiplyScalar(s);
  function setMode(m) { // 'dark' | 'light'
    if (m === 'light') { bgU.uA.value.set('#d9dbdf'); bgU.uB.value.set('#f6f6f4'); floorM.color.set('#e9e9e6'); floorM.roughness = .6; hemi.intensity = 1.3; renderer.toneMappingExposure = 1.05; }
    else { bgU.uA.value.set('#030405'); bgU.uB.value.set('#101216'); floorM.color.set('#0b0c0f'); floorM.roughness = .35; hemi.intensity = .35; renderer.toneMappingExposure = 1.0; }
    document.getElementById('stage').classList.toggle('hw-light', m === 'light'); mode = m; }
  let mode = 'dark'; setMode(opts.mode || 'dark');
  return { renderer, scene, camera, floor, key, rim, hemi, setMode, get mode() { return mode; } };
}

// ---------- captions: word by word, key word in a selection box ----------
// lines = [{ t0, words: [[text, start, isKey?], ...] }, ...]  (one entry per spoken phrase; start = the word's time in seconds)
function captions(lines) {
  const el = document.getElementById('hw-cap');
  return t => { let c = null; for (const x of lines) if (t >= x.t0) c = x; if (!c) { el.innerHTML = ''; return; }
    el.innerHTML = c.words.map(([w, s, k]) => { const on = t >= s;
      if (k && on) return `<span class="w k">${w}<i style="left:-8px;top:-9px"></i><i style="right:-8px;top:-9px"></i><i style="left:-8px;bottom:-9px"></i><i style="right:-8px;bottom:-9px"></i></span>`;
      return `<span class="w${on ? ' on' : ''}">${w}</span>`; }).join(''); };
}

// ---------- overlay pieces (all driven from render(t)) ----------
function makeLabel(text) { const e = document.createElement('div'); e.className = 'hw-lab'; e.textContent = text; document.getElementById('ov').appendChild(e); return e; }
function makeRuler(text) { const e = document.createElement('div'); e.className = 'hw-ruler'; e.innerHTML = `<span>${text}</span>`; document.getElementById('ov').appendChild(e); return e; }
function makeBig(big, sub, source) { const e = document.createElement('div'); e.className = 'hw-big'; e.innerHTML = `<b>${big}</b><span>${sub}</span><i>${source || ''}</i>`; document.getElementById('ov').appendChild(e); return e; }
function overlay(camera) {
  const tv = new THREE.Vector3(), svg = document.getElementById('hw-lines'); let parts = [];
  const proj = (p) => { tv.copy(p).project(camera); return [(tv.x + 1) / 2 * W, (1 - tv.y) / 2 * H]; };
  return {
    proj,
    begin() { camera.updateMatrixWorld(); parts = []; },
    // a label with a 2.5 px leader to a dot on the exact 3D point; dx/dy = where the text sits relative to the point (px)
    label(el, p3, a, dx, dy, dark) { const [x, y] = proj(p3); el.style.left = (x + dx) + 'px'; el.style.top = (y + dy) + 'px'; el.style.opacity = a; el.style.color = dark ? '#16181c' : '#e8ecf2';
      if (a > .01) { dark = dark ?? document.getElementById('stage').classList.contains('hw-light'); el.style.color = dark ? '#16181c' : '#e8ecf2'; const lx = x + dx + el.offsetWidth / 2, ly = dy < 0 ? y + dy + el.offsetHeight + 6 : y + dy - 6, col = dark ? '22,24,28' : '232,236,242';
        parts.push(`<line x1="${lx}" y1="${ly}" x2="${x}" y2="${y}" stroke="rgba(${col},${a})" stroke-width="2.5"/><circle cx="${x}" cy="${y}" r="6" fill="rgb(${dark ? '22,24,28' : '255,255,255'})" opacity="${a}"/>`); } },
    // a ruler under the span p0 -> p1 (3D points), drawn growing with g (0..1)
    ruler(el, p0, p1, a, g = 1, dy = 40) { const [x0, y0] = proj(p0), [x1] = proj(p1); el.style.left = x0 + 'px'; el.style.top = (y0 + dy) + 'px'; el.style.width = Math.max(10, (x1 - x0) * g) + 'px'; el.style.opacity = a; },
    big(el, a) { el.style.opacity = a; el.style.transform = `translateY(${(1 - a) * 24}px)`; },
    note(text, a, y = 1640) { const n = document.getElementById('hw-note'); n.textContent = text; n.style.opacity = a; n.style.top = y + 'px'; }, // move y up/down so it never sits on the subject
    end() { svg.innerHTML = parts.join(''); } };
}

// ---------- the invisible made visible ----------
// field lines: dipole loops (r = L sin^2 θ) rising out of a coil/magnet at `center`, around the vertical axis.
function fieldLines(parent, center, { loops = [3, 5, 7.5], perRing = 12, color = '#3ff0c8', stretch = 1.25, width = .016, seed = 7, axis = V(0, 1, 0), both = false } = {}) {
  // axis: the direction the field leaves the source (e.g. V(1,0,0) for an antenna in a wall); both: also draw the mirrored half (a bar magnet / strip)
  const rnd = mulberry32(seed), g = new THREE.Group(); g.position.copy(center); g.quaternion.setFromUnitVectors(V(0, 1, 0), axis.clone().normalize()); parent.add(g); const mats = [];
  loops.forEach((L, ring) => { for (let i = 0; i < perRing; i++) { const phi = i / perRing * Math.PI * 2 + ring * .26, pts = [];
    for (let k = 1; k < 90; k++) { const th = k / 90 * Math.PI * .5 + .06, r = L * Math.sin(th) ** 2; pts.push(V(Math.cos(phi) * r * Math.sin(th) * 1.15, r * Math.cos(th) * stretch, Math.sin(phi) * r * Math.sin(th))); }
    const m = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false }); m.userData.ph = rnd(); mats.push(m);
    g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 140, width, 5), m));
    if (both) { const mm = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => V(p.x, -p.y, p.z))), 140, width, 5), m); g.add(mm); } } });
  // set(t, alpha, grow): grow 0..1 lets the field rise out of the source (scale from the centre)
  return { group: g, set(t, a, grow = 1) { const light = document.getElementById('stage').classList.contains('hw-light'); g.scale.setScalar(Math.max(.001, grow)); g.visible = a > .001;
    mats.forEach(m => { m.blending = light ? THREE.NormalBlending : THREE.AdditiveBlending; m.color.set(light ? '#0c9c7f' : color); m.opacity = a * (.5 + .3 * Math.sin(t * 3 + m.userData.ph * 6)); }); } };
}
// flow particles along a curve (air, current, liquid, data): count glowing dots moving at `speed` (curve lengths per second)
function flow(parent, curve, { count = 30, color = '#58d6ff', size = .12 } = {}) {
  const geo = new THREE.SphereGeometry(size, 10, 8), mat = new THREE.MeshBasicMaterial({ color, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false });
  const im = new THREE.InstancedMesh(geo, mat, count); parent.add(im); const m4 = new THREE.Matrix4();
  return { mesh: im, set(t, a, speed = .25) { mat.opacity = a; for (let i = 0; i < count; i++) { const u = (((i / count) + t * speed) % 1 + 1) % 1; m4.makeTranslation(...curve.getPointAt(u).toArray()); im.setMatrixAt(i, m4); } im.instanceMatrix.needsUpdate = true; } };
}
// x-ray a shell: amount 0 = solid, 1 = see-through (keep ~0.35 so printed details stay readable); inner parts use depthTest:false + renderOrder 10
function xray(material, amount, keep = .35) { material.transparent = true; material.opacity = 1 - (1 - keep) * amount; material.depthWrite = amount < .5; }

// ---------- engine ----------
async function start(render, duration) {
  window.DURATION = duration; window.renderAt = t => render(t); window.draw = render;
  const q = new URLSearchParams(location.search), st = document.getElementById('stage');
  if (!q.has('export')) { const fit = () => { const s = Math.min(innerWidth / W, innerHeight / H); st.style.transform = `translate(${(innerWidth - W * s) / 2}px,${(innerHeight - H * s) / 2}px) scale(${s})`; }; addEventListener('resize', fit); fit(); }
  await fontsReady();
  if (q.has('export') || q.has('t')) render(q.has('t') ? parseFloat(q.get('t')) : 0);
  else { let t0 = performance.now(); addEventListener('keydown', e => { if (e.key === 'r' || e.key === 'R') t0 = performance.now(); }); const loop = () => { render(((performance.now() - t0) / 1000) % duration); requestAnimationFrame(loop); }; loop(); }
  window.READY = true; document.title = document.title || 'ok';
}
