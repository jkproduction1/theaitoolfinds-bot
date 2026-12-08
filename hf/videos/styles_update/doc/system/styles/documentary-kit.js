// documentary-kit.js — the fixed look of the /documentary style (Viral Styles Launchpad).
// Paste this whole file, unchanged, at the top of the page's <script type="module"> (see styles/documentary.md).
// It gives you: the cinema camera (smooth paths, hidden parallax cuts), a real lens (focal length, f-stop, focus pulls),
// the film pass (grain, dust, scratches, halation, grade), the painting toolkit (fbm textures, painterly brush pass, people
// with rim light, objects lying on surfaces), night water, fog, light beams, captions, typography and the engine
// (?export=1, ?t=, READY). You only paint the sets and write the shot list.
import * as THREE from 'three';

// ---------- maths ----------
const W = 1080, H = 1920;
const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), ramp = (t, a, b) => cl((t - a) / (b - a)), sm = x => x * x * (3 - 2 * x);
const eout = x => 1 - Math.pow(1 - x, 3), popS = x => { const c1 = 1.70158, c3 = c1 + 1, y = x - 1; return 1 + c3 * y * y * y + c1 * y * y; };
const V = (x, y, z) => new THREE.Vector3(x, y, z);
function mulberry32(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

// ---------- page + overlay (call once, before anything else) ----------
const CSS = `
html,body{margin:0;background:#000;overflow:hidden}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000;transform-origin:0 0}
#stage canvas{position:absolute;inset:0;display:block}
#ov{position:absolute;inset:0;pointer-events:none}
.dk-words{position:absolute;left:70px;right:70px;top:230px;text-align:center;font-family:'EB Garamond',serif;font-style:italic;font-weight:500;font-size:80px;color:#f4efe6;line-height:1.12;text-shadow:0 4px 30px rgba(0,0,0,.95),0 0 4px rgba(0,0,0,.6)}
.dk-words span{display:inline-block;margin:0 .13em}
.dk-yr{position:absolute;left:0;right:0;top:1180px;text-align:center;opacity:0}.dk-yr span{font-family:'DM Serif Display',serif;font-size:250px;color:#f3e9dc;letter-spacing:-4px;text-shadow:0 10px 50px rgba(0,0,0,.8)}
.dk-yr i{position:absolute;left:50%;top:300px;height:16px;background:#d8241b;transform:translateX(-50%);width:0}
.dk-tag{position:absolute;opacity:0;padding:16px 34px 14px;background:#f2cf2e;color:#c8141a;font-family:Inter,Arial,sans-serif;font-weight:900;font-size:54px;letter-spacing:1px;white-space:nowrap;
 clip-path:polygon(0 8%,4% 0,12% 6%,22% 1%,35% 5%,48% 0,60% 6%,72% 1%,85% 5%,96% 0,100% 9%,98% 52%,100% 92%,90% 100%,78% 94%,64% 100%,50% 95%,36% 100%,22% 94%,10% 100%,0 93%,2% 50%);box-shadow:0 8px 20px rgba(0,0,0,.4)}
.dk-band{position:absolute;opacity:0;height:84px;border-radius:42px;background:linear-gradient(180deg,#f4f4f2,#cfcfcb);box-shadow:0 0 0 3px rgba(230,40,40,.95),0 0 40px rgba(230,40,40,.7);display:flex;align-items:center;justify-content:center;overflow:hidden;white-space:nowrap}
.dk-band span{font-family:'EB Garamond',serif;font-style:italic;font-size:44px;color:#2a2a2a}
.dk-big{position:absolute;left:0;right:0;top:1150px;text-align:center;opacity:0;color:#f3e9dc}.dk-big b{display:block;font-family:'DM Serif Display',serif;font-size:230px;line-height:1;font-weight:400;text-shadow:0 10px 50px rgba(0,0,0,.8)}
.dk-big span{display:block;font-family:'EB Garamond',serif;font-style:italic;font-size:64px;text-shadow:0 4px 20px rgba(0,0,0,.9)}
.dk-stamp{position:absolute;left:0;right:0;top:1590px;text-align:center;font-family:"JetBrains Mono",monospace;font-size:38px;letter-spacing:4px;color:rgba(244,236,220,.95);text-shadow:0 2px 12px rgba(0,0,0,.9)}
.dk-note{position:absolute;left:0;right:0;top:1650px;text-align:center;font-family:"JetBrains Mono",monospace;font-size:26px;letter-spacing:3px;color:rgba(230,226,215,.72)}
.dk-lens{display:none;position:absolute;left:56px;bottom:52px;font-family:"JetBrains Mono",monospace;font-size:19px;letter-spacing:2px;color:rgba(240,232,215,.38)}`;
function page() {
  document.head.insertAdjacentHTML('beforeend', `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@1,500&family=DM+Serif+Display&family=JetBrains+Mono:wght@400;700&family=Inter:wght@900&display=swap"><style>${CSS}</style>`);
  document.body.insertAdjacentHTML('afterbegin', `<div id="stage"><div id="ov"><div class="dk-words" id="dk-words"></div><div class="dk-yr" id="dk-yr"><span></span><i></i></div><div class="dk-tag" id="dk-tag"></div>
  <div class="dk-band" id="dk-band"><span></span></div><div class="dk-big" id="dk-big"><b></b><span></span></div><div class="dk-stamp" id="dk-stamp"></div><div class="dk-note" id="dk-note"></div><div class="dk-lens" id="dk-lens"></div></div></div>`);
}
async function fontsReady() { await Promise.race([Promise.all(["italic 500 40px 'EB Garamond'", "400 40px 'DM Serif Display'", "400 24px 'JetBrains Mono'", "900 40px 'Inter'"].map(f => document.fonts.load(f))), new Promise(r => setTimeout(r, 3000))]); }

// ---------- painting toolkit (canvas 2D) ----------
function cv(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
function noise2(seed) { const R = mulberry32(seed), N = 256, G = new Float32Array(N * N); for (let i = 0; i < N * N; i++) G[i] = R();
  return (x, y) => { const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi, X0 = xi & 255, X1 = (xi + 1) & 255, Y0 = (yi & 255) * N, Y1 = ((yi + 1) & 255) * N;
    const a = G[Y0 + X0], b = G[Y0 + X1], c = G[Y1 + X0], d = G[Y1 + X1], u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf); return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v; }; }
function fbm(n, x, y, o = 5) { let s = 0, a = .5, f = 1, t = 0; for (let i = 0; i < o; i++) { s += a * n(x * f, y * f); t += a; f *= 2.03; a *= .5; } return s / t; }
// fbmCanvas(w, h, scale, octaves, seed, (v 0..1, x, y) => [r, g, b, a]) — per-pixel painted textures: sky, rock, wood, fog, sand, cloth
function fbmCanvas(w, h, sc, oct, seed, fn) { const [c, g] = cv(w, h), n = noise2(seed), im = g.createImageData(w, h), d = im.data;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const v = fbm(n, x / sc, y / sc, oct), o = fn(v, x, y), i = (y * w + x) * 4; d[i] = o[0]; d[i + 1] = o[1]; d[i + 2] = o[2]; d[i + 3] = o[3]; }
  g.putImageData(im, 0, 0); return c; }
