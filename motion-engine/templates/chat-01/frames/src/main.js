// Chat Story — 6-beat stills (B1–B6). Own phone design + own chat UI (no real device / app copied).
import * as THREE from './three.module.js';

const OW = 1080, OH = 1920;
const W = 7.2, H = 15.2, D = 0.7, R = 1.2;          // phone body
const BZ = 0.2;                                       // uniform bezel
const SW = W - 2 * BZ, SH = H - 2 * BZ, SR = R - BZ;  // screen
const ZF = D / 2;
const TW = 1200, TH = Math.round(TW * SH / SW);
const U = SW / TW;                                    // world units per UI px
const ACC = '#FF7A45', ACC2 = '#E8452C', INK = '#F7F3F4', MUTE = '#A39AA8';   // ACC/ACC2 = slot colour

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
const OLD = [{ me: 1, t: 'Home already?', dim: 1 }, { me: 0, t: 'Just got in.', dim: 1 }];
const SETS = {
  b1: [...OLD, { me: 0, t: 'Dinner tonight?', hero: 1 }],
  b2: [...OLD, { me: 0, t: 'Dinner tonight?' }, { me: 1, t: 'Yes! 7 pm?', hero: 1 }],
  b3: [...OLD, { me: 0, t: 'Dinner tonight?' }, { me: 1, t: 'Yes! 7 pm?' }],
};
function layout(ctx, src) {
  const msgs = src.map(m => ({ ...m }));
  ctx.font = F(500, FS);
  let y = 0, prev = null;
  for (const m of msgs) {
    m.w = Math.ceil(ctx.measureText(m.t).width) + 2 * PX;
    m.h = FS + 2 * PY;
    if (prev) y += (prev.me === m.me ? 26 : 50);
    m.x = m.me ? TW - 64 - m.w : 64; m.y = y; y += m.h; prev = m;
  }
  const bottom = TH - 470, off = bottom - y;
  for (const m of msgs) m.y += off;
  return msgs;
}
function accGrad(x, x0, y0, x1, y1) { const g = x.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, ACC); g.addColorStop(1, ACC2); return g; }
function drawUI(src, lift) {
  const c = document.createElement('canvas'); c.width = TW; c.height = TH;
  const x = c.getContext('2d');
  const bg = x.createLinearGradient(0, 0, 0, TH); bg.addColorStop(0, '#18131B'); bg.addColorStop(1, '#0D0A0F');
  x.fillStyle = bg; x.fillRect(0, 0, TW, TH);
  x.fillStyle = INK; x.font = F(500, 42); x.textBaseline = 'middle'; x.textAlign = 'left';
  x.fillText('18:24', 96, 92);
  for (let i = 0; i < 4; i++) { x.globalAlpha = i < 3 ? 1 : 0.3; x.beginPath(); x.roundRect(930 + i * 17, 104 - (i + 1) * 8, 10, (i + 1) * 8, 3); x.fill(); }
  x.globalAlpha = 1; x.lineWidth = 4; x.strokeStyle = INK; x.beginPath(); x.roundRect(1022, 76, 74, 34, 11); x.stroke();
  x.beginPath(); x.roundRect(1029, 83, 44, 20, 5); x.fill(); x.beginPath(); x.roundRect(1100, 86, 5, 14, 2); x.fill();
  x.fillStyle = '#000'; x.beginPath(); x.arc(TW / 2, 92, 27, 0, 7); x.fill(); x.strokeStyle = 'rgba(255,255,255,.10)'; x.lineWidth = 3; x.beginPath(); x.arc(TW / 2, 92, 26, 0, 7); x.stroke();
  const lens = x.createRadialGradient(TW / 2 - 6, 86, 1, TW / 2, 92, 14); lens.addColorStop(0, '#4a3a44'); lens.addColorStop(1, '#0a0b14');
  x.fillStyle = lens; x.beginPath(); x.arc(TW / 2, 92, 12, 0, 7); x.fill();
  x.strokeStyle = INK; x.lineWidth = 7; x.lineCap = 'round'; x.lineJoin = 'round';
  x.beginPath(); x.moveTo(96, 222); x.lineTo(70, 250); x.lineTo(96, 278); x.stroke();
  const av = x.createLinearGradient(140, 185, 270, 315); av.addColorStop(0, '#7FD6C2'); av.addColorStop(1, '#3E8FD0');
  x.fillStyle = av; x.beginPath(); x.arc(206, 250, 64, 0, 7); x.fill();
  x.fillStyle = '#fff'; x.font = F(500, 62); x.textAlign = 'center'; x.fillText('A', 206, 254);
  x.textAlign = 'left'; x.fillStyle = INK; x.font = F(500, 62); x.fillText('Alex', 304, 228);
  x.fillStyle = ACC; x.beginPath(); x.arc(314, 290, 9, 0, 7); x.fill();
  x.fillStyle = MUTE; x.font = F(400, 40); x.fillText('online', 336, 291);
  x.fillStyle = INK; for (let i = 0; i < 3; i++) { x.beginPath(); x.arc(1104, 226 + i * 24, 6.5, 0, 7); x.fill(); }
  x.fillStyle = 'rgba(255,255,255,.07)'; x.fillRect(0, 352, TW, 3);
  const msgs = layout(x, src); let hero = null;
  const first = msgs[0];
  x.font = F(500, 34); x.textAlign = 'center'; x.fillStyle = 'rgba(255,255,255,.07)';
  x.beginPath(); x.roundRect(TW / 2 - 80, first.y - 120, 160, 60, 30); x.fill();
  x.fillStyle = MUTE; x.fillText('Today', TW / 2, first.y - 89);
  x.textAlign = 'left';
  for (const m of msgs) {
    if (m.hero) hero = m;
    if (m.hero && lift) {
      x.save(); x.filter = 'blur(46px)'; x.fillStyle = m.me ? 'rgba(255,90,50,.42)' : 'rgba(0,0,0,.7)';
      x.beginPath(); x.roundRect(m.x + 4, m.y + 8, m.w - 8, m.h - 8, BR); x.fill(); x.restore();
      continue;
    }
    x.globalAlpha = m.dim ? 0.42 : 1;
    x.fillStyle = m.me ? accGrad(x, m.x, m.y, m.x + m.w, m.y + m.h) : '#2B2530';
    x.beginPath(); x.roundRect(m.x, m.y, m.w, m.h, BR); x.fill();
    x.font = F(500, FS); x.fillStyle = '#fff'; x.fillText(m.t, m.x + PX, m.y + m.h / 2 + 3);
    x.globalAlpha = 1;
  }
  const iy = TH - 300;
  x.fillStyle = '#1F1A22';
  x.beginPath(); x.roundRect(60, iy, 930, 128, 64); x.fill();
  x.fillStyle = '#80768A'; x.font = F(400, 50); x.fillText('Message', 116, iy + 67);
  x.fillStyle = accGrad(x, 1020, iy, 1140, iy + 128); x.beginPath(); x.arc(1078, iy + 64, 62, 0, 7); x.fill();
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
  box(26, 8, [0, 26, 8], '#ffffff', 12);        // top softbox
  box(5, 44, [-27, 2, 12], '#dfe6ff', 14);      // left strip
  box(4, 40, [27, -2, 6], '#ff7a4a', 16);       // right violet strip
    box(30, 6, [0, -27, 6], '#e0482a', 5);        // floor bounce
  box(3, 46, [-10, 0, -28], '#ffffff', 10);     // back rim
  box(1.3, 44, [-21.9, -6, 18.9], '#dfe4ff', 9, 0.38); box(0.45, 44, [-23.0, -6, 17.6], '#dfe4ff', 7, 0.38);  // C1 streak
  box(2.2, 40, [17, 18, 17], '#ffffff', 8, -0.6);  // C2 streak
  return s;
}
function bgTexture() {
  const c = document.createElement('canvas'); c.width = OW; c.height = OH; const x = c.getContext('2d');
  x.fillStyle = '#0A0507'; x.fillRect(0, 0, OW, OH);
  const g = (cx, cy, r, col) => { const q = x.createRadialGradient(cx, cy, 0, cx, cy, r); q.addColorStop(0, col); q.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = q; x.fillRect(0, 0, OW, OH); };
  g(540, 940, 1000, 'rgba(225,70,45,.62)'); g(240, 1420, 760, 'rgba(160,35,110,.50)'); g(860, 480, 680, 'rgba(255,150,60,.40)');
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

function slab(w, h, r, d, bv, mat) {
  const g = new THREE.ExtrudeGeometry(rr(w - 2 * bv, h - 2 * bv, Math.max(r - bv, 0.01)), { depth: d, bevelEnabled: true, bevelThickness: bv, bevelSize: bv, bevelSegments: 8, curveSegments: 32 });
  g.translate(0, 0, -d - bv);
  return new THREE.Mesh(g, mat);
}
function heart(x, cx, cy, s) {
  x.beginPath(); x.moveTo(cx, cy + s * 0.8);
  x.bezierCurveTo(cx - s * 1.45, cy - s * 0.1, cx - s * 0.7, cy - s * 1.1, cx, cy - s * 0.38);
  x.bezierCurveTo(cx + s * 0.7, cy - s * 1.1, cx + s * 1.45, cy - s * 0.1, cx, cy + s * 0.8); x.fill();
}
const mctx = document.createElement('canvas').getContext('2d');
function makeBubble(t, me) {              // 3D chat bubble; t === '<3' draws a heart
  mctx.font = F(500, FS);
  const pw = t === '<3' ? 210 : Math.ceil(mctx.measureText(t).width) + 2 * PX, ph = FS + 2 * PY;
  const w = pw * U, h = ph * U, g = new THREE.Group();
  const mat = me
    ? new THREE.MeshPhysicalMaterial({ color: 0xee5630, roughness: 0.32, clearcoat: 0.7, clearcoatRoughness: 0.2, emissive: 0xd8401c, emissiveIntensity: 0.55, envMapIntensity: 0.55 })
    : new THREE.MeshPhysicalMaterial({ color: 0x554a5e, roughness: 0.34, clearcoat: 0.7, clearcoatRoughness: 0.22, emissive: 0x3a3040, emissiveIntensity: 0.7, envMapIntensity: 0.7 });
  g.add(slab(w, h, BR * U, 0.16, 0.07, mat));
  const c = document.createElement('canvas'); c.width = pw * 2; c.height = ph * 2; const x = c.getContext('2d');
  x.scale(2, 2);
  if (t === '<3') { x.fillStyle = '#FF4D5E'; heart(x, pw / 2, ph / 2 + 2, 40); }
  else { x.font = F(500, FS); x.fillStyle = '#fff'; x.textBaseline = 'middle'; x.fillText(t, PX, ph / 2 + 3); }
  const tp = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex(c), transparent: true, toneMapped: false, depthWrite: false }));
  tp.position.z = 0.004; g.add(tp); g.userData = { w, h };
  return g;
}
const glassMat = () => new THREE.MeshPhysicalMaterial({ color: 0x151017, roughness: 0.16, metalness: 0.25, clearcoat: 1, clearcoatRoughness: 0.05, envMapIntensity: 1.1, emissive: 0x0c080d, emissiveIntensity: 1 });
function glassFace(x, pw, ph, r) {        // dark liquid-glass face: inner gradient + bevel highlight
  const g = x.createLinearGradient(0, 0, 0, ph); g.addColorStop(0, 'rgba(58,46,58,.96)'); g.addColorStop(1, 'rgba(20,15,22,.96)');
  x.fillStyle = g; x.beginPath(); x.roundRect(3, 3, pw - 6, ph - 6, r); x.fill();
  const s = x.createLinearGradient(0, 0, pw * 0.3, ph); s.addColorStop(0, 'rgba(255,255,255,.60)'); s.addColorStop(0.45, 'rgba(255,255,255,.10)'); s.addColorStop(1, 'rgba(255,190,160,.34)');
  x.strokeStyle = s; x.lineWidth = 5; x.beginPath(); x.roundRect(5, 5, pw - 10, ph - 10, r - 2); x.stroke();
}
function makeCard(done, wash) {           // booking card: "Table for 2 / Tonight · 7:00 pm"
  const pw = 800, ph = 260, w = pw * U, h = ph * U, g = new THREE.Group();
  g.add(slab(w, h, 70 * U, 0.14, 0.07, glassMat()));
  const c = document.createElement('canvas'); c.width = pw * 2; c.height = ph * 2; const x = c.getContext('2d');
  x.scale(2, 2); glassFace(x, pw, ph, 68);
  if (wash) { x.save(); x.beginPath(); x.roundRect(3, 3, pw - 6, ph - 6, 68); x.clip(); const q = x.createRadialGradient(0, ph / 2, 0, 0, ph / 2, pw * 0.75); q.addColorStop(0, 'rgba(255,110,60,.85)'); q.addColorStop(1, 'rgba(255,110,60,0)'); x.fillStyle = q; x.fillRect(0, 0, pw, ph); x.restore(); }
  const cx = 128, cy = ph / 2;
  if (done) { x.fillStyle = accGrad(x, cx - 60, cy - 60, cx + 60, cy + 60); x.beginPath(); x.arc(cx, cy, 60, 0, 7); x.fill();
    x.strokeStyle = '#fff'; x.lineWidth = 11; x.lineCap = 'round'; x.lineJoin = 'round'; x.beginPath(); x.moveTo(cx - 26, cy + 2); x.lineTo(cx - 7, cy + 21); x.lineTo(cx + 28, cy - 20); x.stroke(); }
  else { x.strokeStyle = 'rgba(255,255,255,.85)'; x.lineWidth = 7; x.beginPath(); x.arc(cx, cy, 56, 0, 7); x.stroke(); }
  x.textBaseline = 'middle'; x.fillStyle = '#fff'; x.font = F(500, 74); x.fillText('Table for 2', 228, cy - 36);
  x.fillStyle = done ? '#FFB59A' : '#C9BFC9'; x.font = F(400, 48); x.fillText('Tonight \u00B7 7:00 pm', 230, cy + 50);
  const tp = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex(c), transparent: true, toneMapped: false, depthWrite: false }));
  tp.position.z = 0.004; g.add(tp); g.userData = { w, h };
  return g;
}
function makeTile() {                     // end tile: LOGO slot (placeholder until the brand file is supplied)
  const pw = 560, w = pw * U * 1.25, g = new THREE.Group();
  g.add(slab(w, w, 130 * U * 1.25, 0.3, 0.12, glassMat()));
  const c = document.createElement('canvas'); c.width = c.height = pw * 2; const x = c.getContext('2d');
  x.scale(2, 2); glassFace(x, pw, pw, 126);
  x.fillStyle = 'rgba(255,255,255,.86)'; x.font = F(500, 96); x.textBaseline = 'middle'; x.textAlign = 'center';
  try { x.letterSpacing = '14px'; } catch (e) {}
  x.fillText('LOGO', pw / 2 + 7, pw / 2 + 4);
  const tp = new THREE.Mesh(new THREE.PlaneGeometry(w, w), new THREE.MeshBasicMaterial({ map: tex(c), transparent: true, toneMapped: false, depthWrite: false }));
  tp.position.z = 0.004; g.add(tp);
  return g;
}
function softShadow(w, h, r, blur, a) {
  const c = document.createElement('canvas'); c.width = 512; c.height = 1024; const x = c.getContext('2d');
  x.filter = `blur(${blur}px)`; x.fillStyle = `rgba(0,0,0,${a})`; x.beginPath(); x.roundRect(110, 150, 292, 724, r); x.fill();
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w * 512 / 292, h * 1024 / 724), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, toneMapped: false, depthWrite: false }));
  return m;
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
  const metal = new THREE.MeshPhysicalMaterial({ color: 0x8f8a94, metalness: 1, roughness: 0.24, envMapIntensity: 1.5 });
  phone.add(new THREE.Mesh(bodyG, metal));
  const zs = ZF - 0.012;
  const glassBlack = new THREE.MeshPhysicalMaterial({ color: 0x030305, roughness: 0.06, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.03 });
  const front = new THREE.Mesh(flat(W - 0.2, H - 0.2, R - 0.1), glassBlack); front.position.z = zs + 0.02; phone.add(front);
  const screenM = new THREE.MeshBasicMaterial({ toneMapped: false, color: 0xffffff });
  const screen = new THREE.Mesh(flat(SW, SH, SR), screenM); screen.position.z = zs + 0.03; phone.add(screen);
  const refl = new THREE.Mesh(flat(W - 0.2, H - 0.2, R - 0.1), new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: 1, roughness: 0.03, transparent: true, opacity: 0.09, blending: THREE.AdditiveBlending, depthWrite: false }));
  refl.position.z = zs + 0.04; phone.add(refl);
  for (const [y, h] of [[2.3, 1.7], [4.5, 0.85]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.1, h, 0.2), metal); b.position.set(W / 2 + 0.02, y, 0); phone.add(b); }
  const shadow = softShadow(W, H, 60, 34, 0.62); shadow.position.set(0.9, -1.1, -3.2); phone.add(shadow);

  const T = {}, HERO = {};
  for (const k of ['b1', 'b2']) { const u = drawUI(SETS[k], true); T[k] = tex(u.c); HERO[k] = u.hero; }
  T.b3 = tex(drawUI(SETS.b3, false).c);
  const hpos = hb => [((hb.x + hb.w / 2) / TW - 0.5) * SW, (0.5 - (hb.y + hb.h / 2) / TH) * SH];

  const dyn = [];
  const add = (o, parent) => { (parent || scene).add(o); dyn.push(o); return o; };
  const bDinner = add(makeBubble('Dinner tonight?', 0), phone);
  const bYes = add(makeBubble('Yes! 7 pm?', 1), phone);
  const pile = [['Where?', 0], ['Italian?', 1], ['Fully booked.', 0], ['Sushi?', 1], ['Also full\u2026', 0]].map(([t, me]) => add(makeBubble(t, me)));
  const cardA = add(makeCard(false, true)), cardB = add(makeCard(true, false));
  const bHeart = add(makeBubble('<3', 0)), tile = add(makeTile());

  const cam = new THREE.PerspectiveCamera(28, OW / OH, 0.1, 300);
  const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(-6, 10, 14); scene.add(key);
  const rim = new THREE.DirectionalLight(0xffb090, 1.4); rim.position.set(10, 4, -8); scene.add(rim);

  const shots = {
    c1() {   // B1 phone arrives, "Dinner tonight?" pops
      phone.visible = true; screenM.map = T.b1; const [x, y] = hpos(HERO.b1);
      bDinner.visible = true; bDinner.position.set(x + 0.45, y + 0.1, zs + 0.03 + 0.9); bDinner.rotation.set(0.03, 0.1, -0.02); bDinner.scale.setScalar(1.42);
      phone.rotation.set(0.15, -0.4, 0.06); phone.position.set(0.1, 0, 0);
      return { pos: [0, -0.9, 36], look: [0.1, -0.7, 0], up: [0, 1, 0], fov: 27, ap: 0.07, n: 16, focus: [0, -3, 1.2] };
    },
    c2() {   // B2 angled close-up of the 3D reply bubble
      phone.visible = true; screenM.map = T.b2; const [x, y] = hpos(HERO.b2);
      bYes.visible = true; bYes.position.set(x, y, zs + 0.03 + 0.42); bYes.rotation.set(0.05, -0.06, 0); bYes.scale.setScalar(1.07);
      phone.rotation.set(0, 0, 0); phone.position.set(0, 0, 0);
      return { pos: [x - 5.6, y - 5.0, 6.4], look: [x + 0.15, y + 0.3, ZF], up: [0.32, 1, 0.1], fov: 30, ap: 0.2, n: 28, focus: [x, y, ZF + 0.42] };
    },
    c3() {   // B3 bubbles pile up over each other
      phone.visible = true; screenM.map = T.b3;
      phone.rotation.set(0.06, -0.26, 0.04); phone.position.set(0.3, 0.2, -4);
      const P = [[-0.9, 2.5, 1.2, 0.12, 0.25, 1.15], [0.95, 1.65, 2.2, -0.1, -0.28, 1.25], [-0.35, 0.6, 3.2, 0.06, 0.2, 1.38], [0.95, -0.55, 4.2, -0.12, -0.3, 1.5], [-0.25, -1.75, 5.4, 0.07, 0.16, 1.72]];
      pile.forEach((b, i) => { const [x, y, z, rz, ry, sc] = P[i]; b.visible = true; b.position.set(x, y, z); b.rotation.set(-0.08, ry, rz); b.scale.setScalar(sc); });
      return { pos: [0.4, -1.2, 27], look: [0.05, 0.2, 3], up: [0, 1, 0], fov: 28, ap: 0.3, n: 36, focus: [0, -1.2, 4.6] };
    },
    c4() {   // B4 one bubble flies out, morphing into the glass card
      phone.visible = true; screenM.map = T.b3;
      phone.rotation.set(0.1, -0.2, 0.05); phone.position.set(0, 0, -3);
      cardA.visible = true; cardA.position.set(0.1, -0.6, 7.5); cardA.rotation.set(-0.2, 0.4, -0.07);
      return { pos: [-1.3, -2.4, 25.5], look: [0.2, -0.9, 7.5], up: [0, 1, 0], fov: 30, ap: 0.36, n: 44, focus: [0.1, -0.6, 7.5] };
    },
    c5() {   // B5 confirmed + heart reply
      phone.visible = false;
      cardB.visible = true; cardB.position.set(0, 0.5, 0); cardB.rotation.set(-0.06, 0.2, -0.03);
      bHeart.visible = true; bHeart.position.set(-1.25, -1.2, 0.9); bHeart.rotation.set(-0.05, 0.28, 0.1); bHeart.scale.setScalar(1.25);
      return { pos: [0.2, -0.4, 17], look: [0, 0.1, 0], up: [0, 1, 0], fov: 28, ap: 0.12, n: 16, focus: [0, 0, 0.4] };
    },
    c6() {   // B6 end tile (logo slot)
      phone.visible = false;
      tile.visible = true; tile.position.set(0, 0.3, 0); tile.rotation.set(-0.04, 0.1, 0);
      return { pos: [0, 0, 25], look: [0, 0.1, 0], up: [0, 1, 0], fov: 28, ap: 0.04, n: 8, focus: [0, 0, 0] };
    },
  };

  function shoot(name, out) {
    dyn.forEach(o => { o.visible = false; });
    const s = shots[name](); const ctx = out.getContext('2d');
    scene.updateMatrixWorld(true);
    cam.fov = s.fov; cam.up.set(...s.up).normalize();
    const base = new THREE.Vector3(...s.pos), look = new THREE.Vector3(...s.look), foc = new THREE.Vector3(...s.focus);
    cam.position.copy(base); cam.lookAt(look); cam.updateMatrixWorld();
    const q0 = cam.quaternion.clone();
    const right = new THREE.Vector3(1, 0, 0).applyQuaternion(q0), up = new THREE.Vector3(0, 1, 0).applyQuaternion(q0), fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(q0);
    const fd = foc.clone().sub(base).dot(fwd);
    for (let i = 0; i < s.n; i++) {
      const r = s.ap * Math.sqrt((i + 0.5) / s.n), a = i * 2.39996;
      const dx = r * Math.cos(a), dy = r * Math.sin(a);
      cam.position.copy(base).addScaledVector(right, dx).addScaledVector(up, dy);
      cam.quaternion.copy(q0);
      const hh = 2 * fd * Math.tan(THREE.MathUtils.degToRad(s.fov / 2)), pxw = hh / OH;
      const jx = (((i * 7) % 5) / 5 - 0.4), jy = (((i * 3) % 7) / 7 - 0.43);
      cam.setViewOffset(OW, OH, -dx / pxw + jx, dy / pxw + jy, OW, OH);
      cam.updateProjectionMatrix();
      renderer.render(scene, cam);
      ctx.globalAlpha = 1 / (i + 1); ctx.drawImage(gl, 0, 0);
    }
    cam.clearViewOffset(); ctx.globalAlpha = 1;
    const t = document.createElement('canvas'); t.width = OW; t.height = OH; const tc2 = t.getContext('2d');
    tc2.filter = 'blur(28px) brightness(1.05)'; tc2.drawImage(out, 0, 0);
    ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = 0.16; ctx.drawImage(t, 0, 0);
    ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
  }
  for (const n of Object.keys(shots)) shoot(n, document.getElementById(n));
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
