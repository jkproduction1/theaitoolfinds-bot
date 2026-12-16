// Chat Story — still test. Own phone design + own chat UI (no real device / app copied).
import * as THREE from './three.module.js';

const OW = 1080, OH = 1920;
const W = 7.2, H = 15.2, D = 0.7, R = 1.2;          // phone body
const BZ = 0.2;                                       // uniform bezel
const SW = W - 2 * BZ, SH = H - 2 * BZ, SR = R - BZ;  // screen
const ZF = D / 2;
const TW = 1200, TH = Math.round(TW * SH / SW);
const U = SW / TW;                                    // world units per UI px
const ACC = '#8B7BFF', INK = '#F4F3FA';

const F = (w, s) => `${w} ${s}px Geist, system-ui, sans-serif`;

function rr(w, h, r, seg = 28) {
  const pts = [], c = [[w / 2 - r, -h / 2 + r, -Math.PI / 2], [w / 2 - r, h / 2 - r, 0], [-w / 2 + r, h / 2 - r, Math.PI / 2], [-w / 2 + r, -h / 2 + r, Math.PI]];
  for (const [cx, cy, a0] of c) for (let k = 0; k <= seg; k++) { const a = a0 + (k / seg) * Math.PI / 2; pts.push(new THREE.Vector2(cx + Math.cos(a) * r, cy + Math.sin(a) * r)); }
  const out = pts.filter((p, n) => n === 0 || p.distanceTo(pts[n - 1]) > 1e-4);
  if (out[0].distanceTo(out[out.length - 1]) < 1e-4) out.pop();
  return new THREE.Shape(out);
}
function flat(w, h, r) {
  const g = new THREE.ShapeGeometry(rr(w, h, r), 40);
  const p = g.attributes.position, uv = g.attributes.uv;
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + 0.5, p.getY(i) / h + 0.5);
  return g;
}

