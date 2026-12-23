// jupiter103: procedural Jupiter texture (own drawing: cream zones, brown belts, swirls, Great Red Spot) + helpers.
import * as THREE from 'three';
import { mulberry32 } from './studio.js';

export function jupiterCanvas(scars) {
  const Wd = 2048, Ht = 1024, rnd = mulberry32(5);
  const base = document.createElement('canvas'); base.width = Wd; base.height = Ht; const g = base.getContext('2d');
  // band colours from north pole (0) to south pole (1)
  const stops = [[0, '#6f6a62'], [.08, '#8c7f6c'], [.16, '#b9a487'], [.22, '#e7dcc6'], [.28, '#c48a5a'], [.33, '#a8653f'], [.37, '#e9dfc9'],
    [.43, '#f3ead6'], [.5, '#e2c9a2'], [.55, '#f1e6d0'], [.6, '#b97a4c'], [.64, '#9a5a36'], [.68, '#dcc4a0'], [.74, '#efe3cb'],
    [.8, '#c49a70'], [.86, '#e0d0b4'], [.92, '#9a8a74'], [1, '#6a645c']];
  const gr = g.createLinearGradient(0, 0, 0, Ht); stops.forEach(([o, c]) => gr.addColorStop(o, c)); g.fillStyle = gr; g.fillRect(0, 0, Wd, Ht);
  // fine streaks
  for (let i = 0; i < 2600; i++) { const y = rnd() * Ht, x = rnd() * Wd, l = 60 + rnd() * 400; g.strokeStyle = rnd() < .5 ? 'rgba(255,248,230,.10)' : 'rgba(110,60,30,.10)'; g.lineWidth = 1 + rnd() * 4; g.beginPath(); g.moveTo(x, y); g.lineTo(x + l, y + (rnd() - .5) * 4); g.stroke(); }
  // white ovals + dark barges
  for (let i = 0; i < 40; i++) { const y = Ht * (.25 + rnd() * .5), x = rnd() * Wd; g.fillStyle = rnd() < .5 ? 'rgba(250,245,232,.55)' : 'rgba(120,60,30,.35)'; g.beginPath(); g.ellipse(x, y, 14 + rnd() * 30, 5 + rnd() * 8, 0, 0, 7); g.fill(); }
  // Great Red Spot (~22 deg S)
  const gx = Wd * .62, gy = Ht * .62;
  const rs = g.createRadialGradient(gx, gy, 4, gx, gy, 90); rs.addColorStop(0, '#d9774a'); rs.addColorStop(.55, '#c0603a'); rs.addColorStop(.8, '#e8c9a6'); rs.addColorStop(1, 'rgba(232,201,166,0)');
  g.save(); g.translate(gx, gy); g.scale(1.7, 1); g.fillStyle = rs; g.beginPath(); g.arc(0, 0, 90, 0, 7); g.fill(); g.restore();
  // impact scars (Shoemaker-Levy 9 hit at ~44 deg S): dark rings, drawn when asked
  if (scars) scars.forEach(([u, r]) => { const x = Wd * u, y = Ht * .745; const s = g.createRadialGradient(x, y, 2, x, y, r);
    s.addColorStop(0, 'rgba(30,18,12,.95)'); s.addColorStop(.45, 'rgba(45,28,18,.85)'); s.addColorStop(.6, 'rgba(70,45,30,.4)'); s.addColorStop(.75, 'rgba(40,25,16,.7)'); s.addColorStop(1, 'rgba(40,25,16,0)');
    g.save(); g.translate(x, y); g.scale(1.5, 1); g.fillStyle = s; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill(); g.restore(); });
  // turbulence: displace pixels with layered sines (swirly belt edges)
  const src = g.getImageData(0, 0, Wd, Ht).data, out = g.createImageData(Wd, Ht), d = out.data;
  for (let y = 0; y < Ht; y++) { const v = y / Ht; for (let x = 0; x < Wd; x++) {
    const dy = 7 * Math.sin(x * .011 + v * 40) + 4 * Math.sin(x * .031 + v * 90 + 1.3) + 2 * Math.sin(x * .07 - v * 160);
    const dx = 14 * Math.sin(y * .05 + x * .004);
    let sx = (x + dx + Wd) % Wd | 0, sy = Math.min(Ht - 1, Math.max(0, y + dy | 0)); const i = (y * Wd + x) * 4, j = (sy * Wd + sx) * 4;
    d[i] = src[j]; d[i + 1] = src[j + 1]; d[i + 2] = src[j + 2]; d[i + 3] = 255; } }
  g.putImageData(out, 0, 0);
  return base;
}
export function jupiterTex(scars) { const t = new THREE.CanvasTexture(jupiterCanvas(scars)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; }
export function stars(scene, rnd, n = 2400, R = 1200, size = 2.2) {
  const SG = new THREE.BufferGeometry(); const sp = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { const v = new THREE.Vector3(rnd() - .5, rnd() - .5, rnd() - .5).normalize().multiplyScalar(R); sp.set([v.x, v.y, v.z], i * 3); }
  SG.setAttribute('position', new THREE.BufferAttribute(sp, 3)); const p = new THREE.Points(SG, new THREE.PointsMaterial({ color: '#dfe8ff', size, sizeAttenuation: false, transparent: true })); scene.add(p); return p; }
export function glowSprite(scene, size, inner, op) { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); const r = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  r.addColorStop(0, inner); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(0, 0, 256, 256);
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true, opacity: op, depthWrite: false, blending: THREE.AdditiveBlending })); s.scale.set(size, size, 1); scene.add(s); return s; }
export const CAPCSS = `<style>
.cap{position:absolute;left:70px;right:70px;top:230px;text-align:center;color:#fff;font-weight:800;font-size:64px;line-height:1.18;letter-spacing:-1px;opacity:0;text-shadow:0 4px 30px rgba(0,0,0,.8)}
.hb{background:#ffd23f;color:#141414;padding:0 .2em;border-radius:12px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.pill small{display:block;font-size:31px;font-weight:600;color:#cfd6e0;margin-top:2px;text-align:center}.pill{text-align:center}
#note{position:absolute;left:0;right:0;top:1800px;text-align:center;font-family:"JetBrains Mono",monospace;font-size:25px;color:rgba(220,228,240,.7)}</style>`;
export function caps(t, ids, times) { // times: [[in, out], ...]
  ids.forEach((id, k) => { const e = document.getElementById(id); const [a, b] = times[k]; const i = Math.min(1, Math.max(0, (t - a) / .35)), o = b == null ? 0 : Math.min(1, Math.max(0, (t - b) / .3));
    const s = i * i * (3 - 2 * i); e.style.opacity = s * (1 - o); e.style.transform = `translateY(${(1 - s) * 30}px)`; }); }
