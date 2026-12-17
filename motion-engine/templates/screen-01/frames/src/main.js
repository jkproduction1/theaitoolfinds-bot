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
/* =====================================================================================
   ROUND 3: B1/B2 = own monitor on a real desk in a daylit room (window light + frame shadow);
   B3–B7 = flat, front-facing glass world on a pastel gradient (2D, drawn like real glass).
   ===================================================================================== */

/* ---------- room textures ---------- */
function woodTex() {
  const c = document.createElement('canvas'); c.width = 2048; c.height = 1024; const x = c.getContext('2d');
  x.fillStyle = '#D9C4A4'; x.fillRect(0, 0, 2048, 1024);
  let s = 99; const rnd = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  for (let i = 0; i < 900; i++) { const y = rnd() * 1024, h = 0.6 + rnd() * 2.6; x.fillStyle = `rgba(${150 + rnd() * 30},${110 + rnd() * 25},${70 + rnd() * 20},${0.05 + rnd() * 0.12})`; x.fillRect(0, y, 2048, h); }
  for (let p = 0; p < 6; p++) { const y = p * (1024 / 6); x.fillStyle = 'rgba(120,90,60,.10)'; x.fillRect(0, y, 2048, 2); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 16; return t;
}
function plasterTex() {
  const c = document.createElement('canvas'); c.width = c.height = 1024; const x = c.getContext('2d'); const d = x.createImageData(1024, 1024);
  let s = 7; const rnd = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  for (let i = 0; i < d.data.length; i += 4) { const v = 236 + (rnd() - 0.5) * 7; d.data[i] = v; d.data[i + 1] = v - 4; d.data[i + 2] = v - 11; d.data[i + 3] = 255; }
  x.putImageData(d, 0, 0);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
}
function roomEnv() {   // bright interior for reflections: warm walls, one big window on the left
  const s = new THREE.Scene();
  s.add(new THREE.Mesh(new THREE.BoxGeometry(80, 80, 80), new THREE.MeshBasicMaterial({ color: new THREE.Color('#d9d2c6').multiplyScalar(0.55), side: THREE.BackSide })));
  const box = (w, h, pos, col, k) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(...pos); m.lookAt(0, 0, 0); s.add(m); };
  box(26, 30, [-38, 8, 14], '#fff4e2', 5);      // window
  box(60, 20, [0, 38, 0], '#ffffff', 1.2);       // ceiling bounce
  box(60, 20, [0, -38, 0], '#c9b08e', 0.7);      // desk bounce
  return s;
}
function inkWord(t, size) {     // dark ink word with a soft contact-like drop shadow (for the light room)
  const c = document.createElement('canvas'); const x = c.getContext('2d'); x.font = F(500, size);
  const tw = Math.ceil(x.measureText(t).width) + size * 1.2; c.width = tw; c.height = Math.ceil(size * 2.0);
  x.font = F(500, size); x.textBaseline = 'middle'; x.textAlign = 'center';
  x.shadowColor = 'rgba(60,45,30,.28)'; x.shadowBlur = size * 0.18; x.shadowOffsetY = size * 0.08;
  x.fillStyle = '#1D1C2B'; x.fillText(t, tw / 2, c.height / 2);
  const k = 0.012;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(tw * k, c.height * k), new THREE.MeshBasicMaterial({ map: tex(c), transparent: true, toneMapped: false, depthWrite: false, depthTest: false }));
  m.renderOrder = 10; return m;
}

