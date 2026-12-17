// Screen to Flat — 5-beat stills (B1–B5), Linear unofficial spec ad.
// Own minimalist monitor design (no real display model copied) + own UI in the brand's spirit (not Linear's app UI).
import * as THREE from './three.module.js';

const OW = 1080, OH = 1920;
const ACC = '#5E6AD2', ACC2 = '#8B7CF6', INK = '#F4F4FA', MUTE = '#8A8CA6';   // slot colours (accent pair)
const F = (w, s) => `${w} ${s}px Geist, system-ui, sans-serif`;

/* monitor (own design): thin flat slab, uniform slim bezel, square-ish column + rounded plate foot */
const MW = 16, MH = 10, MD = 0.42, MR = 0.32, BZ = 0.26;
const SW = MW - 2 * BZ, SH = MH - 2 * BZ;
const TW = 1600, TH = Math.round(TW * SH / SW);
const ZF = MD / 2;

function rr(w, h, r, seg = 24) {
  const pts = [], c = [[w / 2 - r, -h / 2 + r, -Math.PI / 2], [w / 2 - r, h / 2 - r, 0], [-w / 2 + r, h / 2 - r, Math.PI / 2], [-w / 2 + r, -h / 2 + r, Math.PI]];
  for (const [cx, cy, a0] of c) for (let k = 0; k <= seg; k++) { const a = a0 + (k / seg) * Math.PI / 2; pts.push(new THREE.Vector2(cx + Math.cos(a) * r, cy + Math.sin(a) * r)); }
  const out = pts.filter((p, n) => n === 0 || p.distanceTo(pts[n - 1]) > 1e-4);
  if (out[0].distanceTo(out[out.length - 1]) < 1e-4) out.pop();
  return new THREE.Shape(out);
}
function flat(w, h, r) {
  const g = new THREE.ShapeGeometry(rr(w, h, r), 32);
  const p = g.attributes.position, uv = g.attributes.uv;
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + 0.5, p.getY(i) / h + 0.5);
  return g;
}
function slab(w, h, r, d, bv, mat) {
  const g = new THREE.ExtrudeGeometry(rr(w - 2 * bv, h - 2 * bv, Math.max(r - bv, 0.01)), { depth: d, bevelEnabled: true, bevelThickness: bv, bevelSize: bv, bevelSegments: 8, curveSegments: 28 });
  g.translate(0, 0, -d - bv);
  return new THREE.Mesh(g, mat);
}
function tex(c) { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; t.minFilter = THREE.LinearMipmapLinearFilter; return t; }
const grad = (x, x0, y0, x1, y1, a = ACC, b = ACC2) => { const g = x.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, a); g.addColorStop(1, b); return g; };

/* ---------- on-screen UI (own) : one card, a rising progress line, a marker ---------- */
function drawScreen() {
  const c = document.createElement('canvas'); c.width = TW; c.height = TH; const x = c.getContext('2d');
  const bg = x.createLinearGradient(0, 0, 0, TH); bg.addColorStop(0, '#12131F'); bg.addColorStop(1, '#0A0B13'); x.fillStyle = bg; x.fillRect(0, 0, TW, TH);
  const halo = x.createRadialGradient(TW * 0.72, TH * 0.32, 0, TW * 0.72, TH * 0.32, TW * 0.6); halo.addColorStop(0, 'rgba(94,106,210,.22)'); halo.addColorStop(1, 'rgba(94,106,210,0)');
  x.fillStyle = halo; x.fillRect(0, 0, TW, TH);
  // tiny top strip: three dots + mark
  for (let i = 0; i < 3; i++) { x.fillStyle = 'rgba(255,255,255,.14)'; x.beginPath(); x.arc(60 + i * 30, 52, 9, 0, 7); x.fill(); }
  // card
  const cx = 150, cy = 150, cw = TW - 300, ch = TH - 300;
  x.fillStyle = 'rgba(255,255,255,.035)'; x.beginPath(); x.roundRect(cx, cy, cw, ch, 36); x.fill();
  x.strokeStyle = 'rgba(255,255,255,.09)'; x.lineWidth = 2; x.stroke();
  x.textBaseline = 'alphabetic'; x.fillStyle = MUTE; x.font = F(500, 34); x.fillText('CYCLE 24', cx + 70, cy + 100);
  x.fillStyle = INK; x.font = F(500, 72); x.fillText('Issues shipped', cx + 70, cy + 186);
  x.textAlign = 'right'; x.font = F(500, 96); x.fillStyle = INK; x.fillText('92%', cx + cw - 70, cy + 186); x.textAlign = 'left';
  // chart
  const gx0 = cx + 70, gx1 = cx + cw - 70, gy0 = cy + ch - 90, gy1 = cy + 280;
  x.strokeStyle = 'rgba(255,255,255,.06)'; x.lineWidth = 2;
  for (let i = 0; i < 4; i++) { const y = gy1 + (gy0 - gy1) * i / 3; x.beginPath(); x.moveTo(gx0, y); x.lineTo(gx1, y); x.stroke(); }
  const P = [0, .05, .09, .2, .26, .34, .47, .55, .66, .74, .86, .92].map((v, i, a) => [gx0 + (gx1 - gx0) * i / (a.length - 1), gy0 - (gy0 - gy1) * v]);
  const path = () => { x.beginPath(); x.moveTo(P[0][0], P[0][1]); for (let i = 1; i < P.length; i++) { const [ax, ay] = P[i - 1], [bx, by] = P[i], mx = (ax + bx) / 2; x.bezierCurveTo(mx, ay, mx, by, bx, by); } };
  path(); x.lineTo(gx1, gy0); x.lineTo(gx0, gy0); x.closePath();
  const fill = x.createLinearGradient(0, gy1, 0, gy0); fill.addColorStop(0, 'rgba(110,110,240,.42)'); fill.addColorStop(1, 'rgba(110,110,240,0)'); x.fillStyle = fill; x.fill();
  x.save(); x.shadowColor = 'rgba(139,124,246,.9)'; x.shadowBlur = 24; path(); x.strokeStyle = grad(x, gx0, 0, gx1, 0, '#6E79F0', '#B3A8FF'); x.lineWidth = 7; x.lineCap = 'round'; x.stroke(); x.restore();
  const [mx, my] = P[P.length - 1];
  const glow = x.createRadialGradient(mx, my, 0, mx, my, 60); glow.addColorStop(0, 'rgba(180,170,255,.8)'); glow.addColorStop(1, 'rgba(180,170,255,0)'); x.fillStyle = glow; x.fillRect(mx - 60, my - 60, 120, 120);
  x.fillStyle = '#fff'; x.beginPath(); x.arc(mx, my, 13, 0, 7); x.fill();
  return c;
}