/* ---------- chat UI (own design) ---------- */
const FS = 70, PX = 46, PY = 40, BR = 62;
function layout(ctx) {
  const msgs = [
    { me: 1, t: 'Landed yet?' },
    { me: 0, t: 'Just now. Finally home!' },
    { me: 0, t: 'Hey, are you free later?' },
    { me: 1, t: 'For you? Always.' },
    { me: 0, t: 'Dinner tonight?' },
    { me: 1, t: 'Yes! 7 pm?', hero: 1 },
    { me: 0, typing: 1 },
  ];
  ctx.font = F(500, FS);
  let y = 0, prev = null;
  for (const m of msgs) {
    m.w = m.typing ? 250 : Math.ceil(ctx.measureText(m.t).width) + 2 * PX;
    m.h = FS + 2 * PY;
    if (prev) y += (prev.me === m.me ? 26 : 50) + (prev.hero ? 56 : 0);
    m.x = m.me ? TW - 64 - m.w : 64; m.y = y; y += m.h; prev = m;
  }
  const bottom = TH - 420, off = bottom - y;
  for (const m of msgs) m.y += off;
  return msgs;
}
function drawUI(mode) {            // mode: 'all' | 'lift' (hero bubble is 3D: leave soft shadow)
  const c = document.createElement('canvas'); c.width = TW; c.height = TH;
  const x = c.getContext('2d');
  const bg = x.createLinearGradient(0, 0, 0, TH); bg.addColorStop(0, '#14121F'); bg.addColorStop(1, '#0B0A13');
  x.fillStyle = bg; x.fillRect(0, 0, TW, TH);
  // status row
  x.fillStyle = INK; x.font = F(500, 42); x.textBaseline = 'middle'; x.textAlign = 'left';
  x.fillText('19:02', 96, 92);
  for (let i = 0; i < 4; i++) { x.globalAlpha = i < 3 ? 1 : 0.3; x.beginPath(); x.roundRect(930 + i * 17, 104 - (i + 1) * 8, 10, (i + 1) * 8, 3); x.fill(); }
  x.globalAlpha = 1; x.lineWidth = 4; x.strokeStyle = INK; x.beginPath(); x.roundRect(1022, 76, 74, 34, 11); x.stroke();
  x.beginPath(); x.roundRect(1029, 83, 44, 20, 5); x.fill(); x.beginPath(); x.roundRect(1100, 86, 5, 14, 2); x.fill();
  // punch-hole camera (generic)
  x.fillStyle = '#000'; x.beginPath(); x.arc(TW / 2, 92, 27, 0, 7); x.fill(); x.strokeStyle='rgba(255,255,255,.10)'; x.lineWidth=3; x.beginPath(); x.arc(TW / 2, 92, 26, 0, 7); x.stroke();
  const lens = x.createRadialGradient(TW / 2 - 6, 86, 1, TW / 2, 92, 14); lens.addColorStop(0, '#39406b'); lens.addColorStop(1, '#0a0b14');
  x.fillStyle = lens; x.beginPath(); x.arc(TW / 2, 92, 12, 0, 7); x.fill();
  // header
  x.strokeStyle = INK; x.lineWidth = 7; x.lineCap = 'round'; x.lineJoin = 'round';
  x.beginPath(); x.moveTo(96, 222); x.lineTo(70, 250); x.lineTo(96, 278); x.stroke();
  const av = x.createLinearGradient(140, 185, 270, 315); av.addColorStop(0, '#FFB199'); av.addColorStop(1, '#FF6FA5');
  x.fillStyle = av; x.beginPath(); x.arc(206, 250, 64, 0, 7); x.fill();
  x.fillStyle = '#fff'; x.font = F(500, 62); x.textAlign = 'center'; x.fillText('M', 206, 254);
  x.textAlign = 'left'; x.fillStyle = INK; x.font = F(500, 62); x.fillText('Mia', 304, 228);
  x.fillStyle = ACC; x.beginPath(); x.arc(314, 290, 9, 0, 7); x.fill();
  x.fillStyle = '#9A97B4'; x.font = F(400, 40); x.fillText('online', 336, 291);
  x.fillStyle = INK; for (let i = 0; i < 3; i++) { x.beginPath(); x.arc(1104, 226 + i * 24, 6.5, 0, 7); x.fill(); }
  x.fillStyle = 'rgba(255,255,255,.07)'; x.fillRect(0, 352, TW, 3);
  // messages
  const msgs = layout(x); let hero = null;
  const first = msgs[0];
  x.font = F(500, 34); x.textAlign = 'center'; x.fillStyle = 'rgba(255,255,255,.07)';
  x.beginPath(); x.roundRect(TW / 2 - 80, first.y - 120, 160, 60, 30); x.fill();
  x.fillStyle = '#9A97B4'; x.fillText('Today', TW / 2, first.y - 89);
  x.textAlign = 'left';
  for (const m of msgs) {
    if (m.hero) hero = m;
    if (m.hero && mode === 'lift') {
      x.save(); x.filter = 'blur(46px)'; x.fillStyle = 'rgba(120,100,255,.42)';
      x.beginPath(); x.roundRect(m.x + 4, m.y + 8, m.w - 8, m.h - 8, BR); x.fill(); x.restore();
      continue;
    }
    if (m.me) { const g = x.createLinearGradient(m.x, m.y, m.x + m.w, m.y + m.h); g.addColorStop(0, '#7D6BFF'); g.addColorStop(1, '#5B49E0'); x.fillStyle = g; }
    else x.fillStyle = '#272534';
    x.beginPath(); x.roundRect(m.x, m.y, m.w, m.h, BR); x.fill();
    if (m.typing) { for (let i = 0; i < 3; i++) { x.fillStyle = `rgba(230,228,250,${0.9 - i * 0.25})`; x.beginPath(); x.arc(m.x + 78 + i * 47, m.y + m.h / 2 - (i === 0 ? 8 : 0), 14, 0, 7); x.fill(); } continue; }
    x.font = F(500, FS); x.fillStyle = '#fff'; x.fillText(m.t, m.x + PX, m.y + m.h / 2 + 3);
  }
  // meta under hero: time + generic double tick
  if (mode !== 'lift') {
    const my = hero.y + hero.h + 34; x.font = F(400, 34); x.fillStyle = '#8F8CA8'; x.textAlign = 'right';
    x.fillText('19:02', TW - 136, my); x.textAlign = 'left';
    x.strokeStyle = ACC; x.lineWidth = 5;
    for (const o of [0, 16]) { x.beginPath(); x.moveTo(TW - 122 + o, my + 1); x.lineTo(TW - 111 + o, my + 11); x.lineTo(TW - 90 + o, my - 12); x.stroke(); }
  }
  // input bar
  const iy = TH - 300;
  x.fillStyle = '#1D1B29';
  x.beginPath(); x.roundRect(60, iy, 930, 128, 64); x.fill();
  x.fillStyle = '#7B7892'; x.font = F(400, 50); x.fillText('Message', 116, iy + 67);
  const sg = x.createLinearGradient(1020, iy, 1140, iy + 128); sg.addColorStop(0, '#7D6BFF'); sg.addColorStop(1, '#5B49E0');
  x.fillStyle = sg; x.beginPath(); x.arc(1078, iy + 64, 62, 0, 7); x.fill();
  x.strokeStyle = '#fff'; x.lineWidth = 8; x.beginPath(); x.moveTo(1078, iy + 92); x.lineTo(1078, iy + 38); x.moveTo(1054, iy + 60); x.lineTo(1078, iy + 36); x.lineTo(1102, iy + 60); x.stroke();
  x.fillStyle = 'rgba(255,255,255,.82)'; x.beginPath(); x.roundRect(TW / 2 - 190, TH - 72, 380, 13, 7); x.fill();
  return { c, hero };
}
function tex(c) { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; return t; }