/* ---------- 3D: B1, B2 ---------- */
function build3D() {
  const gl = document.createElement('canvas'); gl.width = OW; gl.height = OH;
  const renderer = new THREE.WebGLRenderer({ canvas: gl, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(OW, OH, false);
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.18;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
  const scene = new THREE.Scene(); scene.background = new THREE.Color('#cfc7bb');
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(roomEnv(), 0.03).texture;

  const mon = new THREE.Group(); scene.add(mon);
  const metal = new THREE.MeshPhysicalMaterial({ color: 0x55585f, metalness: 1, roughness: 0.3, envMapIntensity: 1.2 });
  const bt = 0.08;
  const bodyG = new THREE.ExtrudeGeometry(rr(MW - 2 * bt, MH - 2 * bt, MR - bt), { depth: MD - 2 * bt, bevelEnabled: true, bevelThickness: bt, bevelSize: bt, bevelSegments: 6, curveSegments: 24 });
  bodyG.translate(0, 0, -(MD - 2 * bt) / 2);
  const body = new THREE.Mesh(bodyG, metal); body.castShadow = true; mon.add(body);
  const front = new THREE.Mesh(flat(MW - 0.1, MH - 0.1, MR - 0.05), new THREE.MeshPhysicalMaterial({ color: 0x020204, roughness: 0.05, clearcoat: 1, clearcoatRoughness: 0.03 })); front.position.z = ZF + 0.004; mon.add(front);
  const screen = new THREE.Mesh(flat(SW, SH, 0.06), new THREE.MeshBasicMaterial({ map: tex(drawScreen()), toneMapped: false })); screen.position.z = ZF + 0.01; mon.add(screen);
  const refl = new THREE.Mesh(flat(MW - 0.1, MH - 0.1, MR - 0.05), new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: 1, roughness: 0.05, transparent: true, opacity: 0.07, blending: THREE.AdditiveBlending, depthWrite: false }));
  refl.position.z = ZF + 0.02; mon.add(refl);
  const colH = 6.2;
  const col = slab(2.0, colH, 0.18, 0.22, 0.06, metal); col.position.set(0, -MH / 2 - colH / 2 + 2.4, -ZF - 0.02); col.castShadow = true; mon.add(col);
  const footY = -MH / 2 - colH + 2.4;
  const foot = slab(6.4, 3.4, 1.0, 0.12, 0.06, metal); foot.rotation.x = -Math.PI / 2; foot.position.set(0, footY, -ZF - 0.1); foot.castShadow = true; mon.add(foot);
  const deskY = footY - 0.19;

  // desk (light oak) + wall (warm plaster)
  const wood = woodTex(); wood.repeat.set(2.2, 1.2);
  const desk = new THREE.Mesh(new THREE.BoxGeometry(80, 1.4, 56), new THREE.MeshPhysicalMaterial({ map: wood, roughness: 0.55, clearcoat: 0.25, clearcoatRoughness: 0.4, envMapIntensity: 0.5 }));
  desk.position.set(0, deskY - 0.7, 22); desk.receiveShadow = true; scene.add(desk);
  const pl = plasterTex(); pl.repeat.set(3, 2);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(140, 90), new THREE.MeshStandardMaterial({ map: pl, color: 0xfbefe0, roughness: 0.95, envMapIntensity: 0.4 }));
  wall.position.set(0, 20, -6); wall.receiveShadow = true; scene.add(wall);
  // contact / ambient-occlusion shadows under the stand foot (tight + wide)
  const blob = (w, d, a, x0, z0, yOff = 0.012) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshBasicMaterial({ map: radialTex(`rgba(38,26,14,${a})`, 'rgba(38,26,14,0)', w / d, 1), transparent: true, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.position.set(x0, deskY + yOff, z0); scene.add(m); return m; };
  blob(7.6, 4.4, 0.95, 0, -ZF - 0.1, 0.012); blob(13, 7.5, 0.42, 0.4, -ZF + 0.2, 0.011);

  /* props: our own generic designs */
  const shade = (m) => { m.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return m; };
  // desk mat (felt)
  const mat = shade(slab(17.2, 7.0, 0.8, 0.06, 0.03, new THREE.MeshStandardMaterial({ color: 0x4b4a50, roughness: 0.95 })));
  mat.rotation.x = -Math.PI / 2; mat.position.set(0.4, deskY + 0.1, 7.3); scene.add(mat);
  blob(18, 8.2, 0.25, 0.4, 7.3, 0.008);
  // keyboard: low aluminium base + key grid
  const kb = new THREE.Group(); scene.add(kb);
  const kbBase = slab(13.2, 4.3, 0.35, 0.22, 0.08, new THREE.MeshPhysicalMaterial({ color: 0xd9dadf, metalness: 0.6, roughness: 0.35, envMapIntensity: 0.9 }));
  kbBase.rotation.x = -Math.PI / 2; kb.add(kbBase);
  const keyMat = new THREE.MeshStandardMaterial({ color: 0xf3f3f5, roughness: 0.55 });
  const keyG = new THREE.BoxGeometry(0.74, 0.16, 0.66);
  for (let r = 0; r < 5; r++) for (let c = 0; c < 15; c++) { if (r === 4 && c > 3 && c < 11) continue; const k = new THREE.Mesh(keyG, keyMat); k.position.set(-6.1 + c * 0.87 + (r % 2) * 0.12, 0.42, -1.65 + r * 0.82); kb.add(k); }
  const space = new THREE.Mesh(new THREE.BoxGeometry(5.9, 0.16, 0.66), keyMat); space.position.set(0.05, 0.42, -1.65 + 4 * 0.82); kb.add(space);
  shade(kb); kb.position.set(-1.0, deskY + 0.2, 7.0); kb.rotation.y = 0.0;
  blob(14.5, 5.4, 0.45, -1.0, 7.1, 0.2);
  // mouse
  const mouse = shade(new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), new THREE.MeshPhysicalMaterial({ color: 0xf2f2f4, roughness: 0.3, clearcoat: 0.8 })));
  mouse.scale.set(0.95, 0.42, 1.55); mouse.position.set(7.4, deskY + 0.32, 7.6); scene.add(mouse);
  blob(2.6, 3.8, 0.6, 7.45, 7.6, 0.2);
  // cup
  const cup = shade(new THREE.Mesh(new THREE.CylinderGeometry(0.95, 0.85, 2.3, 48), new THREE.MeshPhysicalMaterial({ color: 0xece7df, roughness: 0.35, clearcoat: 0.6 })));
  cup.position.set(9.4, deskY + 1.15, 1.6); scene.add(cup); blob(3.2, 3.2, 0.6, 9.4, 1.6);
  // potted plant: matte ceramic pot + leaves
  const plant = new THREE.Group(); scene.add(plant);
  const pot = new THREE.Mesh(new THREE.CylinderGeometry(1.35, 1.05, 2.6, 48), new THREE.MeshPhysicalMaterial({ color: 0xe9e2d6, roughness: 0.6, clearcoat: 0.2 })); pot.position.y = 1.3; plant.add(pot);
  const soil = new THREE.Mesh(new THREE.CylinderGeometry(1.25, 1.25, 0.05, 32), new THREE.MeshStandardMaterial({ color: 0x3b2d22, roughness: 1 })); soil.position.y = 2.5; plant.add(soil);
  const leafShape = new THREE.Shape(); leafShape.moveTo(0, 0); leafShape.bezierCurveTo(0.55, 0.7, 0.55, 2.0, 0, 2.9); leafShape.bezierCurveTo(-0.55, 2.0, -0.55, 0.7, 0, 0);
  const leafG = new THREE.ShapeGeometry(leafShape, 16);
  const leafM = [0x4f7a4a, 0x5d8a52, 0x456d42].map(c => new THREE.MeshStandardMaterial({ color: c, roughness: 0.55, side: THREE.DoubleSide }));
  for (let i = 0; i < 11; i++) {
    const a = i * 2.39996, tilt = 0.25 + (i % 4) * 0.16, h = 1.0 + (i % 3) * 0.25;
    const stem = new THREE.Group(); stem.position.y = 2.5; stem.rotation.y = a; plant.add(stem);
    const leaf = new THREE.Mesh(leafG, leafM[i % 3]); leaf.scale.setScalar(h); leaf.rotation.set(0, 0, 0); leaf.rotation.x = -tilt; stem.add(leaf);
  }
  shade(plant); plant.position.set(-8.4, deskY, 0.6); scene.add(plant); blob(4.2, 4.2, 0.7, -8.4, 0.6);
  // framed abstract picture (own: two colour fields + a circle)
  const art = document.createElement('canvas'); art.width = 900; art.height = 1150; { const x = art.getContext('2d');
    x.fillStyle = '#F6F1E8'; x.fillRect(0, 0, 900, 1150);
    x.fillStyle = '#D9A47E'; x.fillRect(150, 640, 600, 360);
    x.fillStyle = '#5E6AD2'; x.globalAlpha = 0.85; x.beginPath(); x.arc(470, 470, 190, 0, 7); x.fill(); x.globalAlpha = 1;
    x.fillStyle = '#2B2A35'; x.fillRect(150, 620, 600, 10); }
  const frameM = new THREE.MeshStandardMaterial({ color: 0xb99872, roughness: 0.6 });
  const pic = new THREE.Group(); scene.add(pic);
  const fr = slab(6.2, 7.9, 0.06, 0.32, 0.04, frameM); pic.add(fr);
  const canvasP = new THREE.Mesh(new THREE.PlaneGeometry(5.5, 7.2), new THREE.MeshStandardMaterial({ map: tex(art), roughness: 0.9 })); canvasP.position.z = 0.012; pic.add(canvasP);
  shade(pic); pic.position.set(5.4, 11.4, -6 + 0.37); 

  // window light: warm sun through a window (occluder with an opening + mullions, invisible to camera)
  const target = new THREE.Vector3(3.0, -8.5, 2.0);
  const sunDir = new THREE.Vector3(-0.72, 0.6, 0.36).normalize();
  const sun = new THREE.DirectionalLight(0xffe2b8, 7.5); sun.castShadow = true;
  sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -0.0003; sun.shadow.normalBias = 0.02; sun.shadow.radius = 3;
  const sc = sun.shadow.camera; sc.left = -60; sc.right = 60; sc.top = 60; sc.bottom = -60; sc.near = 1; sc.far = 200; sc.updateProjectionMatrix();
  sun.target.position.copy(target); scene.add(sun); scene.add(sun.target);
  const sunBase = target.clone().addScaledVector(sunDir, 80); sun.position.copy(sunBase);
  const occ = new THREE.Group(); scene.add(occ);
  const hide = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false, side: THREE.DoubleSide });
  const WWd = 13, WHt = 22, OUT = 120;
  for (const [w, h, px, py] of [[OUT * 2, OUT, 0, WHt / 2 + OUT / 2], [OUT * 2, OUT, 0, -WHt / 2 - OUT / 2], [OUT, WHt, -WWd / 2 - OUT / 2, 0], [OUT, WHt, WWd / 2 + OUT / 2, 0]]) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.5), hide); m.position.set(px, py, 0); m.castShadow = true; occ.add(m); }
  const bar = (w, h, x0, y0) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.4), hide); b.position.set(x0, y0, 0); b.castShadow = true; occ.add(b); };
  bar(0.8, WHt, 0, 0); bar(WWd, 0.8, 0, 3.0);
  occ.position.copy(target).addScaledVector(sunDir, 45); occ.lookAt(sunBase); occ.rotateZ(0.05);
  scene.add(new THREE.HemisphereLight(0xfff3e4, 0xb59a78, 0.78));
  const fill = new THREE.DirectionalLight(0xfff0e0, 0.3); fill.position.set(20, 10, 40); scene.add(fill);

  const words = [['Plan.', [-5.2, 14.2, 2.0]], ['Build.', [-4.8, 11.0, 2.0]], ['Ship.', [-5.2, 7.8, 2.0]]].map(([t, p]) => { const m = inkWord(t, 170); m.userData.p = p; scene.add(m); m.visible = false; return m; });

  const cam = new THREE.PerspectiveCamera(30, OW / OH, 0.1, 400);
  const shots = {
    c1() { mon.rotation.set(0, 0, 0); words.forEach(w => { w.visible = false; });
      return { pos: [0, 6.6, 55], look: [0, 0.2, 0], fov: 40, ap: 0.08, n: 24, focus: [0, 0, 1], vig: 0.16 }; },
    c2() { mon.rotation.set(0, 0, 0); words.forEach(w => { w.visible = true; w.position.set(...w.userData.p); w.rotation.set(0, 0, 0); });
      return { pos: [0, 7.5, 56], look: [0, 2.2, 0], fov: 40, ap: 0.06, n: 20, focus: [0, 0, 3], vig: 0.16 }; },
  };
  function shoot(name, out) {
    const s = shots[name](); const ctx = out.getContext('2d');
    scene.updateMatrixWorld(true);
    cam.fov = s.fov; cam.up.set(0, 1, 0);
    const base = new THREE.Vector3(...s.pos), look = new THREE.Vector3(...s.look), foc = new THREE.Vector3(...s.focus);
    cam.position.copy(base); cam.lookAt(look); cam.updateMatrixWorld();
    const q0 = cam.quaternion.clone();
    const right = new THREE.Vector3(1, 0, 0).applyQuaternion(q0), up = new THREE.Vector3(0, 1, 0).applyQuaternion(q0), fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(q0);
    const fd = foc.clone().sub(base).dot(fwd);
    const lr = new THREE.Vector3().crossVectors(sunDir, new THREE.Vector3(0, 1, 0)).normalize(), lu = new THREE.Vector3().crossVectors(lr, sunDir).normalize();
    for (let i = 0; i < s.n; i++) {
      const r = s.ap * Math.sqrt((i + 0.5) / s.n), a = i * 2.39996;
      const dx = r * Math.cos(a), dy = r * Math.sin(a);
      // area sun: jitter the light for soft window-frame shadows
      const lrad = 0.7 * Math.sqrt((i + 0.5) / s.n), la = i * 2.39996 + 1.1;
      sun.position.copy(sunBase).addScaledVector(lr, lrad * Math.cos(la)).addScaledVector(lu, lrad * Math.sin(la));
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
    tc2.filter = 'blur(26px)'; tc2.drawImage(out, 0, 0);
    ctx.globalCompositeOperation = 'soft-light'; ctx.globalAlpha = 0.25; ctx.drawImage(t, 0, 0);
    ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
    const v = ctx.createRadialGradient(OW / 2, OH * 0.46, OH * 0.3, OW / 2, OH * 0.46, OH * 0.66); v.addColorStop(0, 'rgba(40,28,18,0)'); v.addColorStop(1, `rgba(40,28,18,${s.vig})`); ctx.fillStyle = v; ctx.fillRect(0, 0, OW, OH);
  }
  shoot('c1', document.getElementById('c1'));
  shoot('c2', document.getElementById('c2'));
}