/* ---------- light-world UI card (own) ---------- */
function drawIssueCard(pw, ph) {
  const c = document.createElement('canvas'); c.width = pw * 2; c.height = ph * 2; const x = c.getContext('2d'); x.scale(2, 2);
  const g = x.createLinearGradient(0, 0, 0, ph); g.addColorStop(0, 'rgba(255,255,255,.97)'); g.addColorStop(1, 'rgba(246,244,255,.95)');
  x.fillStyle = g; x.beginPath(); x.roundRect(3, 3, pw - 6, ph - 6, 46); x.fill();
  const s = x.createLinearGradient(0, 0, pw * .4, ph); s.addColorStop(0, 'rgba(255,255,255,1)'); s.addColorStop(1, 'rgba(160,150,230,.55)');
  x.strokeStyle = s; x.lineWidth = 4; x.beginPath(); x.roundRect(4, 4, pw - 8, ph - 8, 44); x.stroke();
  x.textBaseline = 'middle';
  // header: small mark + label
  x.strokeStyle = ACC; x.lineWidth = 5; x.beginPath(); x.arc(70, 72, 16, 0, 7); x.stroke();
  x.fillStyle = ACC; x.beginPath(); x.moveTo(70, 72); x.arc(70, 72, 16, -Math.PI / 2, Math.PI * 0.9); x.closePath(); x.fill();
  x.fillStyle = '#6B6A85'; x.font = F(500, 38); x.fillText('New issue', 104, 73);
  x.fillStyle = '#1C1B2E'; x.font = F(500, 66); x.fillText('Ship onboarding v2', 52, 172);
  // chips
  const chip = (cx, t, dot) => { x.font = F(500, 40); const w = x.measureText(t).width + (dot ? 84 : 52); x.fillStyle = 'rgba(94,106,210,.10)'; x.beginPath(); x.roundRect(cx, 232, w, 70, 35); x.fill(); if (dot) { x.fillStyle = dot; x.beginPath(); x.arc(cx + 34, 267, 10, 0, 7); x.fill(); } x.fillStyle = '#3E3E5C'; x.fillText(t, cx + (dot ? 58 : 26), 268); return cx + w + 16; };
  let cx = chip(52, 'Cycle 24', '#5E6AD2'); chip(cx, 'High', '#F0806A');
  // button
  const bw = 220, bh = 84, bx = pw - 52 - bw, by = ph - 52 - bh;
  x.save(); x.shadowColor = 'rgba(94,106,210,.45)'; x.shadowBlur = 26; x.shadowOffsetY = 8;
  x.fillStyle = grad(x, bx, by, bx + bw, by + bh); x.beginPath(); x.roundRect(bx, by, bw, bh, 38); x.fill(); x.restore();
  x.fillStyle = '#fff'; x.font = F(500, 40); x.textAlign = 'center'; x.fillText('Create', bx + bw / 2, by + bh / 2 + 1); x.textAlign = 'left';
  return { c, btn: [(bx + bw / 2) / pw, (by + bh / 2) / ph] };
}
function drawChip(pw, ph) {
  const c = document.createElement('canvas'); c.width = pw * 2; c.height = ph * 2; const x = c.getContext('2d'); x.scale(2, 2);
  x.fillStyle = grad(x, 0, 0, pw, ph); x.beginPath(); x.roundRect(2, 2, pw - 4, ph - 4, ph / 2 - 2); x.fill();
  x.strokeStyle = 'rgba(255,255,255,.45)'; x.lineWidth = 3; x.beginPath(); x.roundRect(4, 4, pw - 8, ph - 8, ph / 2 - 4); x.stroke();
  const cy = ph / 2; x.fillStyle = 'rgba(255,255,255,.95)'; x.beginPath(); x.arc(62, cy, 32, 0, 7); x.fill();
  x.strokeStyle = ACC; x.lineWidth = 7; x.lineCap = 'round'; x.lineJoin = 'round'; x.beginPath(); x.moveTo(47, cy + 1); x.lineTo(58, cy + 12); x.lineTo(78, cy - 11); x.stroke();
  x.fillStyle = '#fff'; x.font = F(500, 46); x.textBaseline = 'middle'; x.fillText('Added to Cycle 24', 112, cy + 1);
  return c;
}