/* ---------- 3D ---------- */
function envScene() {
  const s = new THREE.Scene();
  const room = new THREE.Mesh(new THREE.BoxGeometry(60, 60, 60), new THREE.MeshBasicMaterial({ color: 0x06060b, side: THREE.BackSide })); s.add(room);
  const box = (w, h, pos, col, k, roll = 0) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(...pos); m.lookAt(0, 0, 0); m.rotateZ(roll); s.add(m); };
  box(26, 10, [0, 26, 8], '#ffffff', 9);        // top softbox
  box(5, 44, [-27, 2, 12], '#dfe6ff', 14);      // left strip
  box(4, 40, [27, -2, 6], '#8d6bff', 16);       // right violet strip
  box(10, 30, [14, 6, 28], '#ffffff', 5);       // front soft panel -> glass streak
  box(30, 6, [0, -27, 6], '#5a48e0', 5);        // floor bounce
  box(3, 46, [-10, 0, -28], '#ffffff', 10);     // back rim
  box(1.3, 44, [-21.9, -6, 18.9], '#dfe4ff', 9, 0.38); box(0.45, 44, [-23.0, -6, 17.6], '#dfe4ff', 7, 0.38);  // C1 streak
  box(2.2, 40, [17, 18, 17], '#ffffff', 8, -0.6);  // C2 streak
  return s;
}
function bgTexture() {
  const c = document.createElement('canvas'); c.width = OW; c.height = OH; const x = c.getContext('2d');
  x.fillStyle = '#06050C'; x.fillRect(0, 0, OW, OH);
  const g = (cx, cy, r, col) => { const q = x.createRadialGradient(cx, cy, 0, cx, cy, r); q.addColorStop(0, col); q.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = q; x.fillRect(0, 0, OW, OH); };
  g(540, 940, 1000, 'rgba(98,74,245,.85)'); g(240, 1420, 760, 'rgba(40,70,230,.50)'); g(860, 480, 680, 'rgba(170,90,255,.45)');
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

function build() {
  const gl = document.createElement('canvas'); gl.width = OW; gl.height = OH;
  const renderer = new THREE.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true, alpha: false });
  renderer.setPixelRatio(1); renderer.setSize(OW, OH, false);
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
  const scene = new THREE.Scene(); scene.background = bgTexture();
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(envScene(), 0.02).texture;

  const phone = new THREE.Group(); scene.add(phone);
  const bt = 0.2;
  const bodyG = new THREE.ExtrudeGeometry(rr(W - 2 * bt, H - 2 * bt, R - bt), { depth: D - 2 * bt, bevelEnabled: true, bevelThickness: bt, bevelSize: bt, bevelSegments: 10, curveSegments: 40 });
  bodyG.translate(0, 0, -(D - 2 * bt) / 2);
  const metal = new THREE.MeshPhysicalMaterial({ color: 0xb4b1c6, metalness: 1, roughness: 0.2, envMapIntensity: 1.25 });
  phone.add(new THREE.Mesh(bodyG, metal));
  const zs = ZF - 0.012;
  const glassBlack = new THREE.MeshPhysicalMaterial({ color: 0x030305, roughness: 0.06, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.03 });
  const front = new THREE.Mesh(flat(W - 0.2, H - 0.2, R - 0.1), glassBlack); front.position.z = zs + 0.02; phone.add(front);
  const screenM = new THREE.MeshBasicMaterial({ toneMapped: false, color: 0xffffff });
  const screen = new THREE.Mesh(flat(SW, SH, SR), screenM); screen.position.z = zs + 0.03; phone.add(screen);
  const refl = new THREE.Mesh(flat(W - 0.2, H - 0.2, R - 0.1), new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: 1, roughness: 0.03, transparent: true, opacity: 0.3, blending: THREE.AdditiveBlending, depthWrite: false }));
  refl.position.z = zs + 0.04; phone.add(refl);
  for (const [y, h] of [[2.3, 1.7], [4.5, 0.85]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.1, h, 0.2), metal); b.position.set(W / 2 + 0.02, y, 0); phone.add(b); }

  const ui = { all: drawUI('all'), lift: drawUI('lift') };
  const T = { all: tex(ui.all.c), lift: tex(ui.lift.c) };
  const hb = ui.all.hero;
  const bw = hb.w * U, bh = hb.h * U, bx = ((hb.x + hb.w / 2) / TW - 0.5) * SW, by = (0.5 - (hb.y + hb.h / 2) / TH) * SH;

  // 3D bubble
  const bub = new THREE.Group(); phone.add(bub);
  const bd = 0.16, bb = 0.07;
  const bg = new THREE.ExtrudeGeometry(rr(bw - 2 * bb, bh - 2 * bb, BR * U - bb), { depth: bd, bevelEnabled: true, bevelThickness: bb, bevelSize: bb, bevelSegments: 8, curveSegments: 32 });
  bg.translate(0, 0, -bd - bb);
  bub.add(new THREE.Mesh(bg, new THREE.MeshPhysicalMaterial({ color: 0x5d4be6, roughness: 0.32, metalness: 0, clearcoat: 0.7, clearcoatRoughness: 0.2, emissive: 0x4a38d8, emissiveIntensity: 0.6, envMapIntensity: 0.55 })));
  const tc = document.createElement('canvas'); tc.width = hb.w * 2; tc.height = hb.h * 2; const tx = tc.getContext('2d');
  tx.scale(2, 2); tx.font = F(500, FS); tx.fillStyle = '#fff'; tx.textBaseline = 'middle'; tx.fillText(hb.t, PX, hb.h / 2 + 3);
  const tp = new THREE.Mesh(new THREE.PlaneGeometry(bw, bh), new THREE.MeshBasicMaterial({ map: tex(tc), transparent: true, toneMapped: false, depthWrite: false }));
  tp.position.z = 0.004; bub.add(tp);

  const cam = new THREE.PerspectiveCamera(28, OW / OH, 0.1, 300);
  const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(-6, 10, 14); scene.add(key);

  const shots = {
    c1() {
      screenM.map = T.all; bub.visible = false;
      phone.rotation.set(0.17, -0.44, 0.07); phone.position.set(0.1, 0, 0);
      return { pos: [0, 0, 40], look: [0, 0, 0], up: [0, 1, 0], fov: 27, ap: 0.06, n: 16, focus: [0, 0, 0.5] };
    },
    c2() {
      screenM.map = T.lift; bub.visible = true; bub.position.set(bx, by, zs + 0.03 + 0.42); bub.rotation.set(0.05, -0.06, 0); bub.scale.setScalar(1.07);
      phone.rotation.set(0, 0, 0); phone.position.set(0, 0, 0);
      return { pos: [bx - 5.4, by - 4.6, 5.0], look: [bx - 0.55, by + 0.35, ZF], up: [0.32, 1, 0.1], fov: 30, ap: 0.2, n: 36, focus: [bx, by, ZF + 0.42] };
    },
    c3() {
      screenM.map = T.lift; bub.visible = true; bub.position.set(bx - 0.9, by + 0.6, zs + 5.2); bub.rotation.set(-0.22, 0.42, -0.07); bub.scale.setScalar(1.0);
      phone.rotation.set(0.1, -0.2, 0.05); phone.position.set(0, 0, 0);
      phone.updateMatrixWorld(true);
      const f = bub.getWorldPosition(new THREE.Vector3());
      return { pos: [f.x - 1.2, f.y - 1.6, f.z + 12.5], look: [f.x + 0.15, f.y - 0.7, f.z], up: [0, 1, 0], fov: 30, ap: 0.42, n: 48, focus: [f.x, f.y, f.z] };
    },
  };

  function shoot(name, out) {
    const s = shots[name](); const ctx = out.getContext('2d');
    cam.fov = s.fov; cam.up.set(...s.up).normalize();
    const base = new THREE.Vector3(...s.pos), look = new THREE.Vector3(...s.look), foc = new THREE.Vector3(...s.focus);
    cam.position.copy(base); cam.lookAt(look); cam.updateMatrixWorld();
    const q0 = cam.quaternion.clone();
    const right = new THREE.Vector3(1, 0, 0).applyQuaternion(q0), up = new THREE.Vector3(0, 1, 0).applyQuaternion(q0), fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(q0);
    const fd = foc.clone().sub(base).dot(fwd);          // focal plane distance
    for (let i = 0; i < s.n; i++) {
      const r = s.ap * Math.sqrt((i + 0.5) / s.n), a = i * 2.39996;
      const dx = r * Math.cos(a), dy = r * Math.sin(a);
      // thin-lens: shift camera, keep orientation, shear the frustum so the focal plane stays fixed
      cam.position.copy(base).addScaledVector(right, dx).addScaledVector(up, dy);
      cam.quaternion.copy(q0);
      const hh = 2 * fd * Math.tan(THREE.MathUtils.degToRad(s.fov / 2)), pxw = hh / OH;   // world per px at focal plane
      const jx = (((i * 7) % 5) / 5 - 0.4), jy = (((i * 3) % 7) / 7 - 0.43);
      cam.setViewOffset(OW, OH, -dx / pxw + jx, dy / pxw + jy, OW, OH);
      cam.updateProjectionMatrix();
      renderer.render(scene, cam);
      ctx.globalAlpha = 1 / (i + 1); ctx.drawImage(gl, 0, 0);
    }
    cam.clearViewOffset(); ctx.globalAlpha = 1;
    // soft halation
    const t = document.createElement('canvas'); t.width = OW; t.height = OH; const tc2 = t.getContext('2d');
    tc2.filter = 'blur(28px) brightness(1.05)'; tc2.drawImage(out, 0, 0);
    ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = 0.3; ctx.drawImage(t, 0, 0);
    ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
  }
  for (const n of ['c1', 'c2', 'c3']) shoot(n, document.getElementById(n));
  document.body.setAttribute('data-rendered', '1');
}

function grain() {
  const c = document.getElementById('grain'), x = c.getContext('2d'), d = x.createImageData(c.width, c.height);
  let s = 1234567; const rnd = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (rnd() - 0.5) * 120; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
  x.putImageData(d, 0, 0);
}

let done = false;
function go() { if (done) return; done = true; try { grain(); build(); } catch (e) { document.title = 'ERR ' + e.message; console.error(e); const p = document.createElement('pre'); p.style.cssText = 'position:absolute;top:20px;left:20px;color:#f66;font-size:28px;z-index:9;white-space:pre-wrap;width:1000px'; p.textContent = String(e.stack || e); document.getElementById('root').appendChild(p); } }
window.__chatGo = go;
