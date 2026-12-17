// Chat Story — film. Own phone design + own chat UI (no real device / app copied).
// One continuous 3D scene; render(t) is deterministic. Layered depth of field: FAR layer (phone) gets a
// baked 2D blur, NEAR layer (hero bubbles / card / tile) stays sharp; true multi-sample DOF only in the close-up.
import * as THREE from '../../frames/src/three.module.js';

const CFG = window.__CHAT;            // { T:{...}, DUR, LOGO (data URL or null) }
const T = CFG.T, DUR = CFG.DUR;
const OW = 1080, OH = 1920;
const W = 7.2, H = 15.2, D = 0.7, R = 1.2, BZ = 0.2;
const SW = W - 2 * BZ, SH = H - 2 * BZ, SR = R - BZ, ZF = D / 2;
const TW = 1200, TH = Math.round(TW * SH / SW), U = SW / TW;
const ACC = '#FF7A45', ACC2 = '#E8452C', INK = '#F7F3F4', MUTE = '#A39AA8';   // ACC/ACC2 = slot colour
const F = (w, s) => `${w} ${s}px Geist, system-ui, sans-serif`;

const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const seg = (t, a, b) => cl((t - a) / (b - a));
const eo3 = x => 1 - Math.pow(1 - x, 3), eo5 = x => 1 - Math.pow(1 - x, 5);
const ei3 = x => x * x * x;
const eio = x => x < 0.5 ? 16 * x * x * x * x * x : 1 - Math.pow(-2 * x + 2, 5) / 2;   // speed ramp
const lerp = (a, b, k) => a + (b - a) * k;
const lv = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));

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
const MSGS = [
  { me: 0, t: 'Long day?', dim: 1 }, { me: 1, t: 'The longest.', dim: 1 }, { me: 0, t: 'Same here.', dim: 1 },
  { me: 1, t: 'Home already?', dim: 1 }, { me: 0, t: 'Just got in.', dim: 1 },
  { me: 0, t: 'Dinner tonight?', slot: 'dinner' }, { me: 1, t: 'Yes! Seven?', slot: 'yes' },
];
function layout(ctx) {
  const msgs = MSGS.map(m => ({ ...m }));
  ctx.font = F(500, FS);
  let y = 0, prev = null;
  for (const m of msgs) {
    m.w = Math.ceil(ctx.measureText(m.t).width) + 2 * PX; m.h = FS + 2 * PY;
    if (prev) y += (prev.me === m.me ? 26 : 50);
    m.x = m.me ? TW - 64 - m.w : 64; m.y = y; y += m.h; prev = m;
  }
  const off = TH - 430 - y;
  for (const m of msgs) m.y += off;
  return msgs;
}
function accGrad(x, x0, y0, x1, y1) { const g = x.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, ACC); g.addColorStop(1, ACC2); return g; }
function drawUI() {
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
  const msgs = layout(x), slots = {};
  x.font = F(500, 34); x.textAlign = 'center'; x.fillStyle = 'rgba(255,255,255,.07)';
  x.beginPath(); x.roundRect(TW / 2 - 80, msgs[0].y - 120, 160, 60, 30); x.fill();
  x.fillStyle = MUTE; x.fillText('Today', TW / 2, msgs[0].y - 89);
  x.textAlign = 'left';
  for (const m of msgs) {
    if (m.slot) { slots[m.slot] = m; continue; }
    x.globalAlpha = 0.42;
    x.fillStyle = m.me ? accGrad(x, m.x, m.y, m.x + m.w, m.y + m.h) : '#2B2530';
    x.beginPath(); x.roundRect(m.x, m.y, m.w, m.h, BR); x.fill();
    x.font = F(500, FS); x.fillStyle = '#fff'; x.fillText(m.t, m.x + PX, m.y + m.h / 2 + 3);
    x.globalAlpha = 1;
  }
  const iy = TH - 300;
  x.fillStyle = '#1F1A22'; x.beginPath(); x.roundRect(60, iy, 930, 128, 64); x.fill();
  x.fillStyle = '#80768A'; x.font = F(400, 50); x.fillText('Message', 116, iy + 67);
  x.fillStyle = accGrad(x, 1020, iy, 1140, iy + 128); x.beginPath(); x.arc(1078, iy + 64, 62, 0, 7); x.fill();
  x.strokeStyle = '#fff'; x.lineWidth = 8; x.beginPath(); x.moveTo(1078, iy + 92); x.lineTo(1078, iy + 38); x.moveTo(1054, iy + 60); x.lineTo(1078, iy + 36); x.lineTo(1102, iy + 60); x.stroke();
  x.fillStyle = 'rgba(255,255,255,.82)'; x.beginPath(); x.roundRect(TW / 2 - 190, TH - 72, 380, 13, 7); x.fill();
  return { c, slots };
}
function tex(c) { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; return t; }

