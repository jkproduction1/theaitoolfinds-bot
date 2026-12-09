// earth107: procedural whales (sperm whale, Cuvier's beaked whale) built as a swept body:
// for every station u along the body (0 = tail stock, 1 = snout) a superellipse cross-section with its own
// top height, belly depth, half-width and squareness; plus extruded flukes / fins and countershaded vertex colours.
// Proportions follow side-view references (NOAA species drawings): sperm whale head ~1/3 of body, blunt and boxy,
// narrow underslung lower jaw, low hump + knuckles instead of a dorsal fin; Cuvier's beaked whale spindle body,
// small melon, short beak, small dorsal fin far back, pale head.
import * as THREE from 'three';

const sst = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const bump = (u, c, w) => Math.exp(-Math.pow((u - c) / w, 2));
const pw = (v, p) => Math.sign(v) * Math.pow(Math.abs(v), p);

// prof(u) -> {top, bot, wid, p, cy}; all in body lengths
function sweep(L, prof, colAt, NU = 120, NV = 56) {
  const pos = [], col = [], idx = [], meta = [];
  for (let i = 0; i <= NU; i++) {
    const u = i / NU, P = prof(u), x = -L / 2 + L * u;
    for (let j = 0; j <= NV; j++) {
      const a = j / NV * Math.PI * 2, s = Math.sin(a), c = Math.cos(a), e = 2 / P.p;
      const y = (s >= 0 ? P.top : P.bot) * pw(s, e) + P.cy, z = P.wid * pw(c, e);
      pos.push(x, y * L, z * L);
      const k = colAt(u, s); col.push(k.r, k.g, k.b); meta.push(u);
    }
  }
  for (let i = 0; i < NU; i++) for (let j = 0; j < NV; j++) {
    const a = i * (NV + 1) + j, b = a + NV + 1;
    idx.push(a, b, a + 1, b, b + 1, a + 1);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  g.setIndex(idx); g.computeVertexNormals();
  g.userData.u = meta; g.userData.rest = Float32Array.from(pos);
  return g;
}
// flat fin from a 2D outline (x back/forward, y sideways), thin with a soft bevel
function fin(pts, thick, mat) {
  const sh = new THREE.Shape(pts.map(p => new THREE.Vector2(p[0], p[1])));
  const g = new THREE.ExtrudeGeometry(sh, { depth: thick, bevelEnabled: true, bevelThickness: thick * .8, bevelSize: thick * .9, bevelSegments: 3, curveSegments: 24 });
  g.translate(0, 0, -thick / 2); g.computeVertexNormals();
  return new THREE.Mesh(g, mat);
}
const smoothPts = (ctrl, n = 60) => new THREE.SplineCurve(ctrl.map(p => new THREE.Vector2(p[0], p[1]))).getPoints(n).map(v => [v.x, v.y]);

function shade(dark, light, pale, paleFrom) {
  const D = new THREE.Color(dark), Lc = new THREE.Color(light), Pc = pale ? new THREE.Color(pale) : null, out = new THREE.Color();
  return (u, s) => { out.copy(D).lerp(Lc, sst(-.1, -.75, s) * .85);           // countershading: lighter belly
    if (Pc) out.lerp(Pc, sst(paleFrom, paleFrom + .22, u) * .7);
    return out; };
}

export function makeWhale(kind, L) {
  const g = new THREE.Group();
  let prof, colAt, flukeHalf, flukeChord, pecLen, extras = [];
  if (kind === 'sperm') {
    prof = u => {
      const head = sst(.5, .74, u);                                     // 0 body -> 1 head block
      const capT = Math.sqrt(Math.max(0, 1 - Math.pow(sst(.955, 1, u), 2)));   // blunt rounded front
      const tail = .03 + .052 * Math.pow(sst(0, .5, u), .9);
      let top = tail + .012 * bump(u, .36, .035) + head * .012;            // low hump at 2/3 back
      for (const k of [.22, .26, .3]) top += .004 * bump(u, k, .012);        // knuckles
      top = (u < .955 ? top : top * (.35 + .65 * capT));
      let bot = (.026 + .056 * Math.pow(sst(0, .5, u), .85)) * (1 - .22 * sst(.66, .96, u));
      bot = u < .955 ? bot : bot * (.35 + .65 * capT);
      const wid = (.007 + .06 * Math.pow(sst(.04, .52, u), 1.1)) * (u < .955 ? 1 : (.3 + .7 * capT));
      return { top, bot, wid, p: 2 + 1.4 * head, cy: 0 };
    };
    colAt = shade('#3d4148', '#6f747c');
    flukeHalf = .14; flukeChord = .065; pecLen = .065;
    // narrow underslung lower jaw (pale)
    const jawM = new THREE.MeshStandardMaterial({ color: '#e7e1d6', roughness: .6 });
    const jaw = new THREE.Mesh(new THREE.CapsuleGeometry(L * .011, L * .27, 6, 12), jawM);
    jaw.rotation.z = Math.PI / 2 - .03; jaw.position.set(L * .3, -L * .052, 0); extras.push(jaw);
  } else {
    prof = u => {
      const body = .016 + .074 * Math.pow(sst(0, .5, u), .8) * (1 - .55 * sst(.62, .9, u));
      const melon = .012 * bump(u, .88, .04);
      const beak = sst(.9, .975, u);
      const top = (body + melon) * (1 - .62 * beak) * Math.sqrt(Math.max(0, 1 - Math.pow(sst(.975, 1, u), 2)));
      const bot = body * .95 * (1 - .66 * beak) * Math.sqrt(Math.max(0, 1 - Math.pow(sst(.975, 1, u), 2)));
      const wid = body * .82 * (1 - .6 * beak) * Math.sqrt(Math.max(0, 1 - Math.pow(sst(.975, 1, u), 2)));
      return { top, bot, wid, p: 2.1, cy: -.006 * beak };
    };
    colAt = shade('#4a3a33', '#8a7366', '#c9bcaa', .7);
    flukeHalf = .12; flukeChord = .055; pecLen = .05;
    const dM = new THREE.MeshStandardMaterial({ color: '#4a3a33', roughness: .5 });
    const df = fin(smoothPts([[0, 0], [.02, .045], [.05, .06], [.075, .055], [.085, 0]]).map(p => [p[0] * L, p[1] * L]), L * .004, dM);
    df.position.set(-L * .22, L * .062, 0); extras.push(df);
  }
  const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .45, metalness: .02, envMapIntensity: .8 });
  const geo = sweep(L, prof, colAt);
  const body = new THREE.Mesh(geo, mat); g.add(body);
  extras.forEach(e => g.add(e));
  // flukes: swept-back wings with a notch, horizontal, pivot at the tail stock
  const fM = new THREE.MeshStandardMaterial({ color: kind === 'sperm' ? '#3d4148' : '#4a3a33', roughness: .45 });
  const H = flukeHalf, C = flukeChord;
  const outline = smoothPts([[0, 0], [-C * .25, H * .35], [-C * .85, H * .85], [-C * 1.25, H], [-C * 1.3, H * .75], [-C * .95, H * .3], [-C * 1.1, 0],
                             [-C * .95, -H * .3], [-C * 1.3, -H * .75], [-C * 1.25, -H], [-C * .85, -H * .85], [-C * .25, -H * .35], [0, 0]], 120).map(p => [p[0] * L, p[1] * L]);
  const flukes = fin(outline, L * .006, fM); flukes.rotation.x = Math.PI / 2;
  const fpiv = new THREE.Group(); fpiv.position.set(-L / 2 + L * .01, 0, 0); fpiv.add(flukes); g.add(fpiv);
  // pectoral fins
  for (const s of [-1, 1]) {
    const pf = fin(smoothPts([[0, 0], [-pecLen * .3, pecLen * .5], [-pecLen * .8, pecLen], [-pecLen, pecLen * .7], [-pecLen * .5, .002]]).map(p => [p[0] * L, p[1] * L]), L * .004, fM);
    pf.rotation.set(Math.PI / 2 + s * .5, 0, 0); pf.scale.y = s;
    pf.position.set(L * (kind === 'sperm' ? .08 : .14), -L * .045, s * L * .045); g.add(pf);
  }
  // eye
  const eye = new THREE.Mesh(new THREE.SphereGeometry(L * .0045, 10, 8), new THREE.MeshBasicMaterial({ color: '#0c0c0e' }));
  for (const s of [-1, 1]) { const e = eye.clone(); e.position.set(L * (kind === 'sperm' ? .2 : .36), -L * (kind === 'sperm' ? .03 : .008), s * L * (kind === 'sperm' ? .057 : .04)); g.add(e); }
  // swim: vertical tail beat that grows toward the flukes (CPU deform), fluke pitch follows
  const P = geo.attributes.position, rest = geo.userData.rest, uu = geo.userData.u;
  g.userData.swim = t => {
    for (let i = 0; i < P.count; i++) { const u = uu[i], w = Math.pow(Math.max(0, .5 - u) / .5, 2);
      P.setY(i, rest[i * 3 + 1] + L * .05 * w * Math.sin(t * 3.2 - u * 4)); }
    P.needsUpdate = true; geo.computeVertexNormals();
    fpiv.position.y = L * .05 * Math.sin(t * 3.2); fpiv.rotation.z = .45 * Math.cos(t * 3.2);
  };
  g.userData.swim(0);
  return g;
}