/* ---------- flat card faces (stack / carousel) ---------- */
const KW = 1300, KH = 680;
function cardBase(x, dim) {
  const g = x.createLinearGradient(0, 0, 0, KH); g.addColorStop(0, '#1A1B2E'); g.addColorStop(1, '#0E0F1B');
  x.fillStyle = g; x.beginPath(); x.roundRect(3, 3, KW - 6, KH - 6, 44); x.fill();
  const s = x.createLinearGradient(0, 0, KW * 0.35, KH); s.addColorStop(0, 'rgba(255,255,255,.55)'); s.addColorStop(0.5, 'rgba(255,255,255,.07)'); s.addColorStop(1, 'rgba(160,150,255,.40)');
  x.strokeStyle = s; x.lineWidth = 4; x.beginPath(); x.roundRect(5, 5, KW - 10, KH - 10, 42); x.stroke();
}
function dimOver(x, dim) { if (!dim) return; x.fillStyle = `rgba(14,14,30,${dim})`; x.beginPath(); x.roundRect(3, 3, KW - 6, KH - 6, 44); x.fill(); }
function drawStatCard(screenCanvas, dim) {        // the screen's own card, lifted out 1:1 (match cut)
  const c = document.createElement('canvas'); c.width = KW; c.height = KH; const x = c.getContext('2d');
  cardBase(x);
  x.save(); x.beginPath(); x.roundRect(3, 3, KW - 6, KH - 6, 44); x.clip();
  x.drawImage(screenCanvas, 150, 150, KW, TH - 300, 0, 0, KW, KH); x.restore();
  const s = x.createLinearGradient(0, 0, KW * 0.35, KH); s.addColorStop(0, 'rgba(255,255,255,.55)'); s.addColorStop(0.5, 'rgba(255,255,255,.07)'); s.addColorStop(1, 'rgba(160,150,255,.40)');
  x.strokeStyle = s; x.lineWidth = 4; x.beginPath(); x.roundRect(5, 5, KW - 10, KH - 10, 42); x.stroke();
  dimOver(x, dim); return c;
}
function drawPlanCard(dim) {
  const c = document.createElement('canvas'); c.width = KW; c.height = KH; const x = c.getContext('2d'); cardBase(x);
  x.textBaseline = 'alphabetic'; x.fillStyle = MUTE; x.font = F(500, 34); x.fillText('PLAN', 70, 100);
  x.fillStyle = INK; x.font = F(500, 72); x.fillText('Q1 roadmap', 70, 186);
  const rows = [[0.00, 0.38], [0.18, 0.62], [0.42, 0.78], [0.60, 1.0]];
  rows.forEach(([a, b], i) => { const y = 270 + i * 86, x0 = 70 + (KW - 140) * a, x1 = 70 + (KW - 140) * b;
    x.fillStyle = 'rgba(255,255,255,.05)'; x.beginPath(); x.roundRect(70, y, KW - 140, 50, 25); x.fill();
    x.fillStyle = grad(x, x0, 0, x1, 0, i % 2 ? '#7C83F0' : ACC, ACC2); x.globalAlpha = 0.95 - i * 0.12; x.beginPath(); x.roundRect(x0, y, x1 - x0, 50, 25); x.fill(); x.globalAlpha = 1; });
  x.strokeStyle = 'rgba(255,255,255,.55)'; x.lineWidth = 3; x.setLineDash([8, 10]); x.beginPath(); x.moveTo(70 + (KW - 140) * 0.5, 250); x.lineTo(70 + (KW - 140) * 0.5, 630); x.stroke(); x.setLineDash([]);
  dimOver(x, dim); return c;
}
function drawShipCard(dim) {
  const c = document.createElement('canvas'); c.width = KW; c.height = KH; const x = c.getContext('2d'); cardBase(x);
  x.textBaseline = 'alphabetic'; x.fillStyle = MUTE; x.font = F(500, 34); x.fillText('SHIP', 70, 100);
  x.fillStyle = INK; x.font = F(500, 72); x.fillText('v2.4 released', 70, 186);
  const cx = KW / 2, cy = 440;
  const gl = x.createRadialGradient(cx, cy, 0, cx, cy, 230); gl.addColorStop(0, 'rgba(139,124,246,.55)'); gl.addColorStop(1, 'rgba(139,124,246,0)'); x.fillStyle = gl; x.fillRect(cx - 230, cy - 230, 460, 460);
  x.fillStyle = grad(x, cx - 90, cy - 90, cx + 90, cy + 90); x.beginPath(); x.arc(cx, cy, 92, 0, 7); x.fill();
  x.strokeStyle = '#fff'; x.lineWidth = 16; x.lineCap = 'round'; x.lineJoin = 'round'; x.beginPath(); x.moveTo(cx - 40, cy + 2); x.lineTo(cx - 10, cy + 32); x.lineTo(cx + 44, cy - 30); x.stroke();
  x.font = F(500, 40); const t = 'Live'; const w = x.measureText(t).width + 86; x.fillStyle = 'rgba(94,106,210,.22)'; x.beginPath(); x.roundRect(KW - 70 - w, 132, w, 70, 35); x.fill();
  x.fillStyle = '#8EF0B4'; x.beginPath(); x.arc(KW - 70 - w + 36, 167, 10, 0, 7); x.fill(); x.fillStyle = INK; x.fillText(t, KW - 70 - w + 58, 181);
  dimOver(x, dim); return c;
}