function grainOn(g, w, h, amt, n, seed) { const r = mulberry32(seed); for (let i = 0; i < n; i++) { const v = (r() - .5) * amt; g.fillStyle = v > 0 ? `rgba(255,255,255,${v})` : `rgba(0,0,0,${-v})`; g.fillRect(r() * w, r() * h, 1 + r() * 2, 1 + r() * 2); } }
function radial(g, x, y, r, c0, c1) { const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, c0); gr.addColorStop(1, c1); g.fillStyle = gr; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
function blurCopy(c, px) { if (!px) return c; const [o, g] = cv(c.width, c.height); g.filter = `blur(${px}px)`; g.drawImage(c, 0, 0); g.filter = 'none'; return o; }
// painterize(canvas, { n, len, wid, ang, jit, seed }): the painterly brush pass. Run it on EVERY painted canvas (ang = stroke direction in
// radians, omit for a noise-driven direction; len/wid in px). It re-paints the canvas with short strokes that pick up the colour underneath.
function painterize(c, o = {}) { const w = c.width, h = c.height, g = c.getContext('2d'), d = g.getImageData(0, 0, w, h).data, R = mulberry32(o.seed || 7), n = noise2((o.seed || 7) + 1);
  const N = o.n || Math.round(w * h / 60), L = o.len || 10, Wd = o.wid || 3, J = o.jit ?? .14, base = o.ang ?? null;
  g.save(); g.globalCompositeOperation = 'source-atop'; g.lineCap = 'round';
  for (let i = 0; i < N; i++) { const x = R() * w, y = R() * h, k = ((y | 0) * w + (x | 0)) * 4; if (d[k + 3] < 30) continue; const j = 1 + (R() - .5) * 2 * J;
    const a = base !== null ? base + (n(x / 90, y / 90) - .5) * 1.6 : n(x / 140, y / 140) * 6.28; const l = L * (.5 + R()), dx = Math.cos(a) * l / 2, dy = Math.sin(a) * l / 2;
    g.strokeStyle = `rgba(${cl(d[k] * j, 0, 255) | 0},${cl(d[k + 1] * j, 0, 255) | 0},${cl(d[k + 2] * j, 0, 255) | 0},${.3 + R() * .55})`; g.lineWidth = Wd * (.5 + R()); g.beginPath(); g.moveTo(x - dx, y - dy); g.lineTo(x + dx, y + dy); g.stroke(); }
  g.restore(); return c; }
// rimEdge(g, path, 'r,g,b', side ±1): light on the lit side of a shape only (the shape minus itself shifted away from the light). Never outline a whole shape.
function rimEdge(g, path, col, side, wid = 10, blur = 18) { const w = g.canvas.width, h = g.canvas.height, [tc, tg] = cv(w, h); tg.fillStyle = `rgba(${col},.75)`; tg.fill(path); tg.globalCompositeOperation = 'destination-out'; tg.fillStyle = '#000'; tg.translate(-side * wid * 1.4, wid * .5); tg.fill(path);
  const b = blurCopy(tc, blur * .35); g.save(); g.clip(path); g.globalCompositeOperation = 'lighter'; g.drawImage(b, 0, 0); g.restore(); }
