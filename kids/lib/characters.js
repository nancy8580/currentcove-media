// CINE_V2 — materials upgraded 30 Dec 2026 for the CINEMATIC 3D STANDARD (soft fur/feather sheen + canvas normal/roughness maps,
// subtle warm subsurface-like glow, glossy clearcoat eyes). Shapes, colours and proportions are unchanged.
// Mochi & Crew — shared 3D character library (Three.js r170).
// Every episode MUST build the main cast with these functions so the characters look identical every day.
// Each make*() returns a rig: { root, body, head, parts:{...}, setEyes(open 0..1), setMouth(open 0..1), name }
// Units: characters are ~3.5–4.5 units tall, feet at y=0, facing +z. Animate root (position/rotation/scale for squash & stretch),
// head (tilt/nod), and parts (arms/wings/trunk/ears/tail). Blink with setEyes, talk with setMouth (drive from voice loudness).
import * as THREE from 'three';

export const sph = new THREE.SphereGeometry(1, 96, 64);
export const toy = (c, o = {}) => new THREE.MeshPhysicalMaterial(Object.assign({
  color: c, roughness: .42, clearcoat: .35, clearcoatRoughness: .35, sheen: .6,
  sheenColor: new THREE.Color('#ffffff'), sheenRoughness: .6 }, o));
export function M(g, m, p = [0, 0, 0], s = [1, 1, 1], r = [0, 0, 0]) {
  const x = new THREE.Mesh(g, m); x.position.set(...p); x.scale.set(...s); x.rotation.set(...r);
  x.castShadow = true; x.receiveShadow = true; return x;
}