/* ---------- 3D pieces ---------- */
function envScene() {
  const s = new THREE.Scene();
  s.add(new THREE.Mesh(new THREE.BoxGeometry(60, 60, 60), new THREE.MeshBasicMaterial({ color: 0x06060b, side: THREE.BackSide })));
  const box = (w, h, pos, col, k, roll = 0) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(...pos); m.lookAt(0, 0, 0); m.rotateZ(roll); s.add(m); };
  box(26, 8, [0, 26, 8], '#ffffff', 12); box(5, 44, [-27, 2, 12], '#dfe6ff', 14); box(4, 40, [27, -2, 6], '#ff7a4a', 16);
  box(30, 6, [0, -27, 6], '#e0482a', 5); box(3, 46, [-10, 0, -28], '#ffffff', 10);
  box(1.3, 44, [-21.9, -6, 18.9], '#dfe4ff', 9, 0.38); box(0.45, 44, [-23.0, -6, 17.6], '#dfe4ff', 7, 0.38);
  box(2.2, 40, [17, 18, 17], '#ffffff', 8, -0.6);
  return s;
}
function bgCanvas() {
  const w = 1400, h = 2300, c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d');
  x.fillStyle = '#0A0507'; x.fillRect(0, 0, w, h);
  const g = (cx, cy, r, col) => { const q = x.createRadialGradient(cx, cy, 0, cx, cy, r); q.addColorStop(0, col); q.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = q; x.fillRect(0, 0, w, h); };
  g(700, 1130, 1050, 'rgba(225,70,45,.62)'); g(380, 1640, 800, 'rgba(160,35,110,.50)'); g(1040, 650, 720, 'rgba(255,150,60,.40)');
  return c;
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
function makeBubble(t, me) {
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
  const fm = new THREE.MeshBasicMaterial({ map: tex(c), transparent: true, toneMapped: false, depthWrite: false });
  const tp = new THREE.Mesh(new THREE.PlaneGeometry(w, h), fm);
  tp.position.z = 0.004; g.add(tp); g.userData = { w, h, mat, fm };
  return g;
}
function setOpacity(g, o) { const { mat, fm } = g.userData; mat.transparent = o < 0.999; mat.opacity = o; fm.opacity = o; g.visible = o > 0.004; }
const glassMat = () => new THREE.MeshPhysicalMaterial({ color: 0x151017, roughness: 0.16, metalness: 0.25, clearcoat: 1, clearcoatRoughness: 0.05, envMapIntensity: 1.1, emissive: 0x0c080d, emissiveIntensity: 1 });
function glassFace(x, pw, ph, r) {
  const g = x.createLinearGradient(0, 0, 0, ph); g.addColorStop(0, 'rgba(58,46,58,.96)'); g.addColorStop(1, 'rgba(20,15,22,.96)');
  x.fillStyle = g; x.beginPath(); x.roundRect(3, 3, pw - 6, ph - 6, r); x.fill();
  const s = x.createLinearGradient(0, 0, pw * 0.3, ph); s.addColorStop(0, 'rgba(255,255,255,.60)'); s.addColorStop(0.45, 'rgba(255,255,255,.10)'); s.addColorStop(1, 'rgba(255,190,160,.34)');
  x.strokeStyle = s; x.lineWidth = 5; x.beginPath(); x.roundRect(5, 5, pw - 10, ph - 10, r - 2); x.stroke();
}
const CPW = 800, CPH = 260, KB = 1.55;
// ONE body for typing-dots pill -> "Got one." pill -> booking card. Geometry is re-extruded while the size changes,
// the face is one canvas: colour wipe accent -> dark glass, texts swap in a masked slot (old fully out before new in).
function makeMorph(logoImg) {
  mctx.font = F(500, FS);
  const gw = Math.ceil(mctx.measureText('Got one.').width);
  const DOT = { w: 230 * KB, h: (FS + 2 * PY) * KB, r: BR * KB, d: 0.16 * KB, bv: 0.07 * KB }, GOT = { ...DOT, w: (gw + 2 * PX) * KB }, CARD = { w: CPW, h: CPH, r: 74, d: 0.26, bv: 0.1 }, TILE = { w: 700, h: 700, r: 158, d: 0.34, bv: 0.13 };
  const g = new THREE.Group();
  const mat = new THREE.MeshPhysicalMaterial({ color: 0xee5630, roughness: 0.32, clearcoat: 0.7, clearcoatRoughness: 0.2, emissive: 0xd8401c, emissiveIntensity: 0.55, envMapIntensity: 0.55 });
  const body = new THREE.Mesh(new THREE.BufferGeometry(), mat); g.add(body);
  const CW = 1720, CH = 1440, c = document.createElement('canvas'); c.width = CW; c.height = CH;
  const tx = tex(c); tx.wrapS = tx.wrapT = THREE.ClampToEdgeWrapping; tx.generateMipmaps = false; tx.minFilter = THREE.LinearFilter;
  const face = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tx, transparent: true, toneMapped: false, depthWrite: false })); g.add(face);
  const cA = new THREE.Color(0xee5630), cB = new THREE.Color(0x43384c), eA = new THREE.Color(0xd8401c), eB = new THREE.Color(0x271f2d), cT = new THREE.Color(0x30283a), eT = new THREE.Color(0x1c1622);
  let gk = '', fk = ''; const wipeC = document.createElement('canvas'); wipeC.width = 900; wipeC.height = 320;
  const L = (A, B, k) => ({ w: lerp(A.w, B.w, k), h: lerp(A.h, B.h, k), r: lerp(A.r, B.r, k), d: lerp(A.d, B.d, k), bv: lerp(A.bv, B.bv, k) });
  g.userData = { CARDW: CPW * U, update(a, m, chk, time, m2) {
    const e = eio(seg(m, 0.04, 0.8)), D = L(L(L(DOT, GOT, eio(a)), CARD, e), TILE, eio(m2));
    const k1 = [D.w, D.h, D.r, D.d * 100].map(v => v.toFixed(1)).join();
    if (k1 !== gk) { gk = k1; body.geometry.dispose(); const bv = Math.min(D.bv, D.h * U / 2 - 0.01);
      const ge = new THREE.ExtrudeGeometry(rr(D.w * U - 2 * bv, D.h * U - 2 * bv, Math.max(D.r * U - bv, 0.01), 20), { depth: D.d, bevelEnabled: true, bevelThickness: bv, bevelSize: bv, bevelSegments: 6, curveSegments: 24 });
      ge.translate(0, 0, -D.d - bv); body.geometry = ge; }
    const k = seg(m, 0.12, 0.8);
    const k3 = eio(seg(m2, 0.1, 0.9));                             // same bubble material language: plum card, deeper plum tile
    mat.color.copy(cA).lerp(cB, k).lerp(cT, k3); mat.emissive.copy(eA).lerp(eB, k).lerp(eT, k3); mat.roughness = lerp(0.32, 0.3, k); mat.clearcoat = 0.7 + 0.2 * k3;
    mat.clearcoatRoughness = lerp(0.2, 0.14, k3); mat.emissiveIntensity = lerp(0.55, 0.75, k); mat.envMapIntensity = lerp(0.55, 0.85, k);
    face.scale.set(D.w * U, D.h * U, 1); face.position.z = 0.004;
    tx.repeat.set(D.w * 2 / CW, D.h * 2 / CH); tx.offset.set(0, 1 - D.h * 2 / CH);
    const dotsOn = a < 0.6, k2 = [k1, a.toFixed(3), m.toFixed(3), chk.toFixed(3), m2.toFixed(3), dotsOn ? time.toFixed(2) : 0].join('|');
    if (k2 === fk) return; fk = k2;
    const x = c.getContext('2d'), pw = D.w, ph = D.h, r = D.r;
    x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, CW, CH); x.setTransform(2, 0, 0, 2, 0, 0);
    x.save(); x.beginPath(); x.roundRect(0, 0, pw, ph, r); x.clip();
    const ff = 1 - seg(m, 0.74, 1), oa = seg(m, 0, 0.14) * ff;                                   // unlit accent face fades in so the wipe has an edge to travel over
    if (oa > 0) { x.globalAlpha = oa; x.fillStyle = accGrad(x, 0, 0, pw, ph); x.fillRect(0, 0, pw, ph); x.globalAlpha = 1; }
    const wx = eio(seg(m, 0.12, 0.74));
    if (wx > 0 && ff > 0) {                                       // plum wipes in from the left (feathered), then the face hands over to the 3D body
      x.globalAlpha = ff;
      const FW = 0.19 * pw, X = wx * (pw + FW);                     // feathered edge: liquid blend, no hard line
      const tc = wipeC.getContext('2d'); tc.setTransform(1, 0, 0, 1, 0, 0); tc.globalCompositeOperation = 'source-over'; tc.clearRect(0, 0, wipeC.width, wipeC.height);
      const gg = tc.createLinearGradient(0, 0, 0, ph); gg.addColorStop(0, 'rgb(104,90,114)'); gg.addColorStop(1, 'rgb(70,58,80)'); tc.fillStyle = gg; tc.fillRect(0, 0, pw, ph);
      const mk = tc.createLinearGradient(X - FW, 0, X, 0); mk.addColorStop(0, 'rgba(0,0,0,1)'); mk.addColorStop(0.5, 'rgba(0,0,0,.5)'); mk.addColorStop(1, 'rgba(0,0,0,0)');
      tc.globalCompositeOperation = 'destination-in'; tc.fillStyle = mk; tc.fillRect(0, 0, pw, ph);
      x.drawImage(wipeC, 0, 0, pw, ph, 0, 0, pw, ph);
      if (wx < 1) { const eg = x.createLinearGradient(X - FW, 0, X + 20, 0); eg.addColorStop(0, 'rgba(255,190,150,0)'); eg.addColorStop(0.6, 'rgba(255,190,150,.16)'); eg.addColorStop(1, 'rgba(255,190,150,0)'); x.fillStyle = eg; x.fillRect(X - FW, 0, FW + 20, ph); }
      x.globalAlpha = 1;
    }
    x.textBaseline = 'middle'; x.textAlign = 'left';
    if (dotsOn) {                                                 // typing dots (slot 1)
      const oy = -ph * eio(seg(a, 0, 0.55));
      for (let i = 0; i < 3; i++) { const ph2 = 0.5 + 0.5 * Math.sin(time * 9 - i * 0.9); x.globalAlpha = 0.45 + 0.55 * ph2; x.fillStyle = '#fff'; x.beginPath(); x.arc(pw / 2 + (i - 1) * 46 * KB / 1.55 * 1.3, ph / 2 + oy - 7 * ph2, 15, 0, 7); x.fill(); }
      x.globalAlpha = 1;
    }
    if (a > 0.4 && m < 0.34) {                                    // "Got one." (slot 2): in from below, out upward — fully gone before the card text enters
      const oy = ph * (1 - eo3(seg(a, 0.4, 1))) - ph * eio(seg(m, 0, 0.32));
      x.font = F(500, FS * KB); x.fillStyle = '#fff'; x.fillText('Got one.', PX * KB, ph / 2 + 4 + oy);
    }
    const ci = eo5(seg(m, 0.46, 0.96));
    if (ci > 0) {                                                 // card content (slot 3)
      const oy = ph * 0.9 * (1 - ci) - (ph / 2 + 160) * eio(seg(m2, 0.3, 0.56)), cx = 128, cy = ph / 2 + oy;   // slot-swap out upward before the symbol enters
      x.strokeStyle = `rgba(255,255,255,${0.85 * (1 - chk)})`; x.lineWidth = 7; x.beginPath(); x.arc(cx, cy, 56, 0, 7); x.stroke();
      if (chk > 0) {
        const f = eo3(seg(chk, 0, 0.6)); x.globalAlpha = f; x.fillStyle = accGrad(x, cx - 60, cy - 60, cx + 60, cy + 60); x.beginPath(); x.arc(cx, cy, 34 + 26 * f, 0, 7); x.fill(); x.globalAlpha = 1;
        const d = seg(chk, 0.3, 1); if (d > 0) { const LL = 83; x.strokeStyle = '#fff'; x.lineWidth = 11; x.lineCap = 'round'; x.lineJoin = 'round'; x.setLineDash([LL]); x.lineDashOffset = LL * (1 - eo3(d)); x.beginPath(); x.moveTo(cx - 26, cy + 2); x.lineTo(cx - 7, cy + 21); x.lineTo(cx + 28, cy - 20); x.stroke(); x.setLineDash([]); }
      }
      x.fillStyle = '#fff'; x.font = F(500, 74); x.fillText('Table for 2', 228, cy - 36);
      x.fillStyle = `rgb(${Math.round(lerp(201, 255, chk))},${Math.round(lerp(191, 181, chk))},${Math.round(lerp(201, 154, chk))})`; x.font = F(400, 48); x.fillText('Tonight \u00B7 7:00 pm', 230, cy + 50);
    }
    const li = eo5(seg(m2, 0.56, 0.97));
    if (li > 0) {                                                 // logo slot: brand file drawn unchanged; -4 % x = optical centre
      const oy = ph * 0.8 * (1 - li);
      if (logoImg) { const lw = pw * 0.58, lh = lw * logoImg.height / logoImg.width; x.imageSmoothingQuality = 'high'; x.drawImage(logoImg, pw / 2 - 0.04 * pw - lw / 2, ph / 2 - lh / 2 + oy, lw, lh); }
      else { x.fillStyle = 'rgba(255,255,255,.86)'; x.font = F(500, 96); x.textAlign = 'center'; x.fillText('LOGO', pw / 2, ph / 2 + 4 + oy); x.textAlign = 'left'; }
    }
    x.restore(); tx.needsUpdate = true;
  } };
  return g;
}
function makeTile(logoImg) {             // end tile = LOGO slot. Brand file is set in build.py (LOGO = ...), nothing is drawn by hand.
  const pw = 560, w = pw * U * 1.25, g = new THREE.Group();
  g.add(slab(w, w, 130 * U * 1.25, 0.3, 0.12, glassMat()));
  const c = document.createElement('canvas'); c.width = c.height = pw * 2; const x = c.getContext('2d');
  x.scale(2, 2); glassFace(x, pw, pw, 126);
  if (logoImg) { const lw = pw * 0.58, lh = lw * logoImg.height / logoImg.width; x.imageSmoothingQuality = 'high'; x.drawImage(logoImg, pw / 2 - lw / 2, pw / 2 - lh / 2, lw, lh); }   // brand file drawn unchanged, centred by its bounding box
  else { x.fillStyle = 'rgba(255,255,255,.86)'; x.font = F(500, 96); x.textBaseline = 'middle'; x.textAlign = 'center'; try { x.letterSpacing = '14px'; } catch (e) {} x.fillText('LOGO', pw / 2 + 7, pw / 2 + 4); }
  const tp = new THREE.Mesh(new THREE.PlaneGeometry(w, w), new THREE.MeshBasicMaterial({ map: tex(c), transparent: true, toneMapped: false, depthWrite: false }));
  tp.position.z = 0.004; g.add(tp);
  return g;
}
function softShadow(pw, ph, r, blur, a) {      // generic soft rounded shadow sprite
  const m = 3 * blur, c = document.createElement('canvas'); c.width = pw + 2 * m; c.height = ph + 2 * m; const x = c.getContext('2d');
  x.filter = `blur(${blur}px)`; x.fillStyle = `rgba(0,0,0,${a})`; x.beginPath(); x.roundRect(m, m, pw, ph, r); x.fill();
  return { c, m };
}