// figure(g, cx, waistY, s, opts): a painted person from behind / 3/4 (s = waist-to-crown px). Real anatomy: square shoulders, neck, arms,
// hair, ear, optional cap, one arm raised (arm: {dir ±1, ex, ey, hx, hy} elbow/hand in s units). opts: side (light from ±1), rim 'r,g,b',
// coat, coatD, skin, skinD, hair, collar, cap, back (seen from behind: hair covers the head), wet, light (pale clothes), seed,
// arms: [arm, arm] for both arms raised. Add legs yourself if needed (move them: a walk needs alternating legs, not a glide).
function figure(g, cx, by, s, o) {
  const side = o.side || 1, rim = o.rim || '170,200,235';
  const torso = new Path2D(); torso.moveTo(cx - .33 * s, by + .05 * s); torso.lineTo(cx - .37 * s, by - .45 * s); torso.quadraticCurveTo(cx - .47 * s, by - .62 * s, cx - .45 * s, by - .72 * s); torso.quadraticCurveTo(cx - .36 * s, by - .84 * s, cx - .1 * s, by - .86 * s); torso.lineTo(cx + .1 * s, by - .86 * s);
  torso.quadraticCurveTo(cx + .36 * s, by - .84 * s, cx + .45 * s, by - .72 * s); torso.quadraticCurveTo(cx + .47 * s, by - .62 * s, cx + .37 * s, by - .45 * s); torso.lineTo(cx + .33 * s, by + .05 * s); torso.closePath();
  const armH = d => { const p = new Path2D(); p.moveTo(cx + d * .4 * s, by - .74 * s); p.quadraticCurveTo(cx + d * .56 * s, by - .6 * s, cx + d * .52 * s, by - .05 * s); p.lineTo(cx + d * .4 * s, by - .03 * s); p.quadraticCurveTo(cx + d * .42 * s, by - .5 * s, cx + d * .33 * s, by - .6 * s); p.closePath(); return p; };
  const arms = o.arms || (o.arm ? [o.arm] : []); const hangs = [-1, 1].filter(d => !arms.some(a => a.dir === d)).map(armH); hangs.forEach(p => { g.fillStyle = o.coatD || '#07090c'; g.fill(p); });
  const tg = g.createLinearGradient(cx - .6 * s * side, 0, cx + .6 * s * side, 0); tg.addColorStop(0, o.coatD || '#07090c'); tg.addColorStop(1, o.coat || '#243042'); g.fillStyle = tg; g.fill(torso);
  g.save(); g.clip(torso); const R = mulberry32(o.seed || 5); for (let i = 0; i < 18; i++) { g.strokeStyle = `rgba(0,0,0,${(.08 + R() * .14) * (o.light ? .5 : 1)})`; g.lineWidth = 6 + R() * 10; g.filter = 'blur(3px)'; const x = cx + (R() - .5) * 1.1 * s, y = by - .7 * s + R() * .3 * s; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + (R() - .5) * .2 * s, y + .3 * s, x + (R() - .5) * .3 * s, by); g.stroke(); } g.filter = 'none';
  if (o.wet) for (let i = 0; i < 40; i++) { g.strokeStyle = `rgba(${rim},${.05 + R() * .15})`; g.lineWidth = 1 + R() * 2; const x = cx + (R() - .5) * 1.1 * s, y = by - .7 * s + R() * .6 * s; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (R() - .5) * 6, y + .1 * s); g.stroke(); }
  g.restore();
  const col = new Path2D(); col.moveTo(cx - .2 * s, by - .8 * s); col.lineTo(cx - .1 * s, by - .62 * s); col.lineTo(cx, by - .74 * s); col.lineTo(cx + .1 * s, by - .62 * s); col.lineTo(cx + .2 * s, by - .8 * s); col.closePath(); g.fillStyle = o.collar || '#0d1218'; g.fill(col);
  const neck = new Path2D(); neck.rect(cx - .08 * s, by - .9 * s, .16 * s, .14 * s); g.fillStyle = o.skinD || '#3a2820'; g.fill(neck);
  const hx = cx + .03 * s * side, hy = by - 1.03 * s; const head = new Path2D(); head.ellipse(hx, hy, .135 * s, .165 * s, 0, 0, 7);
  const hgd = g.createLinearGradient(hx - .14 * s * side, 0, hx + .14 * s * side, 0); hgd.addColorStop(0, o.skinD || '#2e2019'); hgd.addColorStop(1, o.skin || '#8a6650'); g.fillStyle = hgd; g.fill(head);
  const ear = new Path2D(); ear.ellipse(hx + .125 * s * side, hy + .01 * s, .03 * s, .05 * s, 0, 0, 7); g.fillStyle = o.skin || '#8a6650'; g.fill(ear);
  const hair = new Path2D(); if (o.back) { hair.ellipse(hx - .012 * s * side, hy - .012 * s, .14 * s, .158 * s, 0, 0, 7); } else { hair.ellipse(hx - .01 * s * side, hy - .04 * s, .145 * s, .14 * s, 0, Math.PI * .92, Math.PI * 2.08); hair.lineTo(hx - .14 * s * side, hy + .06 * s); } g.fillStyle = o.hair || '#140d08'; g.fill(hair);
  g.save(); g.clip(hair); for (let i = 0; i < 160; i++) { g.strokeStyle = `rgba(${R() < .5 ? rim : '0,0,0'},${.06 + R() * .14})`; g.lineWidth = 1; const x = hx + (R() - .5) * .3 * s, y = hy - .18 * s + R() * .2 * s; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x - .03 * s, y + .06 * s, x - .02 * s * side, y + .12 * s); g.stroke(); } g.restore();
  if (o.cap) { const cap = new Path2D(); cap.ellipse(hx, hy - .1 * s, .16 * s, .09 * s, 0, Math.PI, 0); cap.lineTo(hx + .16 * s, hy - .07 * s); cap.lineTo(hx - .16 * s, hy - .07 * s); cap.closePath(); g.fillStyle = '#0b0e14'; g.fill(cap);
    const brim = new Path2D(); brim.ellipse(hx + .1 * s * side, hy - .065 * s, .14 * s, .025 * s, 0, 0, 7); g.fill(brim); }
  for (const a of arms) { const arm = new Path2D(); arm.moveTo(cx + .38 * s * a.dir, by - .68 * s); arm.quadraticCurveTo(cx + a.ex * s, by - a.ey * s + .1 * s, cx + a.hx * s, by - a.hy * s); arm.lineTo(cx + a.hx * s, by - a.hy * s + .15 * s); arm.quadraticCurveTo(cx + a.ex * s, by - a.ey * s + .3 * s, cx + .3 * s * a.dir, by - .45 * s); arm.closePath(); g.fillStyle = o.coatD || '#07090c'; g.fill(arm); rimEdge(g, arm, rim, side, 8, 14); }
  hangs.forEach(p => rimEdge(g, p, rim, side, 8, 14)); rimEdge(g, torso, rim, side, 12, 22); rimEdge(g, head, rim, side, 5, 12); rimEdge(g, hair, rim, side, 6, 12);
}