// ---- CINE_V2 material helpers (canvas-generated fur / feather / skin maps, built lazily in the browser) ----
const _maps = {};
function _cv(w, h, f) { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; }
function _rnd(seed) { let a = seed | 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function maps(kind) {
  if (_maps[kind]) return _maps[kind];
  const r = _rnd(kind.length * 977 + 13); let n, ro;
  if (kind === 'fur') {
    n = _cv(512, 512, (g, w, h) => { g.fillStyle = 'rgb(128,128,255)'; g.fillRect(0, 0, w, h); g.lineCap = 'round';
      for (let i = 0; i < 14000; i++) { const x = r() * w, y = r() * h, a = Math.PI / 2 + (r() - .5) * .9, l = 5 + r() * 11, dx = Math.cos(a), dy = Math.sin(a);
        g.strokeStyle = `rgba(${128 + dx * 90 | 0},${128 - dy * 40 + (r() - .5) * 60 | 0},235,${.35 + r() * .5})`; g.lineWidth = 1 + r() * 1.2; g.beginPath(); g.moveTo(x, y); g.lineTo(x + dx * l, y + dy * l); g.stroke(); } });
    ro = _cv(256, 256, (g, w, h) => { g.fillStyle = '#a8a8a8'; g.fillRect(0, 0, w, h); for (let i = 0; i < 6000; i++) { const v = 140 + r() * 100 | 0; g.fillStyle = `rgba(${v},${v},${v},.35)`; g.fillRect(r() * w, r() * h, 1, 3 + r() * 5); } });
    n.repeat.set(5, 4); ro.repeat.set(5, 4);
  } else if (kind === 'feather') {
    n = _cv(512, 512, (g, w, h) => { g.fillStyle = 'rgb(128,128,255)'; g.fillRect(0, 0, w, h);
      for (let y = -20; y < h + 20; y += 22) for (let x = -20; x < w + 20; x += 26) { const ox = (Math.floor(y / 22) % 2) * 13 + (r() - .5) * 4;
        const gr = g.createRadialGradient(x + ox, y - 6, 2, x + ox, y - 6, 18); gr.addColorStop(0, 'rgba(128,150,255,.0)'); gr.addColorStop(.75, 'rgba(128,165,240,.55)'); gr.addColorStop(1, 'rgba(128,95,230,.7)');
        g.fillStyle = gr; g.beginPath(); g.ellipse(x + ox, y, 14, 12, 0, 0, Math.PI); g.fill(); }
      for (let i = 0; i < 5000; i++) { g.fillStyle = `rgba(${110 + r() * 36 | 0},128,250,.25)`; g.fillRect(r() * w, r() * h, 1, 4); } });
    ro = _cv(256, 256, (g, w, h) => { g.fillStyle = '#8c8c8c'; g.fillRect(0, 0, w, h); for (let i = 0; i < 3000; i++) { const v = 110 + r() * 90 | 0; g.fillStyle = `rgba(${v},${v},${v},.3)`; g.fillRect(r() * w, r() * h, 2, 2); } });
    n.repeat.set(4, 4); ro.repeat.set(4, 4);
  } else { // soft velvety skin (elephant)
    n = _cv(512, 512, (g, w, h) => { g.fillStyle = 'rgb(128,128,255)'; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 9000; i++) { const v = (r() - .5) * 50; g.fillStyle = `rgba(${128 + v | 0},${128 - v | 0},250,.35)`; g.beginPath(); g.arc(r() * w, r() * h, .6 + r() * 1.6, 0, 7); g.fill(); }
      g.strokeStyle = 'rgba(128,100,240,.25)'; for (let i = 0; i < 160; i++) { const y = r() * h, x = r() * w; g.lineWidth = 1; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 15, y + (r() - .5) * 4, x + 30 + r() * 20, y); g.stroke(); } });
    ro = _cv(256, 256, (g, w, h) => { g.fillStyle = '#b4b4b4'; g.fillRect(0, 0, w, h); for (let i = 0; i < 4000; i++) { const v = 150 + r() * 80 | 0; g.fillStyle = `rgba(${v},${v},${v},.3)`; g.fillRect(r() * w, r() * h, 2, 2); } });
    n.repeat.set(3, 3); ro.repeat.set(3, 3);
  }
  return (_maps[kind] = { n, ro });
}
function _warm(c, k) { return new THREE.Color(c).lerp(new THREE.Color('#fff3e0'), k); }
// soft fur (Mochi), feathers (Pip, Kiwi), velvety skin (Lulu): same colours as before, richer surfaces
export const furMat = (c, o = {}) => { const m = maps('fur'); return new THREE.MeshPhysicalMaterial(Object.assign({ color: c, roughness: .78, roughnessMap: m.ro, normalMap: m.n,
  normalScale: new THREE.Vector2(.55, .55), sheen: 1, sheenColor: _warm(c, .55), sheenRoughness: .38, clearcoat: .05, emissive: c, emissiveIntensity: .045 }, o)); };
export const featherMat = (c, o = {}) => { const m = maps('feather'); return new THREE.MeshPhysicalMaterial(Object.assign({ color: c, roughness: .5, roughnessMap: m.ro, normalMap: m.n,
  normalScale: new THREE.Vector2(.45, .45), sheen: .8, sheenColor: _warm(c, .5), sheenRoughness: .4, clearcoat: .25, clearcoatRoughness: .4, emissive: c, emissiveIntensity: .035 }, o)); };
export const skinMat = (c, o = {}) => { const m = maps('skin'); return new THREE.MeshPhysicalMaterial(Object.assign({ color: c, roughness: .6, roughnessMap: m.ro, normalMap: m.n,
  normalScale: new THREE.Vector2(.35, .35), sheen: .9, sheenColor: _warm(c, .6), sheenRoughness: .5, clearcoat: .12, clearcoatRoughness: .5, emissive: c, emissiveIntensity: .05 }, o)); };
function pivot(parent, p) { const g = new THREE.Group(); g.position.set(...p); parent.add(g); return g; }