/* ---------- 2D glass world: B3–B7 ---------- */
function rrPath(x, X, Y, W, H, R) { x.beginPath(); x.roundRect(X, Y, W, H, R); }
function glassCard(x, X, Y, W, H, R, o = {}) {
  const lift = o.lift ?? 1;
  // soft shadows (two layers)
  x.save(); x.shadowColor = `rgba(72,58,160,${0.20 * lift})`; x.shadowBlur = 90 * lift; x.shadowOffsetY = 44 * lift; x.fillStyle = '#e9e6fb'; rrPath(x, X, Y, W, H, R); x.fill(); x.restore();
  x.save(); x.shadowColor = `rgba(50,40,120,${0.16 * lift})`; x.shadowBlur = 16; x.shadowOffsetY = 6; x.fillStyle = '#e9e6fb'; rrPath(x, X, Y, W, H, R); x.fill(); x.restore();
  // glass thickness: the lower edge (slab side)
  const th = o.thick ?? 10;
  x.fillStyle = o.edge || 'rgba(196,188,240,1)'; rrPath(x, X, Y + th, W, H, R); x.fill();
  // body
  const g = x.createLinearGradient(0, Y, 0, Y + H); g.addColorStop(0, o.top || 'rgba(255,255,255,.98)'); g.addColorStop(1, o.bot || 'rgba(245,243,255,.96)');
  x.fillStyle = g; rrPath(x, X, Y, W, H, R); x.fill();
  // inner bevel: light top, soft lilac bottom
  x.save(); rrPath(x, X, Y, W, H, R); x.clip();
  x.shadowColor = 'rgba(150,140,225,.30)'; x.shadowBlur = 26; x.shadowOffsetY = -10;
  x.beginPath(); x.rect(X - 200, Y - 200, W + 400, H + 400); x.roundRect(X, Y, W, H, R); x.fillStyle = '#000'; x.fill('evenodd');
  x.restore();
  x.save(); rrPath(x, X, Y, W, H, R); x.clip();
  x.shadowColor = 'rgba(255,255,255,1)'; x.shadowBlur = 8; x.shadowOffsetY = 5;
  x.beginPath(); x.rect(X - 200, Y - 200, W + 400, H + 400); x.roundRect(X, Y, W, H, R); x.fillStyle = 'rgba(255,255,255,1)'; x.fill('evenodd');
  x.restore();
  // rim
  const s = x.createLinearGradient(X, Y, X + W * 0.4, Y + H); s.addColorStop(0, 'rgba(255,255,255,1)'); s.addColorStop(0.55, 'rgba(210,205,245,.7)'); s.addColorStop(1, 'rgba(160,150,230,.75)');
  x.strokeStyle = s; x.lineWidth = 2.5; rrPath(x, X + 1.25, Y + 1.25, W - 2.5, H - 2.5, R - 1); x.stroke();
}
function sunken(x, X, Y, W, H, R, accent) {   // inset well inside a card (drop zone)
  x.fillStyle = accent ? 'rgba(94,106,210,.08)' : 'rgba(236,233,252,.9)'; rrPath(x, X, Y, W, H, R); x.fill();
  x.save(); rrPath(x, X, Y, W, H, R); x.clip();
  x.shadowColor = 'rgba(110,100,190,.28)'; x.shadowBlur = 18; x.shadowOffsetY = 7;
  x.beginPath(); x.rect(X - 100, Y - 100, W + 200, H + 200); x.roundRect(X, Y, W, H, R); x.fillStyle = '#000'; x.fill('evenodd'); x.restore();
  x.strokeStyle = accent ? 'rgba(94,106,210,.85)' : 'rgba(150,142,215,.55)'; x.lineWidth = 3; x.setLineDash([12, 10]); rrPath(x, X + 6, Y + 6, W - 12, H - 12, R - 4); x.stroke(); x.setLineDash([]);
  x.strokeStyle = 'rgba(255,255,255,.9)'; x.lineWidth = 2; x.beginPath(); x.moveTo(X + R, Y + H - 1); x.lineTo(X + W - R, Y + H - 1); x.stroke();
}
function statusIcon(x, cx, cy, r, fillPart) {
  x.strokeStyle = ACC; x.lineWidth = r * 0.28; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.stroke();
  x.fillStyle = ACC; x.beginPath(); x.moveTo(cx, cy); x.arc(cx, cy, r * 0.62, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * fillPart); x.closePath(); x.fill();
}
function cursor2D(x, X, Y, s) {   // own arrow cursor with depth (light top, dark rim, soft shadow)
  const P = [[0, 0], [0, 64], [17, 49], [29, 75], [39, 70], [27, 45], [49, 45]];
  const path = () => { x.beginPath(); P.forEach(([a, b], i) => { const px = X + a * s, py = Y + b * s; i ? x.lineTo(px, py) : x.moveTo(px, py); }); x.closePath(); };
  x.save(); x.shadowColor = 'rgba(40,30,90,.38)'; x.shadowBlur = 22 * s; x.shadowOffsetX = 8 * s; x.shadowOffsetY = 14 * s; x.fillStyle = '#1d1b30'; path(); x.fill(); x.restore();
  x.save(); x.translate(2.5 * s, 3.5 * s); x.fillStyle = '#1d1b30'; path(); x.fill(); x.restore();
  const g = x.createLinearGradient(X, Y, X + 30 * s, Y + 70 * s); g.addColorStop(0, '#ffffff'); g.addColorStop(1, '#e4e2f2'); x.fillStyle = g; path(); x.fill();
  x.strokeStyle = '#1d1b30'; x.lineWidth = 3.2 * s; x.lineJoin = 'round'; path(); x.stroke();
}
function issueChip(x, X, Y, W, H, o = {}) {
  glassCard(x, X, Y, W, H, 30, { thick: 8, lift: o.lift ?? 1.2, edge: 'rgba(186,178,236,1)' });
  statusIcon(x, X + 62, Y + H / 2, 21, 0.5);
  x.textBaseline = 'middle'; x.textAlign = 'left';
  x.fillStyle = '#8A88A6'; x.font = F(500, 30); x.fillText('ENG-248', X + 104, Y + H / 2 - 24);
  x.fillStyle = '#1C1B2E'; x.font = F(500, 44); x.fillText('Ship onboarding v2', X + 104, Y + H / 2 + 20);
}
function cardHeader(x, X, Y) {
  // small mark + title (own icon, not Linear's)
  x.save(); x.translate(X + 60, Y + 74); x.fillStyle = grad(x, -22, -22, 22, 22); x.beginPath(); x.roundRect(-22, -22, 44, 44, 12); x.fill();
  x.strokeStyle = '#fff'; x.lineWidth = 5; x.lineCap = 'round'; x.beginPath(); x.moveTo(-9, 4); x.lineTo(-2, 11); x.lineTo(11, -8); x.stroke(); x.restore();
  x.textBaseline = 'middle'; x.textAlign = 'left'; x.fillStyle = '#1C1B2E'; x.font = F(500, 46); x.fillText('Cycle 24', X + 100, Y + 76);
  x.fillStyle = '#8A88A6'; x.font = F(500, 30); x.textAlign = 'right'; x.fillText('92% done', X + 860 - 52, Y + 77); x.textAlign = 'left';
}
const CX = (OW - 860) / 2, CY = 700, CWd = 860, CHt = 470;   // main card frame