// ---------- lens: every painted plane gets thin-lens depth of field ----------
const LENS = { f: 0, N: 2.8, focus: 10, fov: 38 }; const SENSOR = .036;
const layers = [];
const LV = `varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`;
const LF = `uniform sampler2D map; uniform float uLod, uOp; uniform vec3 uCol; varying vec2 vUv;
  vec4 tap(vec2 o){ return textureLod(map, vUv+o, uLod); }
  void main(){ float r = exp2(uLod)*.0009; vec4 c = tap(vec2(0.))*.4 + (tap(vec2(r,0.))+tap(vec2(-r,0.))+tap(vec2(0.,r))+tap(vec2(0.,-r)))*.15;
    if(c.a<.003) discard; gl_FragColor = vec4(c.rgb*uCol, c.a*uOp); }`;
function texOf(c) { const t = new THREE.CanvasTexture(c); t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; return t; }
// layer(group, canvas, widthInMetres, x, y, z, { order, add, opacity, rx, ry, rz, noDof, depthTest, blur }) -> mesh (mesh.op = opacity, mesh.tint.setScalar(light))
// 1 unit = 1 metre. Upright by default; rx: -Math.PI/2 lays it flat (floor, table, bed, sand). Draw order = `order` (back to front).
function layer(grp, c, w, x, y, z, o = {}) {
  const m = new THREE.ShaderMaterial({ uniforms: { map: { value: texOf(c) }, uLod: { value: 0 }, uOp: { value: o.opacity ?? 1 }, uCol: { value: new THREE.Color(1, 1, 1) } }, vertexShader: LV, fragmentShader: LF,
    transparent: true, depthWrite: false, depthTest: o.depthTest ?? true, side: THREE.DoubleSide, blending: o.add ? THREE.AdditiveBlending : THREE.NormalBlending });
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, w * c.height / c.width), m); mesh.position.set(x, y, z); if (o.ry) mesh.rotation.y = o.ry; if (o.rx) mesh.rotation.x = o.rx; if (o.rz) mesh.rotation.z = o.rz;
  mesh.renderOrder = o.order ?? 0; mesh.userData.texW = c.width; mesh.userData.w = w; mesh.userData.noDof = !!o.noDof; mesh.userData.extra = o.blur || 0; grp.add(mesh); layers.push(mesh);
  Object.defineProperty(mesh, 'op', { get() { return m.uniforms.uOp.value; }, set(v) { m.uniforms.uOp.value = v; } }); Object.defineProperty(mesh, 'tint', { get() { return m.uniforms.uCol.value; } }); return mesh; }
// lay(group, canvas, w, x, y, z, rotation): an object lying flat on a surface at height y, with a soft contact shadow under it
function lay(grp, c, w, x, y, z, rot = 0, order = 3) { const sh = blurCopy(c, 10); const sg = sh.getContext('2d'); sg.globalCompositeOperation = 'source-in'; sg.fillStyle = 'rgba(0,0,0,.75)'; sg.fillRect(0, 0, sh.width, sh.height);
  layer(grp, sh, w * 1.04, x + w * .035, y + .0005, z + w * .04, { rx: -Math.PI / 2, rz: rot, order: order - .5 }); return layer(grp, c, w, x, y + .001, z, { rx: -Math.PI / 2, rz: rot, order }); }
const tmpV = new THREE.Vector3(), fwd = new THREE.Vector3(), wp = new THREE.Vector3();
function applyLens(camera) { camera.getWorldDirection(fwd); const f = LENS.f, S1 = Math.max(LENS.focus, f * 1.5), pxPerM = H / SENSOR, tanH = Math.tan(THREE.MathUtils.degToRad(LENS.fov / 2));
  for (const m of layers) { if (!m.visible || (m.parent && !m.parent.visible)) continue; m.getWorldPosition(wp); const S2 = Math.max(.05, tmpV.copy(wp).sub(camera.position).dot(fwd));
    const coc = m.userData.noDof ? 0 : Math.abs(S2 - S1) / S2 * (f * f) / (LENS.N * (S1 - f)) * pxPerM;
    const screenW = m.userData.w / (2 * S2 * tanH * W / H) * W, texPerPx = m.userData.texW / Math.max(1, screenW);
    m.material.uniforms.uLod.value = cl(Math.log2(Math.max(1, (coc * .5 + m.userData.extra) * texPerPx)), 0, 9); } }