// Glossy cartoon eyes with lids (for blinking) — returns controller
function eyes(g, x, y, z, s = 1, sp = .34) {
  const lids = [];
  for (const sd of [-1, 1]) {
    const e = new THREE.Group(); e.position.set(x + sd * sp * s, y, z);
    e.add(M(sph, toy('#ffffff', { roughness: .12, clearcoat: 1, clearcoatRoughness: .02, sheen: 0, envMapIntensity: 1.3 }), [0, 0, 0], [.2 * s, .24 * s, .14 * s]));
    e.add(M(sph, new THREE.MeshPhysicalMaterial({ color: '#1b120e', roughness: .04, clearcoat: 1, clearcoatRoughness: .0, envMapIntensity: 1.6 }), [0, -.02 * s, .09 * s], [.15 * s, .18 * s, .08 * s]));
    e.add(M(sph, new THREE.MeshBasicMaterial({ color: '#ffffff' }), [-.05 * s, .06 * s, .16 * s], [.05 * s, .06 * s, .02 * s]));
    e.add(M(sph, new THREE.MeshBasicMaterial({ color: '#ffffff' }), [.05 * s, -.07 * s, .16 * s], [.022 * s, .022 * s, .01 * s]));
    lids.push(e); g.add(e);
  }
  return open => lids.forEach(e => e.scale.y = Math.max(.08, open));
}
function blush(g, x, y, z, s = 1, sp = .62) {
  for (const sd of [-1, 1]) g.add(M(sph, new THREE.MeshStandardMaterial({ color: '#ff7f9a', transparent: true, opacity: .55, roughness: 1 }), [x + sd * sp * s, y, z], [.13 * s, .07 * s, .03 * s]));
}
// simple talking mouth: dark oval that opens
function mouth(g, p, s = 1) {
  const m = M(sph, toy('#5a1f1f', { roughness: .6 }), p, [.16 * s, .02 * s, .06 * s]);
  g.add(m); return open => { m.scale.y = (.02 + .13 * open) * s; };
}

export function makeMochi() { // orange kitten, snack thief, the funny one
  const root = new THREE.Group(); const fur = furMat('#ff8a2a'), cream = furMat('#fff1dc'), pink = toy('#ffb2a8');
  const body = pivot(root, [0, 0, 0]);
  body.add(M(sph, fur, [0, 1.25, 0], [.95, 1.0, .85])); body.add(M(sph, cream, [0, 1.15, .45], [.6, .65, .45]));
  const head = pivot(body, [0, 2.75, .1]);
  head.add(M(sph, fur, [0, 0, 0], [1.25, 1.08, 1.05])); head.add(M(sph, cream, [0, -.36, .78], [.42, .28, .3]));
  const ears = [];
  for (const sd of [-1, 1]) {
    const ear = pivot(head, [sd * .72, .8, 0]); ear.rotation.z = -sd * .38; ears.push(ear);
    ear.add(M(new THREE.ConeGeometry(.45, .85, 48), fur, [0, .15, 0], [1, 1, .7]));
    ear.add(M(new THREE.ConeGeometry(.28, .55, 32), pink, [0, .1, .14], [1, 1, .4]));
  }
  const setEyes = eyes(head, 0, .12, .88, 1.15, .4); blush(head, 0, -.25, .9, 1.05);
  head.add(M(sph, toy('#ff6f88'), [0, -.2, 1.06], [.11, .08, .07]));
  const setMouth = mouth(head, [0, -.42, 1.02], .9);
  const arms = [];
  for (const sd of [-1, 1]) { const a = pivot(body, [sd * .8, 1.75, .3]); a.add(M(sph, fur, [sd * .05, -.25, .05], [.28, .45, .28])); arms.push(a); body.add(M(sph, fur, [sd * .45, .3, .2], [.32, .25, .42])); }
  const tail = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(0, .8, -.7), new THREE.Vector3(.5, .9, -1.3), new THREE.Vector3(.9, 1.8, -1.2), new THREE.Vector3(.6, 2.4, -.9)]), 40, .16, 16), fur);
  tail.castShadow = true; const tailP = pivot(body, [0, 0, 0]); tailP.add(tail);
  return { name: 'Mochi', root, body, head, parts: { armL: arms[0], armR: arms[1], earL: ears[0], earR: ears[1], tail: tailP }, setEyes, setMouth };
}