function build(logoImg) {
  const gl = document.createElement('canvas'); gl.width = OW; gl.height = OH;
  const renderer = new THREE.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true, alpha: true, premultipliedAlpha: true });
  renderer.setPixelRatio(1); renderer.setSize(OW, OH, false); renderer.setClearColor(0x000000, 0);
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
  const scene = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(envScene(), 0.02).texture;
  const out = document.getElementById('out'), ctx = out.getContext('2d');
  const mk = () => { const c = document.createElement('canvas'); c.width = OW; c.height = OH; return c; };
  const accF = mk(), accN = mk(), glow = mk(), bgC = bgCanvas();

  /* phone (FAR layer) */
  const phone = new THREE.Group(); scene.add(phone);
  const bt = 0.2;
  const bodyG = new THREE.ExtrudeGeometry(rr(W - 2 * bt, H - 2 * bt, R - bt), { depth: D - 2 * bt, bevelEnabled: true, bevelThickness: bt, bevelSize: bt, bevelSegments: 10, curveSegments: 40 });
  bodyG.translate(0, 0, -(D - 2 * bt) / 2);
  const metal = new THREE.MeshPhysicalMaterial({ color: 0x8f8a94, metalness: 1, roughness: 0.24, envMapIntensity: 1.5 });
  phone.add(new THREE.Mesh(bodyG, metal));
  const zs = ZF - 0.012;
  const front = new THREE.Mesh(flat(W - 0.2, H - 0.2, R - 0.1), new THREE.MeshPhysicalMaterial({ color: 0x030305, roughness: 0.06, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.03 })); front.position.z = zs + 0.02; phone.add(front);
  const ui = drawUI();
  const screen = new THREE.Mesh(flat(SW, SH, SR), new THREE.MeshBasicMaterial({ toneMapped: false, map: tex(ui.c) })); screen.position.z = zs + 0.03; phone.add(screen);
  const refl = new THREE.Mesh(flat(W - 0.2, H - 0.2, R - 0.1), new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: 1, roughness: 0.03, transparent: true, opacity: 0.09, blending: THREE.AdditiveBlending, depthWrite: false }));
  refl.position.z = zs + 0.05; phone.add(refl);
  for (const [y, h] of [[2.3, 1.7], [4.5, 0.85]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.1, h, 0.2), metal); b.position.set(W / 2 + 0.02, y, 0); phone.add(b); }
  { const s = softShadow(292, 724, 60, 34, 0.62); const m = new THREE.Mesh(new THREE.PlaneGeometry(W * s.c.width / 292, H * s.c.height / 724), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(s.c), transparent: true, toneMapped: false, depthWrite: false })); m.position.set(0.9, -1.1, -3.2); phone.add(m); }
  const spos = m => [((m.x + m.w / 2) / TW - 0.5) * SW, (0.5 - (m.y + m.h / 2) / TH) * SH];
  const onPhone = (t, me, slot) => {
    const b = makeBubble(t, me); phone.add(b); const [x, y] = spos(slot);
    const s = softShadow(slot.w, slot.h, BR, 40, 0.8);
    const sh = new THREE.Mesh(new THREE.PlaneGeometry(s.c.width * U, s.c.height * U), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(s.c), transparent: true, toneMapped: false, depthWrite: false }));
    sh.position.set(x, y - 0.1, zs + 0.034); phone.add(sh);
    return { b, sh, x, y };
  };
  const dn = onPhone('Dinner tonight?', 0, ui.slots.dinner), ys = onPhone('Yes! Seven?', 1, ui.slots.yes);

  /* NEAR layer */
  const near = new THREE.Group(); scene.add(near);
  const PILE = [   // text, me, target [x,y,z], rz, ry, scale
    ['Where?', 0, [-1.25, 3.55, 1.4], 0.17, 0.22, 1.12],
    ['Italian?', 1, [1.05, 2.75, 2.5], -0.21, -0.3, 1.22],
    ['Fully booked.', 0, [0.35, 0.95, 3.5], 0.07, 0.16, 1.4],
    ['Sushi?', 1, [-1.0, -0.75, 4.5], 0.23, 0.3, 1.36],
    ['Also full\u2026', 0, [0.45, -2.2, 5.6], -0.12, -0.2, 1.62],
  ].map(([t, me, p, rz, ry, sc], i) => { const b = makeBubble(t, me); near.add(b); return { b, p, rz, ry, sc, ts: T.s[2 + i], me, c0: b.userData.mat.color.clone(), e0: b.userData.mat.emissiveIntensity }; });
  const mo = makeMorph(logoImg); near.add(mo);
  const hrt = makeBubble('<3', 0); near.add(hrt);

  const cam = new THREE.PerspectiveCamera(28, OW / OH, 0.1, 300);
  const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(-6, 10, 14); scene.add(key);
  const rim = new THREE.DirectionalLight(0xffb090, 1.4); rim.position.set(10, 4, -8); scene.add(rim);

  /* poses */
  const PH0 = { p: [0.8, -25, -8], r: [0.75, -1.35, 0.4] }, PH1 = { p: [0.1, -0.2, 0], r: [0.15, -0.4, 0.06] }, PH2 = { p: [0, 0, 0], r: [0, 0, 0] },
    PH3 = { p: [0.3, 0.2, -4], r: [0.06, -0.26, 0.04] }, PH4 = { p: [1.2, -30, -12], r: [0.5, 0.25, 0.12] };
  const C1 = { pos: [0, -0.6, 41], look: [0.1, -0.3, 0], up: [0, 1, 0], fov: 27 },
    C2 = { pos: [ys.x - 5.6, ys.y - 5.0, 6.4], look: [ys.x + 0.15, ys.y + 0.3, ZF], up: [0.32, 1, 0.1], fov: 30 },
    C3 = { pos: [0.4, -1.2, 27.5], look: [0.05, 0.35, 3], up: [0, 1, 0], fov: 28 },
    C4 = { pos: [0.2, -0.4, 27.2], look: [0, 0.1, 8], up: [0, 1, 0], fov: 28 };
  const mixC = (a, b, k) => ({ pos: lv(a.pos, b.pos, k), look: lv(a.look, b.look, k), up: lv(a.up, b.up, k), fov: lerp(a.fov, b.fov, k) });
  const mixP = (a, b, k) => ({ p: lv(a.p, b.p, k), r: lv(a.r, b.r, k) });
  const GP = [0, -0.15, 5.6], CP = [0, 0.55, 8], TP = [0, 0.3, 8];
  const { s, tA2, tA3, tG, tM, tK, tC, tX } = T;

  function state(t) {
    const w1 = eo5(seg(t, 0, 0.85)), w2 = eio(seg(t, tA2, tA2 + 0.55)), w3 = eio(seg(t, tA3, tA3 + 0.6)), w4 = eio(seg(t, tG - 0.1, tM + 0.45));
    let P = mixP(PH0, PH1, w1); P.r[1] += 0.09 * seg(t, 0.6, tA2 + 0.2);                       // slow settle drift
    P = mixP(P, PH2, w2); P = mixP(P, PH3, w3);
    P.r[1] += 0.05 * Math.sin(0.9 * t) * w3; P.r[0] += 0.02 * Math.sin(0.7 * t + 1) * w3;
    P = mixP(P, PH4, ei3(seg(t, tG + 0.05, tM + 0.25)));
    phone.position.set(...P.p); phone.rotation.set(...P.r); phone.visible = t < tM + 0.3;

    let C = mixC(C1, C2, w2); C = mixC(C, C3, w3);
    const push = seg(t, tA3 + 0.5, tG); C.pos[2] -= 3.0 * push * (1 - w4);                       // slow push-in while the pile grows
    C = mixC(C, C4, w4);
    const zo = eio(seg(t, tX, s[9] + 0.05)); C.pos[2] += 4.2 * zo + 0.7 * eo3(seg(t, s[9], DUR)); C.pos[1] += 0.25 * zo;   // dolly out with the card->logo morph, keeps drifting back
    const dk = (1 - 0.8 * w2 * (1 - w3)), cu = w2 * (1 - w3), ch = seg(t, tA2 + 0.3, tA3 + 0.35);
    C.pos[0] += 0.9 * ch * cu; C.pos[1] += 0.35 * ch * cu; C.pos[2] += 0.5 * ch * cu; C.look[0] += 0.12 * ch * cu;
    C.pos[0] += 0.28 * Math.sin(0.55 * t + 0.4) * dk; C.pos[1] += 0.2 * Math.sin(0.41 * t + 1.3) * dk; C.pos[2] -= 0.5 * seg(t, 0.5, tA2) * (1 - w2);

    // on-phone bubbles
    const a = eo3(seg(t, s[0] - 0.03, s[0] + 0.3)), sink = eio(seg(t, tA2 - 0.05, tA2 + 0.4));
    dn.b.visible = a > 0.001; dn.b.scale.setScalar(Math.max(1e-3, a * lerp(1.42, 1, sink)));
    const dl = lerp(0.9, 0.02, sink) * a; dn.b.position.set(dn.x + lerp(0.45, 0, sink), dn.y + lerp(0.1, 0, sink) + 0.02 * Math.sin(2.1 * t) * (1 - sink), zs + 0.035 + dl);
    dn.b.rotation.set(0.03 * (1 - sink), 0.1 * (1 - sink) + 0.25 * (1 - a), -0.02 * (1 - sink)); dn.sh.material.opacity = a * (0.25 + 0.75 * dl / 0.9); dn.sh.scale.setScalar(1 + 0.3 * dl);
    const b = eo3(seg(t, s[1] - 0.03, s[1] + 0.3)), sink2 = eio(seg(t, tA3, tA3 + 0.5));
    ys.b.visible = b > 0.001; ys.b.scale.setScalar(Math.max(1e-3, b * lerp(1.07, 1, sink2)));
    const yl = lerp(0.42, 0.02, sink2) * b; ys.b.position.set(ys.x, ys.y + 0.012 * Math.sin(2.4 * t), zs + 0.035 + yl);
    ys.b.rotation.set(0.05 * (1 - sink2), -0.06 * (1 - sink2) - 0.3 * (1 - b), 0); ys.sh.material.opacity = b * (0.25 + 0.75 * yl / 0.42);
    ys.b.userData.mat.emissiveIntensity = lerp(0.55, 0.3, sink2);

    // pile  ("Wait." = everything snaps tight, dims and holds its breath; "Got one." = it collapses into her pill)
    const g = ei3(seg(t, tG - 0.1, tG + 0.2)), zf = eo5(seg(t, s[7] - 0.02, s[7] + 0.3));
    PILE.forEach((o, i) => {
      const k = seg(t, o.ts - 0.03, o.ts + 0.34), kp = eo5(k), ks = eo3(seg(t, o.ts - 0.03, o.ts + 0.26));
      let p = lv([0.3 + (o.me ? 1.3 : -1.3), -3.6, -3.4], o.p, kp), rz = o.rz * (1 + 1.6 * (1 - kp));
      PILE.forEach((q, j) => { if (j <= i) return; const e = eo3(seg(t, q.ts, q.ts + 0.4)); const dx = o.p[0] - q.p[0], dy = o.p[1] - q.p[1], LL = Math.hypot(dx, dy) || 1; const f = 0.34 / (j - i); p[0] += dx / LL * f * e; p[1] += dy / LL * f * e; p[2] -= 0.25 * e; rz += (i % 2 ? -1 : 1) * 0.045 * e; });
      const live = 1 - zf, sw = seg(t, T.s[6], s[7]);                              // restless while "Also full…" is spoken
      p[0] += (0.07 + 0.1 * sw) * Math.sin(1.9 * t + i * 2.1) * live; p[1] += (0.08 + 0.1 * sw) * Math.sin(1.5 * t + i * 1.3) * live; p[2] += 0.5 * sw * (i / 4); rz += (0.015 + 0.03 * sw) * Math.sin(2.3 * t + i) * live;
      { const PT = [[-1.15, 3.85, 0.8], [1.2, 3.1, 1.6], [0.35, 1.8, 2.3], [-0.75, -2.0, 3.0], [0.45, -3.35, 3.9]][i];   // "Wait.": the pile parts above/below her pill, inside the frame
        const pp = lv(PT, [PT[0] + 0.05 * Math.sin(1.1 * t + i), PT[1] + 0.05 * Math.sin(0.9 * t + i * 2), PT[2]], 1); p = lv(p, pp, zf); }
      p = lv(p, [GP[0], GP[1], GP[2] - 0.6], g);
      const sc = ks * o.sc * (1 - 0.16 * zf) * (1 - g);
      const m = o.b.userData.mat; m.color.copy(o.c0).multiplyScalar(1 - 0.72 * zf); m.emissiveIntensity = o.e0 * (1 - 0.86 * zf); o.b.userData.fm.opacity = 1 - 0.55 * zf;
      o.b.visible = sc > 0.004; o.b.position.set(...p); o.b.rotation.set(-0.08, o.ry * (1 - g), rz * (1 - 0.5 * zf)); o.b.scale.setScalar(Math.max(1e-3, sc));
    });

    // her pill: typing dots ("Wait.") -> "Got one." -> booking card. One body all the way.
    const q = eo3(seg(t, s[7] - 0.03, s[7] + 0.28)), am = seg(t, tG - 0.13, tG + 0.13), m = seg(t, tM, tM + 0.62), mp = eio(m);
    const fp = lv(GP, CP, mp); fp[1] += 0.06 * Math.sin(2 * t) * (1 - mp); fp[2] += 1.3 * Math.sin(Math.PI * mp);   // arc toward camera
    const land = eo5(seg(t, tM + 0.25, tM + 1.0));
    const chk = seg(t, tK, tK + 0.42), dip = Math.sin(Math.PI * seg(t, tK - 0.04, tK + 0.3));
    const m2 = seg(t, tX, s[9]), f = eio(m2);                                   // card -> logo tile: one body, lands on "OpenTable"
    mo.userData.update(am, m, chk, t, m2);
    const ov = 1 + 0.034 * Math.sin(Math.PI * eo3(seg(t, tM + 0.42, tM + 1.05)));   // soft single overshoot of the object on landing
    const cs = q * (1 + 0.06 * Math.sin(Math.PI * seg(t, tG - 0.13, tG + 0.3))) * (1 - 0.035 * dip) * ov * lerp(1, 0.9, f);
    const cpos = lv(fp, TP, f); cpos[1] += 0.06 * Math.sin(1.1 * t + 0.5) * land; cpos[0] += 0.05 * Math.sin(0.7 * t) * land;
    mo.position.set(...cpos);
    const R0 = [0.12, -0.3, 0.035];                                            // ONE tilt for pill, card and tile (no orientation jump)
    mo.rotation.set(R0[0] - 0.1 * Math.sin(Math.PI * mp) + 0.05 * Math.sin(0.8 * t + 0.4) * land,
                    R0[1] + 0.1 * Math.sin(0.55 * t + 0.3) * land + 0.12 * Math.sin(Math.PI * f),
                    R0[2] + 0.015 * Math.sin(0.9 * t) * land);
    mo.scale.setScalar(Math.max(1e-3, cs)); mo.visible = q > 0.002;
    // heart reply
    const h = eo3(seg(t, s[8] - 0.03, s[8] + 0.3)), hx = ei3(seg(t, tX - 0.12, tX + 0.2));
    const hp = lv([-1.25, -1.2, 8.9], [0, 0.4, 8.1], hx); hp[1] += 0.05 * Math.sin(1.6 * t);
    hrt.visible = h > 0.001 && hx < 0.999; hrt.position.set(...hp); hrt.rotation.set(-0.05, 0.28 + 0.4 * (1 - h), 0.1 + 0.03 * Math.sin(1.2 * t)); hrt.scale.setScalar(Math.max(1e-3, 1.25 * h * (1 - hx)));

    const ap = 0.2 * w2 * (1 - w3);
    return { C, ap, fb: 9.5 * w3 + 8 * seg(t, tG, tM), nearOn: t > tA3 + 0.1, farOn: phone.visible,
      focus: [ys.x, ys.y, ZF + 0.42] };
  }

  const V = (a) => new THREE.Vector3(...a);
  function render(t) {
    t = cl(t, 0, DUR);
    const st = state(t), C = st.C;
    scene.updateMatrixWorld(true);
    cam.fov = C.fov; cam.up.copy(V(C.up).normalize());
    const base = V(C.pos); cam.position.copy(base); cam.lookAt(V(C.look)); cam.updateMatrixWorld();
    const q0 = cam.quaternion.clone();
    const right = new THREE.Vector3(1, 0, 0).applyQuaternion(q0), up = new THREE.Vector3(0, 1, 0).applyQuaternion(q0), fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(q0);
    const fd = V(st.focus).sub(base).dot(fwd);
    const n = st.ap > 0.004 ? CFG.DOFN : 1;
    const fx = accF.getContext('2d'), nx = accN.getContext('2d');
    fx.clearRect(0, 0, OW, OH); nx.clearRect(0, 0, OW, OH);
    for (let i = 0; i < n; i++) {
      if (n > 1) {
        const r = st.ap * Math.sqrt((i + 0.5) / n), a = i * 2.39996 + 0.7, dx = r * Math.cos(a), dy = r * Math.sin(a);
        cam.position.copy(base).addScaledVector(right, dx).addScaledVector(up, dy); cam.quaternion.copy(q0);
        const pxw = 2 * fd * Math.tan(THREE.MathUtils.degToRad(C.fov / 2)) / OH;
        cam.setViewOffset(OW, OH, -dx / pxw, dy / pxw, OW, OH);
      } else cam.clearViewOffset();
      cam.updateProjectionMatrix();
      if (st.farOn) { phone.visible = true; near.visible = false; renderer.render(scene, cam); fx.globalCompositeOperation = n > 1 ? 'lighter' : 'source-over'; fx.globalAlpha = 1 / n; fx.drawImage(gl, 0, 0); }
      if (st.nearOn) { phone.visible = false; near.visible = true; renderer.render(scene, cam); nx.globalCompositeOperation = n > 1 ? 'lighter' : 'source-over'; nx.globalAlpha = 1 / n; nx.drawImage(gl, 0, 0); }
    }
    cam.clearViewOffset();
    // composite: drifting background -> far (baked blur) -> near
    ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1; ctx.filter = 'none';
    ctx.drawImage(bgC, -160 + 60 * Math.sin(0.33 * t), -190 + 70 * Math.sin(0.27 * t + 1));
    if (st.farOn) { ctx.filter = st.fb > 0.3 ? `blur(${st.fb.toFixed(2)}px) brightness(${(1 - 0.02 * st.fb).toFixed(3)})` : 'none'; ctx.drawImage(accF, 0, 0); ctx.filter = 'none'; }
    if (st.nearOn) ctx.drawImage(accN, 0, 0);
    const gx = glow.getContext('2d'); gx.filter = 'blur(28px) brightness(1.05)'; gx.drawImage(out, 0, 0);
    ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = 0.16; ctx.drawImage(glow, 0, 0);
    ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
  }
  return render;
}

function grain() {
  const c = document.getElementById('grain'), x = c.getContext('2d'), d = x.createImageData(c.width, c.height);
  let s = 1234567; const rnd = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (rnd() - 0.5) * 120; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
  x.putImageData(d, 0, 0);
}

let render = null, last = 0;
window.__chatRender = t => { last = t; if (render) render(t); };
window.__chatGo = logoImg => {
  if (render) return;
  try { grain(); render = build(logoImg); render(last); }
  catch (e) { console.error(e); const p = document.createElement('pre'); p.style.cssText = 'position:absolute;top:20px;left:20px;color:#f66;font-size:28px;z-index:9;white-space:pre-wrap;width:1000px'; p.textContent = String(e.stack || e); document.getElementById('root').appendChild(p); }
};