// ---------- the studio: render target -> film pass ----------
function docStudio({ fov = 38 } = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(W, H); renderer.outputColorSpace = THREE.LinearSRGBColorSpace; renderer.toneMapping = THREE.NoToneMapping;
  document.getElementById('stage').prepend(renderer.domElement);
  const RT = new THREE.WebGLRenderTarget(W, H, { samples: 4, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter });
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0, 0, 0);
  LENS.fov = fov; LENS.f = (SENSOR / 2) / Math.tan(THREE.MathUtils.degToRad(fov / 2));
  const camera = new THREE.PerspectiveCamera(fov, W / H, .02, 8000); scene.add(camera);
  const post = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ depthTest: false, depthWrite: false,
    uniforms: { tD: { value: RT.texture }, uT: { value: 0 }, uFlash: { value: 0 }, uExpo: { value: 1 }, uSh: { value: new THREE.Color(.015, .045, .075) }, uHi: { value: new THREE.Color(.10, .06, .0) }, uSat: { value: .72 }, uFade: { value: 0 } },
    vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`,
    fragmentShader: `uniform sampler2D tD; uniform float uT,uFlash,uExpo,uSat,uFade; uniform vec3 uSh,uHi; varying vec2 vUv;
    float h1(float n){ return fract(sin(n)*43758.5453); } float h2(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
    void main(){ vec2 uv = vUv + vec2(sin(uT*6.7)*.0007+sin(uT*2.1)*.0004, cos(uT*5.1)*.0009);
      vec2 dc = uv-.5; float e = dot(dc,dc); vec2 ca = dc*e*.018;
      vec3 c = vec3(texture(tD,uv+ca).r, texture(tD,uv).g, texture(tD,uv-ca).b);
      vec3 b1 = textureLod(tD,uv,3.).rgb, b2 = textureLod(tD,uv,5.).rgb, b3 = textureLod(tD,uv,7.).rgb;
      c += (max(b1-.55,0.)*.6 + max(b2-.45,0.)*.9 + max(b3-.35,0.)*1.1)*vec3(1.,.72,.5)*.55;
      c *= uExpo*(1.+.025*sin(uT*41.)+.015*sin(uT*17.3));
      float l = dot(c,vec3(.299,.587,.114)); c = mix(vec3(l),c,uSat); c += uSh*(1.-smoothstep(0.,.5,l)) + uHi*smoothstep(.35,1.,l);
      c = clamp(c,0.,1.); c = mix(c, c*c*(3.-2.*c), .35); c = mix(c, vec3(.025,.022,.02)+c*.96, .5);
      c = mix(c, vec3(1.,.96,.9), uFlash);
      float v = length((vUv-.5)*vec2(1.,1.25)); c *= 1.-smoothstep(.35,.95,v)*.75;
      float fr = floor(uT*24.); float g = h2(gl_FragCoord.xy*.73 + fr*17.1)-.5; float g2 = h2(floor(gl_FragCoord.xy/2.)+fr*3.7)-.5; c += (g*.07+g2*.06)*(.35+.65*(1.-l));
      for(int i=0;i<5;i++){ float s = fr*7.+float(i)*13.; vec2 p = vec2(h1(s),h1(s+1.)); float r = .0012+.004*h1(s+2.); float d = length((vUv-p)*vec2(1.,1.78)); if(h1(s+3.)>.45) c = mix(c, h1(s+4.)>.5?vec3(.9,.88,.82):vec3(0.), (1.-smoothstep(r*.4,r,d))*.55); }
      float sx = h1(floor(uT*8.)*3.1); if(h1(floor(uT*8.)+.5)>.62) c += (1.-smoothstep(0.,.0009,abs(vUv.x-sx)))*.16*(.5+.5*sin(vUv.y*40.+uT*9.));
      float hx = h1(fr*.37+9.); if(hx>.8){ vec2 hp = vec2(h1(fr+20.),h1(fr+21.)); float a = h1(fr+22.)*6.28; vec2 q = (vUv-hp)*vec2(1.,1.78); q = mat2(cos(a),-sin(a),sin(a),cos(a))*q; float hair = abs(q.y - sin(q.x*60.)*.004); c = mix(c,vec3(0.),(1.-smoothstep(0.,.0012,hair))*step(abs(q.x),.05)*.6); }
      c = mix(c, vec3(0.), uFade); gl_FragColor = vec4(clamp(c,0.,1.),1.); }` }));
  const postScene = new THREE.Scene(), postCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); postScene.add(post);
  // parallax wipes, attached to the camera (they hide the cuts): smoke (warm), smokeN (night blue), bars (prison bars / pillars), light (flash)
  const VIS_H = d => 2 * d * Math.tan(THREE.MathUtils.degToRad(fov / 2)), VIS_W = d => VIS_H(d) * W / H;
  const smokeC = (tint, seed) => blurCopy(fbmCanvas(512, 512, 50, 5, seed, (v, x) => { const e = sm(cl(1 - Math.abs(x - 256) / 256 * 1.15)); const a = cl(e * 1.6 * (.55 + v * .8)); return [tint[0] * (.7 + v * .6), tint[1] * (.7 + v * .6), tint[2] * (.7 + v * .6), a * 255]; }), 6);
  const WIPES = { smoke: [], smokeN: [], bars: [] };
  [[1.2, 1.5], [2.6, 1.15], [5, .85]].forEach(([d, sp], i) => { for (const [key, tint] of [['smoke', [92, 74, 56]], ['smokeN', [42, 56, 72]]]) { const m = layer(camera, smokeC(tint, 500 + i + (key === 'smoke' ? 0 : 10)), VIS_W(d) * 3.2, 0, 0, -d, { order: 40 - i, depthTest: false, noDof: true }); m.scale.y = VIS_H(d) * 1.3 / (VIS_W(d) * 3.2); m.visible = false; m.userData.sp = sp; m.userData.d = d; WIPES[key].push(m); } });
  [[.6, 1.7, 1.3], [1.4, 1.25, .5], [2.6, .95, .35], [4.5, .7, .3]].forEach(([d, sp, wf], i) => { const [bc, bg] = cv(256, 1024); const gb = bg.createLinearGradient(0, 0, 256, 0); gb.addColorStop(0, 'rgba(4,5,6,0)'); gb.addColorStop(.12, '#050607'); gb.addColorStop(.45, '#2a2f33'); gb.addColorStop(.6, '#15181a'); gb.addColorStop(.88, '#050607'); gb.addColorStop(1, 'rgba(4,5,6,0)'); bg.fillStyle = gb; bg.fillRect(0, 0, 256, 1024);
    const m = layer(camera, blurCopy(bc, 10 - i * 2), VIS_W(d) * wf, 0, 0, -d, { order: 45 - i, depthTest: false, noDof: true }); m.scale.y = VIS_H(d) * 1.4 / (VIS_W(d) * wf * 4); m.visible = false; m.userData.sp = sp; m.userData.d = d; WIPES.bars.push(m); });
  const sets = {};
  const D = { renderer, scene, camera, post, sets, WIPES, VIS_W, VIS_H,
    set(name) { const g = new THREE.Group(); scene.add(g); sets[name] = g; return g; },
    draw() { renderer.setRenderTarget(RT); renderer.render(scene, camera); renderer.setRenderTarget(null); renderer.render(postScene, postCam); } };
  return D;
}

// ---------- the cinema camera: shot list -> smooth paths, hidden cuts, lens, grade ----------
// SHOTS = [{ set, t, wipe, keys: [[t, [x,y,z], [lookX,lookY,lookZ]], ...], N, focus: [[t, value], ...], auto, ex, warm, water }, ...]
//   set: which painted set is visible. t: start time (cut = word start − 0.12). wipe: how we arrive ('smoke' | 'smokeN' | 'bars' | 'light').
//   keys: camera positions + look targets at times; the path is a smooth Hermite curve that keeps moving past its ends. Start the first key
//   ~0.5 s before t and end the last ~0.5 s after the shot so the camera is already moving through the cut.
//   N: f-stop (1.8 intimate … 5.6 landscape). focus: metres (or, with auto: 1, a multiplier of the distance to the look target) over time → rack focus.
//   wipe: 'none' = a straight cut while the camera keeps moving (use for 1/3 of the cuts so the film breathes).
//   ex: exposure (.9–1.15). warm: 1 for warm interiors/dawn grade. water: 1 adds a swell to the camera (boats, rafts).
function hermite(keys, t, idx) { const n = keys.length; if (n === 1) return V(...keys[0][idx]); const P = i => V(...keys[cl(i, 0, n - 1)][idx]), T = i => keys[cl(i, 0, n - 1)][0];
  const M = i => i <= 0 ? P(1).sub(P(0)).divideScalar(T(1) - T(0)) : i >= n - 1 ? P(n - 1).sub(P(n - 2)).divideScalar(T(n - 1) - T(n - 2)) : P(i + 1).sub(P(i - 1)).divideScalar(T(i + 1) - T(i - 1));
  if (t <= T(0)) return P(0).add(M(0).multiplyScalar(t - T(0))); if (t >= T(n - 1)) return P(n - 1).add(M(n - 1).multiplyScalar(t - T(n - 1)));
  let i = 0; while (t > T(i + 1)) i++; const dt = T(i + 1) - T(i), u = (t - T(i)) / dt, u2 = u * u, u3 = u2 * u;
  return P(i).multiplyScalar(2 * u3 - 3 * u2 + 1).add(M(i).multiplyScalar((u3 - 2 * u2 + u) * dt)).add(P(i + 1).multiplyScalar(-2 * u3 + 3 * u2)).add(M(i + 1).multiplyScalar((u3 - u2) * dt)); }
function keyAt(F, t) { if (F.length === 1 || t <= F[0][0]) return F[0][1]; for (let i = 0; i < F.length - 1; i++) if (t <= F[i + 1][0]) { const u = sm((t - F[i][0]) / (F[i + 1][0] - F[i][0])); return F[i][1] * Math.pow(F[i + 1][1] / F[i][1], u); } return F[F.length - 1][1]; }
function filmCamera(D, SHOTS, DUR) {
  const T0 = SHOTS.map(s => s.t), lensEl = document.getElementById('dk-lens');
  return { shot: t => { let k = 0; for (let i = 0; i < SHOTS.length; i++) if (t >= T0[i]) k = i; return k; },
    update(t) { const k = this.shot(t), S = SHOTS[k], cam = D.camera, U = D.post.material.uniforms;
      for (const key in D.sets) D.sets[key].visible = key === S.set;
      let pos = hermite(S.keys, t, 1), look = hermite(S.keys, t, 2);
      const sway = V(Math.sin(t * .7) * .5 + Math.sin(t * 1.9 + 1) * .2, Math.sin(t * .9 + 2) * .4 + Math.sin(t * 2.3) * .12, 0), sc = pos.distanceTo(look) * .0022;
      pos.add(sway.clone().multiplyScalar(sc)); look.add(sway.clone().multiplyScalar(sc * .4)); if (S.water) pos.y += Math.sin(t * 1.6 + .5) * .16;
      cam.position.copy(pos); cam.lookAt(look); cam.rotation.z += Math.sin(t * .8) * .006 + (S.water ? Math.sin(t * 1.3) * .015 : 0); cam.updateMatrixWorld();
      LENS.N = S.N || 2.8; const fk = S.focus || [[0, 1]]; LENS.focus = S.auto ? pos.distanceTo(look) * keyAt(fk, t) : keyAt(fk, t);
      const mm = Math.round(LENS.f * 1000 * 24 / 36); lensEl.textContent = `${mm}MM  T${LENS.N.toFixed(1)}  ⦿ ${LENS.focus >= 100 ? '∞' : LENS.focus < 1 ? (LENS.focus * 100).toFixed(0) + 'CM' : LENS.focus.toFixed(1) + 'M'}`;
      for (const key in D.WIPES) D.WIPES[key].forEach(m => m.visible = false); let flash = 0, cutBlur = 0;
      for (let i = 1; i < SHOTS.length; i++) { const d = t - T0[i]; if (Math.abs(d) < .24) { const f = (d + .24) / .48, wipe = SHOTS[i].wipe || 'smoke'; if (wipe === 'none') continue; cutBlur = Math.max(cutBlur, 1 - Math.abs(d) / .24);
        if (wipe === 'light') flash = Math.max(flash, Math.pow(1 - Math.abs(d) / .24, 1.6));
        else D.WIPES[wipe].forEach(m => { m.visible = true; m.position.x = (1 - 2 * sm(f)) * D.VIS_W(m.userData.d) * 2.3 * m.userData.sp; m.position.y = Math.sin(f * 3 + m.userData.sp) * D.VIS_H(m.userData.d) * .03; }); } }
      U.uFlash.value = flash * .92; U.uFade.value = sm(ramp(t, DUR - .5, DUR)); U.uExpo.value = S.ex || 1; U.uT.value = t;
      U.uHi.value.setRGB(S.warm ? .12 : .1, S.warm ? .08 : .06, S.warm ? .03 : 0); U.uSh.value.setRGB(S.warm ? .02 : .015, S.warm ? .03 : .045, S.warm ? .04 : .075);
      applyLens(cam); if (cutBlur > 0) layers.forEach(m => { if (!m.userData.noDof && m.parent !== cam) m.material.uniforms.uLod.value += cutBlur * 2.5; });
      return k; } };
}

// ---------- ready-made atmosphere ----------
// nightWater(group, { fog: [r,g,b] 0..1, moonX: 500, moonZ: -2600 }) -> uniforms; call .update(t, camera, beamHits [[x,z],...]) each frame
function nightWater(grp, o = {}) { const U = { uT: { value: 0 }, uL1: { value: new THREE.Vector2(9999, 9999) }, uL2: { value: new THREE.Vector2(9999, 9999) }, uCam: { value: new THREE.Vector3() }, uFogC: { value: new THREE.Color(...(o.fog || [.075, .1, .13])) } };
  const water = new THREE.Mesh(new THREE.PlaneGeometry(12000, 12000), new THREE.ShaderMaterial({ uniforms: U, depthWrite: true,
    vertexShader: 'varying vec3 vP; void main(){ vP=(modelMatrix*vec4(position,1.)).xyz; gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.); }',
    fragmentShader: `uniform float uT; uniform vec2 uL1,uL2; uniform vec3 uCam,uFogC; varying vec3 vP;
    float h(vec2 p){ return sin(p.x*.31+uT*1.0)*.5+sin(p.y*.83+p.x*.12-uT*1.5)*.5+sin(p.x*1.63-p.y*.41+uT*2.2)*.25+sin(p.y*2.9+p.x*.93+uT*2.9)*.15+sin(p.x*5.1+p.y*3.7-uT*3.6)*.07; }
    void main(){ vec2 p=vP.xz; float dist=length(vP.xz-uCam.xz); float sc=max(1.,dist/25.); float s=clamp(h(p/sc)*.34+.5,0.,1.); float s2=clamp(h(p/sc*2.3+7.)*.34+.5,0.,1.);
      vec3 c=mix(vec3(.012,.022,.034),vec3(.05,.075,.10),s);
      float mx=uCam.x+(${(o.moonX ?? 500).toFixed(1)}-uCam.x)*clamp((uCam.z-vP.z)/(uCam.z-(${(o.moonZ ?? -2600).toFixed(1)})),0.,1.); float col=exp(-pow((vP.x-mx)/(6.+dist*.05),2.));
      c+=vec3(.55,.6,.68)*col*pow(s*s2,5.)*1.6;
      vec2 q1=(p-uL1)*vec2(.05,.12), q2=(p-uL2)*vec2(.05,.12); float l=exp(-dot(q1,q1))+exp(-dot(q2,q2)); c+=vec3(.8,.85,.95)*l*(.25+.75*pow(s,3.))*.9;
      float foam=pow(max(0.,sin(p.y*.5/sc+sin(p.x*.07)*2.-uT*1.3)),14.)*(1.-smoothstep(20.,200.,dist))*.18; c+=vec3(.5,.58,.65)*foam;
      float fog=smoothstep(150.,1300.,dist); c=mix(c,uFogC,fog*.85); gl_FragColor=vec4(c,1.); }` }));
  water.rotation.x = -Math.PI / 2; water.renderOrder = 2; grp.add(water);
  return { mesh: water, update(t, cam, hits = []) { U.uT.value = t; U.uCam.value.copy(cam.position); (hits[0] ? U.uL1.value.set(...hits[0]) : U.uL1.value.set(9999, 9999)); (hits[1] ? U.uL2.value.set(...hits[1]) : U.uL2.value.set(9999, 9999)); } }; }
// fogLayer(group, width, x, y, z, { tint [r,g,b] 0..255, opacity, seed, order }) -> mesh (drift it: mesh.position.x = …)
function fogLayer(grp, w, x, y, z, o = {}) { const tint = o.tint || [120, 135, 150];
  const c = fbmCanvas(1024, 256, 60, 5, o.seed || 60, (v, X, Y) => { const e = Math.sin(Math.PI * Y / 256) ** 1.5 * sm(cl(X / 140)) * sm(cl((1024 - X) / 140)); return [tint[0], tint[1], tint[2], cl((v - .38) * 2.2) * e * 255]; });
  return layer(grp, c, w, x, y, z, { order: o.order ?? 5, opacity: o.opacity ?? .5 }); }
// lightBeam(group, origin V, length, { width, opacity, tint 'r,g,b' }) -> { piv, m } : a dusty volumetric beam (searchlight, torch, window shaft); rotate b.piv
function lightBeam(grp, origin, len, o = {}) { const tint = (o.tint || '235,238,255').split(',').map(Number);
  const c = fbmCanvas(256, 1024, 24, 4, o.seed || 70, (v, x, y) => { const u = Math.abs(x - 128) / 128, wv = .03 + (y / 1024) * .97; const a = cl(1 - u / wv) ** 1.5 * (1 - y / 1024 * .75) * (.45 + .55 * v); return [tint[0], tint[1], tint[2], a * 255]; });
  const piv = new THREE.Group(); piv.position.copy(origin); grp.add(piv); const w = o.width || len * .13;
  const m = layer(piv, blurCopy(c, 3), w, 0, -len / 2, 0, { add: true, order: o.order ?? 6, opacity: o.opacity ?? .22, noDof: true }); m.scale.set(1, len / (w * 4), 1); return { piv, m }; }
// spot(group, size, x, y, z, { tint 'r,g,b', opacity, flat }) : a pool of light (torch on a wall, lamp on a table); additive
function spot(grp, size, x, y, z, o = {}) { const [c, g] = cv(256, 256); radial(g, 128, 128, 128, `rgba(${o.tint || '255,236,200'},.9)`, `rgba(${o.tint || '255,236,200'},0)`); return layer(grp, c, size, x, y, z, { add: true, order: o.order ?? 8, opacity: o.opacity ?? .5, rx: o.flat ? -Math.PI / 2 : 0, ry: o.ry || 0 }); }

// ---------- words + typography ----------
// captions(WORDS from words.json, SCRIPT text) -> (t) => void : serif italic, word by word, phrases of max 6 words, split at punctuation
function captions(WORDS, SCRIPT) { const words = SCRIPT.split(/\s+/), el = document.getElementById('dk-words'); const PH = []; let cur = [];
  words.forEach((w, i) => { cur.push(i); if (/[.,?!;:]$/.test(w) || cur.length >= 6) { PH.push(cur); cur = []; } }); if (cur.length) PH.push(cur);
  return t => { let ph = null; for (const p of PH) if (WORDS[p[0]] && t >= WORDS[p[0]].start - .05) ph = p; if (!ph) { el.innerHTML = ''; return; }
    el.innerHTML = ph.map(i => { const a = WORDS[i] ? sm(cl((t - WORDS[i].start + .05) / .25)) : 0; return `<span style="opacity:${a};transform:translateY(${(1 - a) * 14}px);filter:blur(${(1 - a) * 6}px)">${words[i]}</span>`; }).join(''); }; }
// typography: call ov.clear() first in render(t), then only what this shot needs
const ov = {
  clear() { ['dk-yr', 'dk-tag', 'dk-band', 'dk-big'].forEach(i => document.getElementById(i).style.opacity = 0); document.getElementById('dk-stamp').textContent = ''; document.getElementById('dk-note').textContent = ''; },
  year(t, text, tIn, tLine, tOut) { const e = document.getElementById('dk-yr'); e.querySelector('span').textContent = text; e.style.opacity = sm(ramp(t, tIn, tIn + .35)) * (1 - sm(ramp(t, tOut - .3, tOut))); e.querySelector('i').style.width = (360 * eout(ramp(t, tLine, tLine + .5))) + 'px'; },
  tag(t, tAt, text, x = 330, y = 1300, rot = -4) { const a = popS(ramp(t, tAt - .1, tAt + .25)), e = document.getElementById('dk-tag'); e.textContent = text; e.style.left = x + 'px'; e.style.top = y + 'px'; e.style.opacity = cl(a * 2); e.style.transform = `rotate(${rot}deg) scale(${.6 + .4 * a})`; },
  band(t, tAt, text, y = 1480) { const a = sm(ramp(t, tAt, tAt + .3)), e = document.getElementById('dk-band'); e.querySelector('span').textContent = text; e.style.left = (540 - 330 * a) + 'px'; e.style.top = y + 'px'; e.style.width = (660 * a) + 'px'; e.style.opacity = a; e.style.transform = 'rotate(-4deg)'; },
  big(t, tIn, tOut, num, sub) { const a = sm(ramp(t, tIn, tIn + .3)) * (1 - sm(ramp(t, tOut - .2, tOut))), e = document.getElementById('dk-big'); e.querySelector('b').textContent = num; e.querySelector('span').textContent = sub; e.style.opacity = a; e.style.transform = `translateY(${(1 - a) * 30}px)`; },
  stamp(text) { document.getElementById('dk-stamp').textContent = text; },
  note(text) { document.getElementById('dk-note').textContent = text; } };

// ---------- engine ----------
async function start(render, duration) {
  window.DURATION = duration; window.renderAt = t => render(Math.min(duration, Math.max(0, t))); window.draw = render;
  const q = new URLSearchParams(location.search), st = document.getElementById('stage');
  if (!q.has('export')) { const fit = () => { const s = Math.min(innerWidth / W, innerHeight / H); st.style.transform = `translate(${(innerWidth - W * s) / 2}px,${(innerHeight - H * s) / 2}px) scale(${s})`; }; addEventListener('resize', fit); fit(); }
  await fontsReady();
  if (q.has('export') || q.has('t')) render(q.has('t') ? parseFloat(q.get('t')) : 1);
  else { let t0 = performance.now(); addEventListener('keydown', e => { if (e.key === 'r' || e.key === 'R') t0 = performance.now(); }); const loop = () => { render(((performance.now() - t0) / 1000) % duration); requestAnimationFrame(loop); }; loop(); }
  window.READY = true; document.title = document.title || 'ok';
}
// ---------- end of documentary-kit.js ----------