/* ---------- environment + backgrounds ---------- */
function envScene() {
  const s = new THREE.Scene();
  s.add(new THREE.Mesh(new THREE.BoxGeometry(80, 80, 80), new THREE.MeshBasicMaterial({ color: 0x05050a, side: THREE.BackSide })));
  const box = (w, h, pos, col, k, roll = 0) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(...pos); m.lookAt(0, 0, 0); m.rotateZ(roll); s.add(m); };
  box(34, 10, [0, 34, 6], '#ffffff', 9);           // top softbox
  box(6, 50, [-34, 4, 14], '#e6e8ff', 12);         // left cool strip
  box(5, 46, [34, 0, 8], '#8b7cf6', 16);           // right violet strip
  box(40, 8, [0, -34, 10], '#5e6ad2', 4);          // floor bounce
  box(3, 50, [-12, 0, -36], '#ffffff', 8);         // back rim
  box(1.6, 50, [-26, -4, 24], '#dfe4ff', 8, 0.35); // streak
  return s;
}
function bgDark(cx, cy, k = 1) {
  const c = document.createElement('canvas'); c.width = OW; c.height = OH; const x = c.getContext('2d');
  x.fillStyle = '#05050B'; x.fillRect(0, 0, OW, OH);
  const g = (gx, gy, r, col) => { const q = x.createRadialGradient(gx, gy, 0, gx, gy, r); q.addColorStop(0, col); q.addColorStop(1, col.replace(/,[\d.]+\)$/, ',0)')); x.fillStyle = q; x.fillRect(0, 0, OW, OH); };
  g(cx, cy, 760 * k, 'rgba(76,86,230,.62)'); g(cx + 180, cy - 260, 520 * k, 'rgba(139,124,246,.42)'); g(cx - 260, cy + 720, 700, 'rgba(120,40,170,.32)'); g(cx, cy, 330 * k, 'rgba(150,160,255,.35)');
  return c;
}
function bgLight(mix) {        // mix 0 = full pastel; 1 = mostly indigo core (transition)
  const c = document.createElement('canvas'); c.width = OW; c.height = OH; const x = c.getContext('2d');
  const base = x.createLinearGradient(0, 0, 0, OH); base.addColorStop(0, '#EEEBFC'); base.addColorStop(1, '#DCD8F6'); x.fillStyle = base; x.fillRect(0, 0, OW, OH);
  const g = (gx, gy, r, col) => { const q = x.createRadialGradient(gx, gy, 0, gx, gy, r); q.addColorStop(0, col); q.addColorStop(1, col.replace(/,[\d.]+\)$/, ',0)')); x.fillStyle = q; x.fillRect(0, 0, OW, OH); };
  g(820, 380, 760, 'rgba(180,200,255,.75)'); g(180, 1500, 820, 'rgba(214,180,250,.75)'); g(540, 980, 600, 'rgba(255,255,255,.55)');
  if (mix > 0) {
    const q = x.createRadialGradient(540, 960, 0, 540, 960, 1150); q.addColorStop(0, `rgba(14,14,36,${mix})`); q.addColorStop(0.45, `rgba(52,56,150,${mix * 0.8})`); q.addColorStop(1, 'rgba(120,120,220,0)');
    x.fillStyle = q; x.fillRect(0, 0, OW, OH);
    const h = x.createRadialGradient(540, 960, 0, 540, 960, 520); h.addColorStop(0, `rgba(110,120,255,${mix * 0.55})`); h.addColorStop(1, 'rgba(110,120,255,0)'); x.fillStyle = h; x.fillRect(0, 0, OW, OH);
  }
  return c;
}
function radialTex(inner, outer, sx = 1, sy = 1) {
  const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d');
  const sm = Math.max(sx, sy); sx /= sm; sy /= sm; x.save(); x.translate(256, 256); x.scale(sx, sy); const q = x.createRadialGradient(0, 0, 0, 0, 0, 256); q.addColorStop(0, inner); q.addColorStop(1, outer); x.fillStyle = q; x.fillRect(-256 / sx, -256 / sy, 512 / sx, 512 / sy); x.restore();
  return new THREE.CanvasTexture(c);
}
function wordPlane(t, size, glow) {
  const c = document.createElement('canvas'); const x = c.getContext('2d'); x.font = F(500, size);
  const tw = Math.ceil(x.measureText(t).width) + size; c.width = tw; c.height = Math.ceil(size * 1.8);
  x.font = F(500, size); x.textBaseline = 'middle'; x.textAlign = 'center';
  if (glow) { x.shadowColor = glow; x.shadowBlur = size * 0.35; }
  x.fillStyle = '#FFFFFF'; x.fillText(t, tw / 2, c.height / 2 + size * 0.03);
  const k = 0.012;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(tw * k, c.height * k), new THREE.MeshBasicMaterial({ map: tex(c), transparent: true, toneMapped: false, depthWrite: false, depthTest: false }));
  m.renderOrder = 10; return m;
}