export function makeLulu() { // pink baby elephant, clumsy but kind
  const root = new THREE.Group(); const sk = skinMat('#ff9cc4'), dk = skinMat('#ff8fb8');
  const body = pivot(root, [0, 0, 0]);
  body.add(M(sph, sk, [0, 1.35, 0], [1.25, 1.1, 1.1]));
  const legs = []; for (const x of [-.6, .6]) for (const z of [-.45, .45]) { const l = pivot(body, [x, .8, z]); l.add(M(new THREE.CylinderGeometry(.33, .36, .8, 32), sk, [0, -.4, 0])); legs.push(l); }
  const head = pivot(body, [0, 3.05, .35]); head.add(M(sph, sk, [0, 0, 0], [1.2, 1.1, 1.05]));
  const ears = []; for (const sd of [-1, 1]) { const e = pivot(head, [sd * 1.0, .15, -.1]); e.add(M(sph, sk, [sd * .3, 0, 0], [.75, .95, .18], [0, sd * .35, sd * .15])); e.add(M(sph, dk, [sd * .32, 0, .08], [.5, .7, .1], [0, sd * .35, sd * .15])); ears.push(e); }
  const trunk = pivot(head, [0, -.25, .95]);
  const tr = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(0, 0, 0), new THREE.Vector3(.05, -.6, .3), new THREE.Vector3(.35, -.75, .65), new THREE.Vector3(.75, -.3, .8), new THREE.Vector3(.85, .1, .7)]), 60, .2, 20), sk); tr.castShadow = true; trunk.add(tr);
  const setEyes = eyes(head, 0, .22, .86, 1.1, .4); blush(head, 0, -.18, .88, 1.0);
  const setMouth = mouth(head, [-.35, -.45, .85], .8);
  const bow = pivot(head, [.35, 1.0, .3]); for (const sd of [-1, 1]) bow.add(M(sph, toy('#ff3d7f'), [sd * .25, 0, 0], [.28, .18, .12], [0, 0, sd * .3])); bow.add(M(sph, toy('#ffd2e2'), [0, 0, .05], [.1, .1, .1]));
  return { name: 'Lulu', root, body, head, parts: { trunk, earL: ears[0], earR: ears[1], legs }, setEyes, setMouth };
}

export function makePip() { // blue penguin inventor with goggles; gadgets go boom
  const root = new THREE.Group(); const bl = featherMat('#1f78e0', { normalScale: new THREE.Vector2(.25, .25) }), wh = featherMat('#f6f8fb', { normalScale: new THREE.Vector2(.2, .2) }), or = toy('#ffae2a');
  const body = pivot(root, [0, 0, 0]);
  body.add(M(sph, bl, [0, 1.85, 0], [1.15, 1.75, 1.05])); body.add(M(sph, wh, [0, 1.65, .42], [.85, 1.35, .72]));
  const feet = []; for (const sd of [-1, 1]) { const f = pivot(body, [sd * .45, .08, .35]); f.add(M(sph, or, [0, 0, 0], [.4, .12, .55])); feet.push(f); }
  const wings = []; for (const sd of [-1, 1]) { const w = pivot(body, [sd * 1.0, 2.3, .1]); w.add(M(sph, bl, [sd * .1, -.55, 0], [.22, .75, .4])); w.rotation.z = sd * .25; wings.push(w); }
  // head region is part of the body capsule; a virtual head pivot holds face parts so nods move the face
  const head = pivot(body, [0, 2.75, 0]);
  head.add(M(new THREE.ConeGeometry(.22, .45, 32), or, [0, -.2, 1.1], [1, 1, .8], [Math.PI / 2, 0, 0]));
  const setEyes = eyes(head, 0, .2, .92, 1.0, .4); blush(head, 0, -.3, .95, .9, .6);
  const setMouth = mouth(head, [0, -.42, 1.02], .7);
  const gl = new THREE.MeshPhysicalMaterial({ color: '#dff4ff', transmission: .9, roughness: .05, thickness: .1, transparent: true });
  for (const sd of [-1, 1]) { head.add(M(new THREE.TorusGeometry(.34, .07, 16, 48), toy('#8a5a2a', { roughness: .5 }), [sd * .4, .2, 1.03])); head.add(M(new THREE.CircleGeometry(.33, 48), gl, [sd * .4, .2, 1.04])); }
  return { name: 'Pip', root, body, head, parts: { wingL: wings[0], wingR: wings[1], footL: feet[0], footR: feet[1] }, setEyes, setMouth };
}

