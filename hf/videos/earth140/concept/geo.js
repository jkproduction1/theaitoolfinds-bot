// earth140 shared: Earth texture with real coastlines (Natural Earth 50m via land_50m.js) + lat/lon -> point on a three.js sphere.
import * as THREE from 'three';
export function globeTex({ sea = '#2f6fb0', land = '#7fbf6a', poles = 'rgba(255,255,255,.9)', w = 2048 } = {}) {
  const c = document.createElement('canvas'); c.width = w; c.height = w / 2; const g = c.getContext('2d');
  g.fillStyle = sea; g.fillRect(0, 0, w, w / 2);
  const pr = d3.geoEquirectangular().fitSize([w, w / 2], { type: 'Sphere' }); const pth = d3.geoPath(pr, g);
  g.beginPath(); pth(topojson.feature(LAND_50M, LAND_50M.objects.land)); g.fillStyle = land; g.fill();
  const gg = g.createLinearGradient(0, 0, 0, w / 2); gg.addColorStop(0, poles); gg.addColorStop(.09, 'rgba(255,255,255,0)');
  gg.addColorStop(.91, 'rgba(255,255,255,0)'); gg.addColorStop(1, poles); g.fillStyle = gg; g.fillRect(0, 0, w, w / 2);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
// same parametrisation as THREE.SphereGeometry (u = (lon+180)/360, v = (90-lat)/180)
export function ll2v(lat, lon, r) {
  const u = (lon + 180) / 360 * Math.PI * 2, v = (90 - lat) / 180 * Math.PI;
  return new THREE.Vector3(-r * Math.cos(u) * Math.sin(v), r * Math.cos(v), r * Math.sin(u) * Math.sin(v));
}
export function stars(scene, rnd, n = 2000, size = 2.2) {
  const G = new THREE.BufferGeometry(); const p = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { const v = new THREE.Vector3(rnd() - .5, rnd() - .5, rnd() - .5).normalize().multiplyScalar(1200); p.set([v.x, v.y, v.z], i * 3); }
  G.setAttribute('position', new THREE.BufferAttribute(p, 3));
  const m = new THREE.Points(G, new THREE.PointsMaterial({ color: '#dfe8ff', size, sizeAttenuation: false, transparent: true })); scene.add(m); return m;
}
export function glowSprite(col, size, op = 1) {
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); const r = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  r.addColorStop(0, col); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128);
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true, opacity: op, depthWrite: false, blending: THREE.AdditiveBlending }));
  s.scale.set(size, size, 1); return s;
}
export const CAPCSS = `<style>
@font-face{font-family:Inter;font-weight:800;src:url(inter-latin-800-normal.woff2)}
@font-face{font-family:"JetBrains Mono";font-weight:400;src:url(jetbrains-mono-latin-400-normal.woff2)}
.cap{position:absolute;left:70px;right:70px;top:230px;text-align:center;color:#fff;font-weight:800;font-size:66px;line-height:1.18;letter-spacing:-1px;opacity:0;text-shadow:0 4px 30px rgba(0,0,0,.75)}
.hb{background:#ffd23f;color:#141414;padding:0 .2em;border-radius:12px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
#note{position:absolute;left:0;right:0;top:1800px;text-align:center;font-family:"JetBrains Mono",monospace;font-size:25px;color:rgba(220,228,240,.7)}</style>`;
export function caps(t, list) { // list: [id, tIn, tOut|null]
  for (const [id, a, b] of list) { const e = document.getElementById(id);
    const i = Math.min(1, Math.max(0, (t - a) / .35)), o = b == null ? 0 : Math.min(1, Math.max(0, (t - b) / .3));
    const s = i * i * (3 - 2 * i); e.style.opacity = s * (1 - o); e.style.transform = `translateY(${(1 - s) * 30}px)`; } }