function build(logoImg) {
  const gl = document.createElement('canvas'); gl.width = OW; gl.height = OH;
  const renderer = new THREE.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(OW, OH, false);
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
  const scene = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(envScene(), 0.02).texture;

  const dyn = []; const add = (o, parent) => { (parent || scene).add(o); dyn.push(o); return o; };
  const screenCanvas = drawScreen(); const screenTex = tex(screenCanvas);

  /* monitor */
  const mon = add(new THREE.Group());
  const metal = new THREE.MeshPhysicalMaterial({ color: 0x5a5d6c, metalness: 1, roughness: 0.28, envMapIntensity: 1.6 });
  const bt = 0.08;
  const bodyG = new THREE.ExtrudeGeometry(rr(MW - 2 * bt, MH - 2 * bt, MR - bt), { depth: MD - 2 * bt, bevelEnabled: true, bevelThickness: bt, bevelSize: bt, bevelSegments: 6, curveSegments: 24 });
  bodyG.translate(0, 0, -(MD - 2 * bt) / 2); mon.add(new THREE.Mesh(bodyG, metal));
  const glassBlack = new THREE.MeshPhysicalMaterial({ color: 0x020204, roughness: 0.05, clearcoat: 1, clearcoatRoughness: 0.03 });
  const front = new THREE.Mesh(flat(MW - 0.1, MH - 0.1, MR - 0.05), glassBlack); front.position.z = ZF + 0.004; mon.add(front);
  const screen = new THREE.Mesh(flat(SW, SH, 0.06), new THREE.MeshBasicMaterial({ map: screenTex, toneMapped: false })); screen.position.z = ZF + 0.01; mon.add(screen);
  const refl = new THREE.Mesh(flat(MW - 0.1, MH - 0.1, MR - 0.05), new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: 1, roughness: 0.04, transparent: true, opacity: 0.06, blending: THREE.AdditiveBlending, depthWrite: false }));
  refl.position.z = ZF + 0.02; mon.add(refl);
  // stand: flat column behind + rounded plate foot
  const colH = 6.2;
  const col = slab(2.0, colH, 0.18, 0.22, 0.06, metal); col.position.set(0, -MH / 2 - colH / 2 + 2.4, -ZF - 0.02); mon.add(col);
  const footY = -MH / 2 - colH + 2.4;
  const foot = slab(6.4, 3.4, 1.0, 0.12, 0.06, metal); foot.rotation.x = -Math.PI / 2; foot.position.set(0, footY + 0.0, -0.3 + 1.7 - 1.7); mon.add(foot);
  foot.position.z = -ZF - 0.1;   // plate centred under the column
  // desk (fades out), light pool, contact shadow
  const deskA = (() => { const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d'); const q = x.createRadialGradient(256, 256, 0, 256, 256, 256); q.addColorStop(0, '#fff'); q.addColorStop(0.22, '#fff'); q.addColorStop(0.62, '#555'); q.addColorStop(1, '#000'); x.fillStyle = q; x.fillRect(0, 0, 512, 512); return new THREE.CanvasTexture(c); })();
  const desk = new THREE.Mesh(new THREE.PlaneGeometry(60, 40), new THREE.MeshPhysicalMaterial({ color: 0x06060c, roughness: 0.45, clearcoat: 0.5, clearcoatRoughness: 0.2, alphaMap: deskA, transparent: true, envMapIntensity: 0.12 }));
  desk.rotation.x = -Math.PI / 2; desk.position.y = footY - 0.19; mon.add(desk);
  const pool = new THREE.Mesh(new THREE.PlaneGeometry(26, 14), new THREE.MeshBasicMaterial({ map: radialTex('rgba(110,120,255,.55)', 'rgba(110,120,255,0)'), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  pool.rotation.x = -Math.PI / 2; pool.position.set(0, footY - 0.17, 3.5); mon.add(pool);
  const cshadow = new THREE.Mesh(new THREE.PlaneGeometry(10, 5.5), new THREE.MeshBasicMaterial({ map: radialTex('rgba(0,0,0,.85)', 'rgba(0,0,0,0)'), transparent: true, depthWrite: false }));
  cshadow.rotation.x = -Math.PI / 2; cshadow.position.set(0, footY - 0.175, -ZF - 0.1); mon.add(cshadow);
  // back glow behind monitor (screen light on the wall)
  const backGlow = new THREE.Mesh(new THREE.PlaneGeometry(40, 30), new THREE.MeshBasicMaterial({ map: radialTex('rgba(90,100,240,.55)', 'rgba(90,100,240,0)'), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  backGlow.position.set(0, 1, -8); mon.add(backGlow);
  const envBits = [desk, pool, cshadow, backGlow];

  /* words */
  const words = [['Plan.', [-4.6, 8.6, 5.0]], ['Build.', [5.2, 6.6, 8.5]], ['Ship.', [-4.7, -6.9, 13]]].map(([t, p]) => { const m = add(wordPlane(t, 190, 'rgba(140,150,255,.85)')); m.userData.p = p; return m; });

  /* B3 card: the monitor collapsed into a dark glass card carrying the screen */
  const card = add(new THREE.Group());
  const cardMat = new THREE.MeshPhysicalMaterial({ color: 0x15152a, roughness: 0.14, metalness: 0.3, clearcoat: 1, clearcoatRoughness: 0.05, envMapIntensity: 1.3 });
  card.add(slab(MW, MH, 0.9, 0.34, 0.14, cardMat));
  const cface = new THREE.Mesh(flat(MW - 0.5, MH - 0.5, 0.7), new THREE.MeshBasicMaterial({ map: screenTex, toneMapped: false })); cface.position.z = 0.006; card.add(cface);
  const cEdge = document.createElement('canvas'); cEdge.width = 1600; cEdge.height = 1000; { const x = cEdge.getContext('2d'); const s = x.createLinearGradient(0, 0, 500, 1000); s.addColorStop(0, 'rgba(255,255,255,.75)'); s.addColorStop(.5, 'rgba(255,255,255,.08)'); s.addColorStop(1, 'rgba(160,150,255,.5)'); x.strokeStyle = s; x.lineWidth = 7; x.beginPath(); x.roundRect(6, 6, 1588, 988, 80); x.stroke(); }
  const cedge = new THREE.Mesh(flat(MW, MH, 0.9), new THREE.MeshBasicMaterial({ map: tex(cEdge), transparent: true, toneMapped: false, depthWrite: false })); cedge.position.z = 0.012; card.add(cedge);


  /* flat stack (front-facing, no tilt) */
  const fk = 0.0069;
  const flatCard = (canvas, z) => { const g = new THREE.Group();
    g.add(slab(KW * fk, KH * fk, 44 * fk, 0.12, 0.05, new THREE.MeshPhysicalMaterial({ color: 0x14152a, roughness: 0.2, clearcoat: 1, envMapIntensity: 0.8 })));
    const f = new THREE.Mesh(new THREE.PlaneGeometry(KW * fk, KH * fk), new THREE.MeshBasicMaterial({ map: tex(canvas), transparent: true, toneMapped: false, depthWrite: false })); f.position.z = 0.006; g.add(f);
    const sh = new THREE.Mesh(new THREE.PlaneGeometry(KW * fk * 1.4, KH * fk * 1.9), new THREE.MeshBasicMaterial({ map: radialTex('rgba(60,50,140,.38)', 'rgba(60,50,140,0)', 1.5, 1), transparent: true, depthWrite: false, toneMapped: false })); sh.position.set(0, -0.55, -0.9); g.add(sh);
    return add(g); };
  const stStat = flatCard(drawStatCard(screenCanvas, 0)), stPlan = flatCard(drawPlanCard(0.38)), stShip = flatCard(drawShipCard(0.38));

  /* B4 light world: issue card, cursor, result chip */
  const IW = 900, IH = 430, k4 = 0.0100;
  const issue = add(new THREE.Group());
  const whiteMat = new THREE.MeshPhysicalMaterial({ color: 0xf4f2ff, roughness: 0.25, clearcoat: 1, clearcoatRoughness: 0.08, emissive: 0xd8d4f4, emissiveIntensity: 0.55, envMapIntensity: 0.7 });
  issue.add(slab(IW * k4, IH * k4, 46 * k4, 0.22, 0.09, whiteMat));
  const ic = drawIssueCard(IW, IH);
  const iface = new THREE.Mesh(new THREE.PlaneGeometry(IW * k4, IH * k4), new THREE.MeshBasicMaterial({ map: tex(ic.c), transparent: true, toneMapped: false, depthWrite: false })); iface.position.z = 0.006; issue.add(iface);
  const ishadow = new THREE.Mesh(new THREE.PlaneGeometry(IW * k4 * 1.5, IH * k4 * 1.9), new THREE.MeshBasicMaterial({ map: radialTex('rgba(70,60,150,.32)', 'rgba(70,60,150,0)', 1, 1.6), transparent: true, depthWrite: false, toneMapped: false }));
  ishadow.position.set(0.5, -0.9, -1.4); issue.add(ishadow);
  const CW = 640, CH = 120;
  const chip = add(new THREE.Group());
  const chipMat = new THREE.MeshPhysicalMaterial({ color: 0x6a6ee0, roughness: 0.25, clearcoat: 1, emissive: 0x4a4fc8, emissiveIntensity: 0.6 });
  chip.add(slab(CW * k4, CH * k4, (CH / 2) * k4, 0.16, 0.07, chipMat));
  const chface = new THREE.Mesh(new THREE.PlaneGeometry(CW * k4, CH * k4), new THREE.MeshBasicMaterial({ map: tex(drawChip(CW, CH)), transparent: true, toneMapped: false, depthWrite: false })); chface.position.z = 0.006; chip.add(chface);
  const chs = new THREE.Mesh(new THREE.PlaneGeometry(CW * k4 * 1.4, CH * k4 * 2.4), new THREE.MeshBasicMaterial({ map: radialTex('rgba(80,70,190,.35)', 'rgba(80,70,190,0)', 1, 2.2), transparent: true, depthWrite: false, toneMapped: false })); chs.position.set(0.3, -0.5, -1.0); chip.add(chs);
  // cursor (own arrow)
  const ar = new THREE.Shape([[0, 0], [0, -1.0], [0.26, -0.76], [0.44, -1.16], [0.6, -1.09], [0.42, -0.7], [0.76, -0.7]].map(([a, b]) => new THREE.Vector2(a, b)));
  const cg = new THREE.ExtrudeGeometry(ar, { depth: 0.08, bevelEnabled: true, bevelThickness: 0.035, bevelSize: 0.035, bevelSegments: 4 });
  const cursor = add(new THREE.Group());
  cursor.add(new THREE.Mesh(cg, [new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.2, clearcoat: 1, emissive: 0xffffff, emissiveIntensity: 0.35 }), new THREE.MeshPhysicalMaterial({ color: 0x1d1b30, roughness: 0.4 })]));
  const curs = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 1.9), new THREE.MeshBasicMaterial({ map: radialTex('rgba(40,30,90,.45)', 'rgba(40,30,90,0)'), transparent: true, depthWrite: false, toneMapped: false })); curs.position.set(0.55, -0.8, -0.6); cursor.add(curs);
  // click ring
  const ring = add(new THREE.Mesh(new THREE.RingGeometry(0.42, 0.5, 64), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.7, toneMapped: false, depthWrite: false })));

  /* B5 logo plane (Jan-supplied file, drawn unchanged) */
  const lc = document.createElement('canvas'); const LW = 1400; lc.width = LW; lc.height = Math.round(LW * logoImg.height / logoImg.width) || 350;
  lc.getContext('2d').drawImage(logoImg, 0, 0, lc.width, lc.height);
  const lk = 10.2 / LW;
  const logo = add(new THREE.Mesh(new THREE.PlaneGeometry(LW * lk, lc.height * lk), new THREE.MeshBasicMaterial({ map: tex(lc), transparent: true, toneMapped: false, depthWrite: false })));
  const halo = add(new THREE.Mesh(new THREE.PlaneGeometry(22, 12), new THREE.MeshBasicMaterial({ map: radialTex('rgba(255,255,255,.75)', 'rgba(255,255,255,0)', 1.8, 1), transparent: true, depthWrite: false, toneMapped: false })));

  const cam = new THREE.PerspectiveCamera(30, OW / OH, 0.1, 400);
  const key = new THREE.DirectionalLight(0xffffff, 1.5); key.position.set(-8, 12, 16); scene.add(key);
  const rim = new THREE.DirectionalLight(0x9a8cff, 1.6); rim.position.set(12, 4, -10); scene.add(rim);

  const shots = {
    c1() {   // B1 hero: own monitor on a dark desk, small rising chart on screen
      scene.background = tex(bgDark(560, 860)); mon.visible = true; envBits.forEach(o => { o.visible = true; });
      mon.position.set(0, 0, 0); mon.rotation.set(0, -0.32, 0);
      return { pos: [7.5, 4.6, 64], look: [0.6, -2.0, 0], fov: 30, ap: 0.12, n: 16, focus: [0, 0, 1], vig: 0.55 };
    },
    c2() {   // B2 Plan. Build. Ship. floating in depth around it
      scene.background = tex(bgDark(540, 900)); mon.visible = true; envBits.forEach(o => { o.visible = true; });
      mon.position.set(0, 0, 0); mon.rotation.set(0, -0.2, 0);
      words.forEach(w => { w.visible = true; w.position.set(...w.userData.p); w.rotation.set(0, -0.12, 0); });
      return { pos: [3.6, 2.4, 70], look: [0.3, -0.8, 0], fov: 30, ap: 0.1, n: 14, focus: [0, 0, 5], vig: 0.55 };
    },
    c3() {   // B3 push into the screen, straight on; the studio dissolves into pastel
      scene.background = tex(bgLight(0.7)); mon.visible = true; envBits.forEach(o => { o.visible = false; }); backGlow.visible = true;
      mon.position.set(0, 0, 0); mon.rotation.set(0, 0, 0);
      return { pos: [0, 0.15, 47], look: [0, 0.15, 0], fov: 30, ap: 0.0, n: 1, focus: [0, 0, 0], vig: 0 };
    },
    c4() {   // B4 match cut: the screen's card is now a flat card; Plan + Ship cards slide out of it (vertical stack)
      scene.background = tex(bgLight(0.18));
      stStat.visible = true; stStat.position.set(0, 0, 0); stStat.rotation.set(0, 0, 0); stStat.scale.setScalar(1);
      stPlan.visible = true; stPlan.position.set(0, 5.6, -1.8); stPlan.rotation.set(0, 0, 0); stPlan.scale.setScalar(0.84);
      stShip.visible = true; stShip.position.set(0, -5.6, -1.8); stShip.rotation.set(0, 0, 0); stShip.scale.setScalar(0.84);
      return { pos: [0, 0, 40], look: [0, 0, 0], fov: 30, ap: 0.22, n: 14, focus: [0, 0, 0], vig: 0 };
    },
    c5() {   // B5 stack rolls; centre is the action card: cursor clicks Create, result chip slides out below
      scene.background = tex(bgLight(0));
      issue.visible = true; issue.position.set(0, 1.3, 0); issue.rotation.set(0, 0, 0);
      issue.updateMatrixWorld(true);
      const bp = new THREE.Vector3((ic.btn[0] - 0.5) * IW * k4, (0.5 - ic.btn[1]) * IH * k4, 0.02).applyMatrix4(issue.matrixWorld);
      cursor.visible = true; cursor.position.copy(bp).add(new THREE.Vector3(0.98, -0.42, 0.6)); cursor.rotation.set(0, 0, 0); cursor.scale.setScalar(1.15);
      ring.visible = true; ring.position.copy(bp).add(new THREE.Vector3(0.98, -0.42, 0.3)); ring.rotation.set(0, 0, 0); ring.scale.setScalar(0.55);
      chip.visible = true; chip.position.set(0, -2.05, 0.4); chip.rotation.set(0, 0, 0);
      return { pos: [0, 0, 40], look: [0, 0, 0], fov: 30, ap: 0.0, n: 1, focus: [0, 0, 0], vig: 0 };
    },
    c6() {   // B6 end: Linear logo centred (Jan's file, unchanged)
      scene.background = tex(bgLight(0));
      logo.visible = true; logo.position.set(0, 0, 0); logo.rotation.set(0, 0, 0);
      halo.visible = true; halo.position.set(0, 0, -0.5);
      return { pos: [0, 0, 48], look: [0, 0, 0], fov: 30, ap: 0.0, n: 1, focus: [0, 0, 0], vig: 0 };
    },
  };

  function shoot(name, out) {
    dyn.forEach(o => { o.visible = false; });
    const s = shots[name](); const ctx = out.getContext('2d');
    scene.updateMatrixWorld(true);
    cam.fov = s.fov; cam.up.set(0, 1, 0);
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
      const jx = s.n > 1 ? (((i * 7) % 5) / 5 - 0.4) : 0, jy = s.n > 1 ? (((i * 3) % 7) / 7 - 0.43) : 0;
      cam.setViewOffset(OW, OH, -dx / pxw + jx, dy / pxw + jy, OW, OH);
      cam.updateProjectionMatrix();
      renderer.render(scene, cam);
      ctx.globalAlpha = 1 / (i + 1); ctx.drawImage(gl, 0, 0);
    }
    cam.clearViewOffset(); ctx.globalAlpha = 1;
    const t = document.createElement('canvas'); t.width = OW; t.height = OH; const tc2 = t.getContext('2d');
    tc2.filter = 'blur(30px) brightness(1.05)'; tc2.drawImage(out, 0, 0);
    ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = s.vig ? 0.18 : 0.08; ctx.drawImage(t, 0, 0);
    ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
    if (s.vig) { const v = ctx.createRadialGradient(OW / 2, OH * 0.48, OH * 0.28, OW / 2, OH * 0.48, OH * 0.62); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${s.vig})`); ctx.fillStyle = v; ctx.fillRect(0, 0, OW, OH); }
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
function fail(e) { document.title = 'ERR ' + e.message; console.error(e); const p = document.createElement('pre'); p.style.cssText = 'position:absolute;top:20px;left:20px;color:#f66;font-size:28px;z-index:9;white-space:pre-wrap;width:1000px'; p.textContent = String(e.stack || e); document.getElementById('root').appendChild(p); }
function go() {
  if (done) return; done = true;
  const img = new Image();
  img.onload = () => { try { grain(); build(img); } catch (e) { fail(e); } };
  img.onerror = () => fail(new Error('logo load failed'));
  img.src = 'assets/linear_logo.svg';
}
window.__screenGo = go;