function paintBg(x, k = 0) { x.drawImage(bgLight(k), 0, 0); }
function softPulse(x, cx, cy, r, a) { const q = x.createRadialGradient(cx, cy, 0, cx, cy, r); q.addColorStop(0, `rgba(255,255,255,${a})`); q.addColorStop(0.6, `rgba(220,215,255,${a * 0.5})`); q.addColorStop(1, 'rgba(220,215,255,0)'); x.fillStyle = q; x.fillRect(cx - r, cy - r, r * 2, r * 2); }

function draw2D(logoImg) {
  const room = document.getElementById('c1');
  /* B3: the room shot becomes a rounded tile with a glowing gradient rim, shrinking into the pastel world */
  { const x = document.getElementById('c3').getContext('2d'); paintBg(x, 0);
    const W = 900, H = 1060, X = (OW - W) / 2, Y = (OH - H) / 2 - 20, R = 64;
    softPulse(x, OW / 2, OH / 2, 760, 0.55);
    x.save(); x.shadowColor = 'rgba(160,110,255,.75)'; x.shadowBlur = 90; x.fillStyle = '#b9a6ff'; rrPath(x, X, Y, W, H, R); x.fill(); x.restore();
    x.save(); x.shadowColor = 'rgba(60,40,140,.30)'; x.shadowBlur = 60; x.shadowOffsetY = 36; x.fillStyle = '#c9bdfa'; rrPath(x, X, Y, W, H, R); x.fill(); x.restore();
    const rim = x.createLinearGradient(X, Y, X + W, Y + H); rim.addColorStop(0, '#F3B6F0'); rim.addColorStop(0.45, '#9C8CFF'); rim.addColorStop(1, '#8FD3FF');
    x.fillStyle = rim; rrPath(x, X, Y, W, H, R); x.fill();
    const ins = 14; x.save(); rrPath(x, X + ins, Y + ins, W - 2 * ins, H - 2 * ins, R - ins); x.clip();
    const sw = room.width * 0.86, sh = sw * (H - 2 * ins) / (W - 2 * ins), sx = (room.width - sw) / 2, sy = 650;
    x.drawImage(room, sx, sy, sw, sh, X + ins, Y + ins, W - 2 * ins, H - 2 * ins);
    const ig = x.createLinearGradient(0, Y, 0, Y + H); ig.addColorStop(0, 'rgba(255,255,255,.10)'); ig.addColorStop(0.5, 'rgba(255,255,255,0)'); x.fillStyle = ig; x.fillRect(X, Y, W, H);
    x.restore();
    x.strokeStyle = 'rgba(255,255,255,.85)'; x.lineWidth = 3; rrPath(x, X + 1.5, Y + 1.5, W - 3, H - 3, R - 1); x.stroke();
    x.strokeStyle = 'rgba(40,30,90,.25)'; x.lineWidth = 2; rrPath(x, X + ins, Y + ins, W - 2 * ins, H - 2 * ins, R - ins); x.stroke();
  }
  /* B4: tile squashed to a bar, bar opened into a frosted glass card; title + drop zone build inside */
  { const x = document.getElementById('c4').getContext('2d'); paintBg(x, 0);
    softPulse(x, OW / 2, CY + CHt / 2, 640, 0.6);
    glassCard(x, CX, CY, CWd, CHt, 52, { thick: 12 });
    cardHeader(x, CX, CY);
    x.strokeStyle = 'rgba(150,142,215,.25)'; x.lineWidth = 2; x.beginPath(); x.moveTo(CX + 40, CY + 140); x.lineTo(CX + CWd - 40, CY + 140); x.stroke();
    sunken(x, CX + 40, CY + 176, CWd - 80, 250, 32, false);
    x.save(); x.translate(OW / 2, CY + 270); x.strokeStyle = '#8F86D6'; x.lineWidth = 4; x.lineCap = 'round';
    x.beginPath(); x.roundRect(-26, -30, 52, 60, 10); x.stroke(); x.beginPath(); x.moveTo(0, -12); x.lineTo(0, 12); x.moveTo(-12, 0); x.lineTo(12, 0); x.stroke(); x.restore();
    x.fillStyle = '#7E7A9E'; x.font = F(500, 34); x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('Drop an issue here', OW / 2, CY + 352); x.textAlign = 'left';
  }
  /* B5: the issue flies in tilted, the cursor drags it onto the drop zone (zone lights up) */
  { const x = document.getElementById('c5').getContext('2d'); paintBg(x, 0);
    softPulse(x, OW / 2, CY + CHt / 2, 640, 0.6);
    glassCard(x, CX, CY, CWd, CHt, 52, { thick: 12 });
    cardHeader(x, CX, CY);
    x.strokeStyle = 'rgba(150,142,215,.25)'; x.lineWidth = 2; x.beginPath(); x.moveTo(CX + 40, CY + 140); x.lineTo(CX + CWd - 40, CY + 140); x.stroke();
    sunken(x, CX + 40, CY + 176, CWd - 80, 250, 32, true);
    const IWc = 700, IHc = 150;
    x.save(); x.translate(OW / 2 + 70, CY + 380); x.rotate(-0.09); issueChip(x, -IWc / 2, -IHc / 2, IWc, IHc, { lift: 1.5 }); x.restore();
    cursor2D(x, OW / 2 + 300, CY + 392, 1.25);
  }
  /* B6: docked: the issue is now part of the card; status line inside the card confirms */
  { const x = document.getElementById('c6').getContext('2d'); paintBg(x, 0);
    softPulse(x, OW / 2, CY + CHt / 2, 760, 0.85);
    glassCard(x, CX, CY, CWd, CHt, 52, { thick: 12 });
    cardHeader(x, CX, CY);
    x.strokeStyle = 'rgba(150,142,215,.25)'; x.lineWidth = 2; x.beginPath(); x.moveTo(CX + 40, CY + 140); x.lineTo(CX + CWd - 40, CY + 140); x.stroke();
    issueChip(x, CX + 40, CY + 186, CWd - 80, 150, { lift: 0.55 });
    x.save(); x.translate(CX + 70, CY + 395);
    x.fillStyle = grad(x, -18, -18, 18, 18); x.beginPath(); x.arc(0, 0, 19, 0, 7); x.fill();
    x.strokeStyle = '#fff'; x.lineWidth = 4.5; x.lineCap = 'round'; x.lineJoin = 'round'; x.beginPath(); x.moveTo(-8, 1); x.lineTo(-2, 7); x.lineTo(9, -6); x.stroke();
    x.fillStyle = '#4B49A8'; x.font = F(500, 36); x.textBaseline = 'middle'; x.fillText('Added to Cycle 24', 36, 2); x.restore();
    cursor2D(x, CX + CWd - 90, CY + CHt + 60, 1.1);
  }
  /* B7: Linear logo centred (Jan's file, unchanged) */
  { const x = document.getElementById('c7').getContext('2d'); paintBg(x, 0);
    softPulse(x, OW / 2, OH / 2, 620, 0.75);
    const LW = 640, LH = LW * logoImg.height / logoImg.width; x.drawImage(logoImg, (OW - LW) / 2, (OH - LH) / 2, LW, LH);
  }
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
  img.onload = () => { try { grain(); build3D(); draw2D(img); document.body.setAttribute('data-rendered', '1'); } catch (e) { fail(e); } };
  img.onerror = () => fail(new Error('logo load failed'));
  img.src = 'assets/linear_logo.svg';
}
window.__screenGo = go;