export function makeKiwi() { // green parrot, copies everything at the worst moment (the meme one)
  const root = new THREE.Group(); const gr = featherMat('#3dbb36'), ye = featherMat('#fff27a'), re = featherMat('#ff4f3f'), bk = toy('#ff9a2a');
  const body = pivot(root, [0, 0, 0]);
  body.add(M(sph, gr, [0, 1.3, 0], [.95, 1.15, .85])); body.add(M(sph, ye, [0, 1.15, .45], [.6, .75, .45]));
  for (const sd of [-1, 1]) body.add(M(new THREE.CylinderGeometry(.06, .06, .5, 12), bk, [sd * .3, .05, .1]));
  for (let i = 0; i < 3; i++) body.add(M(sph, toy('#2a9fd0'), [(i - 1) * .15, .25, -.6], [.12, .55, .1], [.6, 0, (i - 1) * .3]));
  const head = pivot(body, [0, 2.75, .15]); head.add(M(sph, gr, [0, 0, 0], [1.05, 1.0, .95]));
  for (let i = 0; i < 3; i++) head.add(M(sph, re, [(i - 1) * .2, 1.0 + (i == 1 ? .15 : 0), -.15], [.12, .45, .12], [0, 0, (i - 1) * -.4]));
  const setEyes = eyes(head, 0, .15, .82, 1.0, .42); blush(head, 0, -.2, .8, .95, .6);
  head.add(M(new THREE.ConeGeometry(.28, .6, 32), bk, [0, -.18, 1.1], [1, 1, .8], [Math.PI / 2 + .25, 0, 0]));
  const jaw = pivot(head, [0, -.42, .95]); jaw.add(M(new THREE.ConeGeometry(.2, .32, 32), bk, [0, -.05, .1], [1, 1, .8], [Math.PI / 2 - .5, 0, 0]));
  const setMouth = open => { jaw.rotation.x = .7 * open; };
  const wings = []; for (const sd of [-1, 1]) { const w = pivot(body, [sd * .85, 1.9, -.1]); w.add(M(sph, gr, [sd * .4, 0, 0], [.35, .95, .25], [0, 0, sd * -.9])); w.add(M(sph, toy('#2a9fd0'), [sd * .7, .45, -.02], [.22, .5, .15], [0, 0, sd * -1.1])); wings.push(w); }
  return { name: 'Kiwi', root, body, head, parts: { wingL: wings[0], wingR: wings[1], jaw }, setEyes, setMouth };
}

export const CAST = { mochi: makeMochi, lulu: makeLulu, pip: makePip, kiwi: makeKiwi };

// Standard stage: soft toy-lighting look used in the brand art. Returns {renderer, scene, camera, sun}
export async function makeStage(canvas, W = 1080, H = 1920) {
  const { RoomEnvironment } = await import('three/addons/environments/RoomEnvironment.js');
  const R = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  R.setSize(W, H, false); R.setPixelRatio(1); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = .8;
  R.outputColorSpace = THREE.SRGBColorSpace; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
  const S = new THREE.Scene(); const pm = new THREE.PMREMGenerator(R); S.environment = pm.fromScene(new RoomEnvironment(), .04).texture;
  const cam = new THREE.PerspectiveCamera(35, W / H, .1, 300);
  const sun = new THREE.DirectionalLight('#fff3df', 2.4); sun.position.set(-6, 12, 8); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 8;
  Object.assign(sun.shadow.camera, { left: -12, right: 12, top: 12, bottom: -4 }); S.add(sun);
  const rim = new THREE.DirectionalLight('#bfe0ff', 1.6); rim.position.set(6, 5, -8); S.add(rim); S.add(new THREE.HemisphereLight('#dff1ff', '#f3d6a8', .6));
  return { renderer: R, scene: S, camera: cam, sun };
}
