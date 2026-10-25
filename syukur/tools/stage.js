// SYUKUR — 3D cartoon stage. One Three.js world drawn under the text scenes for the whole film.
// Every frame is a pure function of film time T (seconds): render(T) never reads the previous frame.
// Objects are placed by SCREEN position (px on the 1080x1920 frame) so they line up with the text layout.

const W = 1080, H = 1920;
const canvas = document.getElementById("stage-canvas");
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1);
renderer.setSize(W, H, false);

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(30, W / H, 0.1, 200);
const CAM = new THREE.Vector3(0, 2.2, 12), LOOK = new THREE.Vector3(0, 1.42, 0);
camera.position.copy(CAM); camera.lookAt(LOOK); camera.updateMatrixWorld(); camera.updateProjectionMatrix();

// ---------------------------------------------------------------- helpers
const clamp01 = (x) => Math.max(0, Math.min(1, x));
const k = (T, t0, d) => clamp01((T - t0) / d);
const eOutCubic = (x) => 1 - Math.pow(1 - x, 3);
const eInOut = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const eOutBack = (x, s = 1.9) => (x <= 0 ? 0 : 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2));
const eBounce = (x) => {
  const n = 7.5625, d = 2.75;
  if (x < 1 / d) return n * x * x;
  if (x < 2 / d) return n * (x -= 1.5 / d) * x + 0.75;
  if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + 0.9375;
  return n * (x -= 2.625 / d) * x + 0.984375;
};
const pop = (T, t0, d = 0.55) => eOutBack(k(T, t0, d));
const wave = (T, per, ph = 0) => Math.sin(((T + ph) / per) * Math.PI * 2);
function rng(seed) { return () => { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

function ray(sx, sy) {
  const v = new THREE.Vector3((sx / W) * 2 - 1, -((sy / H) * 2 - 1), 0.5).unproject(camera);
  return v.sub(CAM).normalize();
}
// point on the ground (y = 0) under screen pixel (sx, sy)
function ground(sx, sy) { const d = ray(sx, sy); return CAM.clone().addScaledVector(d, -CAM.y / d.y); }
// point on the plane z = z0 under screen pixel (sx, sy)
function plane(sx, sy, z0 = 0) { const d = ray(sx, sy); return CAM.clone().addScaledVector(d, (z0 - CAM.z) / d.z); }
// world units per screen px at a world point
function upp(p) { const dist = p.clone().sub(CAM).dot(LOOK.clone().sub(CAM).normalize()); return (2 * dist * Math.tan((15 * Math.PI) / 180)) / H; }

// ---------------------------------------------------------------- materials
const matCache = {};
function M(color, o = {}) {
  const key = color + JSON.stringify(o);
  if (!matCache[key]) matCache[key] = new THREE.MeshStandardMaterial(Object.assign({ color, roughness: 0.55, metalness: 0 }, o));
  return matCache[key];
}
const E = (color, i = 1) => M(color, { emissive: color, emissiveIntensity: i });
function mesh(geo, mat, x = 0, y = 0, z = 0, sx = 1, sy = 1, sz = 1) { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.scale.set(sx, sy, sz); return m; }
function group(...kids) { const g = new THREE.Group(); kids.forEach((c) => c && g.add(c)); return g; }
const SPH = (r, w = 32) => new THREE.SphereGeometry(r, w, Math.round(w * 0.75));
const CYL = (rt, rb, h, s = 32) => new THREE.CylinderGeometry(rt, rb, h, s);
const CAP = (r, l) => new THREE.CapsuleGeometry(r, l, 8, 20);
const BOX = (w, h, d) => new THREE.BoxGeometry(w, h, d);

function canvasTex(w, h, draw) { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); return t; }
const SHADOW_TEX = canvasTex(128, 128, (g) => { const r = g.createRadialGradient(64, 64, 4, 64, 64, 62); r.addColorStop(0, "rgba(0,0,0,0.38)"); r.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = r; g.fillRect(0, 0, 128, 128); });
function blob(r = 1) { const m = new THREE.Mesh(new THREE.PlaneGeometry(r * 2, r * 2), new THREE.MeshBasicMaterial({ map: SHADOW_TEX, transparent: true, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.position.y = 0.012; return m; }
const GLOW_TEX = canvasTex(256, 256, (g) => { const r = g.createRadialGradient(128, 128, 8, 128, 128, 126); r.addColorStop(0, "rgba(255,230,150,0.95)"); r.addColorStop(0.4, "rgba(255,210,110,0.35)"); r.addColorStop(1, "rgba(255,200,90,0)"); g.fillStyle = r; g.fillRect(0, 0, 256, 256); });
function glow(size, opacity = 1) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: GLOW_TEX, transparent: true, depthWrite: false, opacity })); s.scale.set(size, size, 1); return s; }
function textSprite(text, color, px = 160) {
  const t = canvasTex(512, 256, (g, w, h) => { g.font = `900 ${px}px Nunito, sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 18; g.strokeStyle = "#FFFFFF"; g.strokeText(text, w / 2, h / 2); g.fillStyle = color; g.fillText(text, w / 2, h / 2); });
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, transparent: true, depthWrite: false })); s.scale.set(2, 1, 1); return s;
}

// ---------------------------------------------------------------- characters
const SKIN = "#F5C9A0";
function makeChar(o = {}) {
  const shirt = o.shirt || "#1E7A70", pants = o.pants || "#25324A", head = o.head || "kopiah";
  const root = new THREE.Group(), body = new THREE.Group();
  root.add(body);
  // legs + feet
  for (const s of [-1, 1]) {
    body.add(mesh(CAP(0.15, 0.32), M(pants), s * 0.18, 0.34, 0));
    body.add(mesh(SPH(0.17), M("#3A2A22"), s * 0.18, 0.09, 0.08, 1, 0.62, 1.45));
  }
  const torso = mesh(CAP(0.42, 0.46), M(shirt), 0, 1.06, 0);
  body.add(torso);
  body.add(mesh(CYL(0.42, 0.44, 0.08), M(pants), 0, 0.68, 0)); // belt line
  // arms (pivot at shoulders)
  const arms = [];
  for (const s of [-1, 1]) {
    const piv = new THREE.Group(); piv.position.set(s * 0.46, 1.42, 0);
    piv.add(mesh(CAP(0.13, 0.42), M(shirt), 0, -0.3, 0));
    piv.add(mesh(SPH(0.14), M(SKIN), 0, -0.6, 0));
    body.add(piv); arms.push(piv);
  }
  // head
  const hd = new THREE.Group(); hd.position.set(0, 2.2, 0); body.add(hd);
  let faceZ = 0.56;
  if (head === "tudung") {
    const hj = o.hijab || "#F2B33D";
    hd.add(mesh(SPH(0.68), M(hj), 0, 0.02, -0.06));
    hd.add(mesh(new THREE.ConeGeometry(0.82, 0.95, 32, 1, true), M(hj, { side: THREE.DoubleSide }), 0, -0.55, -0.02));
    hd.add(mesh(SPH(0.5), M(SKIN), 0, -0.04, 0.2, 1, 1.05, 0.9));
    faceZ = 0.62;
  } else {
    hd.add(mesh(SPH(0.6), M(SKIN), 0, 0, 0));
    for (const s of [-1, 1]) hd.add(mesh(SPH(0.13), M(SKIN), s * 0.6, -0.02, 0, 0.6, 1, 0.8)); // ears
    if (head === "kopiah") hd.add(mesh(CYL(0.47, 0.5, 0.3), M("#FFFFFF", { roughness: 0.8 }), 0, 0.5, -0.04));
    else if (head === "songkok") hd.add(mesh(CYL(0.47, 0.5, 0.32), M("#1D2B36", { roughness: 0.7 }), 0, 0.5, -0.04));
    else hd.add(mesh(SPH(0.62, 32), M("#2B1E18"), 0, 0.12, -0.06, 1, 0.82, 1));
  }
  // face
  const eyes = [];
  for (const s of [-1, 1]) {
    const e = mesh(SPH(0.085), M("#1B1B24", { roughness: 0.3 }), s * 0.2, 0.04, faceZ - 0.05, 1, 1.35, 0.6);
    e.add(mesh(SPH(0.032), E("#FFFFFF", 1), 0.03, 0.05, 0.07));
    hd.add(e); eyes.push(e);
    hd.add(mesh(SPH(0.09), M("#F59A8E", { transparent: true, opacity: 0.75 }), s * 0.36, -0.12, faceZ - 0.12, 1, 0.6, 0.5));
  }
  const mouth = mesh(new THREE.TorusGeometry(0.1, 0.026, 8, 20, Math.PI), M("#7A2E2E"), 0, -0.17, faceZ - 0.02);
  mouth.rotation.z = Math.PI;
  hd.add(mouth);
  root.add(blob(0.75));
  const ch = { root, body, hd, arms, eyes, mouth, extra: null };
  ch.pose = (name, T, ph = 0) => {
    const P = {
      stand: [0, 0.14, 0, 0.14], doa: [-1.25, -0.32, -1.25, -0.32], look: [-2.55, -0.42, -2.55, -0.42],
      fold: [-1.05, -0.85, -1.05, -0.85], hug: [-0.95, -0.95, -0.95, -0.95], carry: [-2.95, -0.12, -2.95, -0.12],
      give: [0, 0.14, -1.35, 0.05], wave: [0, 0.14, 0, 2.5], sad: [0, 0.05, 0, 0.05],
    }[name];
    // arms[0] is left (x<0): z rotation outward is negative for left
    arms[0].rotation.set(P[0], 0, -P[1]);
    arms[1].rotation.set(P[2], 0, P[3]);
    if (name === "wave") arms[1].rotation.z = 2.5 + 0.25 * wave(T, 0.6, ph);
    const breathe = 1 + 0.015 * wave(T, 2.2, ph);
    torso.scale.set(1, breathe, 1);
    body.position.y = 0.03 * Math.max(0, wave(T, 1.1, ph));
    hd.rotation.z = 0.05 * wave(T, 2.6, ph);
    const blink = ((T + ph * 1.7) % 3.1) < 0.12 ? 0.15 : 1;
    eyes.forEach((e) => (e.scale.y = 1.35 * blink));
    mouth.rotation.z = name === "sad" ? 0 : Math.PI;
    mouth.position.y = name === "sad" ? -0.24 : -0.17;
  };
  return ch;
}
function binoculars() {
  const g = group();
  for (const s of [-1, 1]) { const c = mesh(CYL(0.11, 0.13, 0.32), M("#26303F"), s * 0.15, 0, 0); c.rotation.x = Math.PI / 2; g.add(c); g.add(mesh(CYL(0.09, 0.09, 0.02), M("#7FB3E0", { roughness: 0.2 }), s * 0.15, 0, 0.17).rotateX(Math.PI / 2)); }
  g.add(mesh(BOX(0.12, 0.08, 0.12), M("#26303F")));
  return g;
}

// ---------------------------------------------------------------- props
function house(o = {}) {
  const wall = o.wall || "#FFF8EE", roof = o.roof || "#E8664A", big = !!o.big;
  const g = group();
  const w = big ? 2.4 : 1.8, h = big ? 2.3 : 1.35, d = big ? 1.8 : 1.5;
  g.add(mesh(BOX(w, h, d), M(wall), 0, h / 2, 0));
  const r = mesh(new THREE.ConeGeometry(w * 0.86, big ? 1.2 : 1.0, 4), M(roof), 0, h + (big ? 0.6 : 0.5), 0);
  r.rotation.y = Math.PI / 4; r.scale.set(1, 1, d / w + 0.15); g.add(r);
  g.add(mesh(BOX(0.42, 0.75, 0.06), M(o.door || "#1E7A70"), 0, 0.375, d / 2 + 0.02));
  const win = (x, y) => { g.add(mesh(BOX(0.42, 0.38, 0.05), M(big ? "#FFD27A" : "#BFE3F5", { emissive: big ? "#FFB84D" : "#000", emissiveIntensity: big ? 0.35 : 0 }), x, y, d / 2 + 0.02)); g.add(mesh(BOX(0.5, 0.06, 0.08), M("#FFFFFF"), x, y - 0.22, d / 2 + 0.04)); };
  win(-w * 0.3, h * 0.6); win(w * 0.3, h * 0.6);
  if (big) { win(-w * 0.3, h * 0.25); win(w * 0.3, h * 0.25); g.add(mesh(BOX(0.25, 0.7, 0.25), M("#B5533C"), w * 0.28, h + 0.9, -0.2)); }
  g.add(blob(w * 0.9));
  return g;
}
function car(color = "#D94A3D") {
  const g = group();
  g.add(mesh(CAP(0.42, 1.5), M(color, { roughness: 0.35, metalness: 0.1 }), 0, 0.62, 0, 1, 0.75, 1).rotateZ(Math.PI / 2));
  g.add(mesh(SPH(0.62), M(color, { roughness: 0.35, metalness: 0.1 }), -0.1, 0.98, 0, 1.15, 0.62, 0.95));
  g.add(mesh(SPH(0.6), M("#BFE3F5", { roughness: 0.15 }), -0.1, 1.0, 0.02, 1.05, 0.5, 0.9));
  for (const x of [-0.75, 0.75]) for (const z of [-0.4, 0.4]) { const wl = mesh(CYL(0.28, 0.28, 0.2), M("#22262E"), x, 0.3, z); wl.rotation.x = Math.PI / 2; g.add(wl); g.add(mesh(CYL(0.12, 0.12, 0.22), M("#C9D1D9", { metalness: 0.4, roughness: 0.3 }), x, 0.3, z).rotateX(Math.PI / 2)); }
  g.add(mesh(SPH(0.09), E("#FFF3B0", 0.8), 1.2, 0.62, 0.25)); g.add(mesh(SPH(0.09), E("#FFF3B0", 0.8), 1.2, 0.62, -0.25));
  g.add(blob(1.4));
  return g;
}
function coins(n = 4) {
  const g = group();
  for (let i = 0; i < n; i++) g.add(mesh(CYL(0.45, 0.45, 0.14), M("#F2B33D", { metalness: 0.55, roughness: 0.3 }), (i % 2) * 0.05, 0.07 + i * 0.15, 0));
  g.add(blob(0.6));
  return g;
}
function gift(color = "#E8664A", rib = "#F2B33D", s = 1) {
  const g = group();
  g.add(mesh(BOX(1, 0.8, 1), M(color), 0, 0.4, 0));
  g.add(mesh(BOX(1.1, 0.22, 1.1), M(color), 0, 0.88, 0));
  g.add(mesh(BOX(0.2, 1.0, 1.12), M(rib), 0, 0.5, 0)); g.add(mesh(BOX(1.12, 1.0, 0.2), M(rib), 0, 0.5, 0));
  for (const s2 of [-1, 1]) { const b = mesh(new THREE.TorusGeometry(0.17, 0.07, 10, 24), M(rib), s2 * 0.17, 1.12, 0); b.rotation.y = Math.PI / 2 * 0; b.rotation.z = s2 * 0.5; g.add(b); }
  g.add(blob(0.8));
  g.scale.setScalar(s);
  return g;
}
const HEART_SHAPE = (() => { const s = new THREE.Shape(); s.moveTo(0, -0.55); s.bezierCurveTo(-0.9, 0.05, -0.55, 0.75, 0, 0.32); s.bezierCurveTo(0.55, 0.75, 0.9, 0.05, 0, -0.55); return s; })();
function heart(color = "#E5484D") { const geo = new THREE.ExtrudeGeometry(HEART_SHAPE, { depth: 0.25, bevelEnabled: true, bevelThickness: 0.12, bevelSize: 0.1, bevelSegments: 6, curveSegments: 24 }); geo.center(); return group(mesh(geo, M(color, { roughness: 0.35 }))); }
function bowl() {
  const g = group();
  g.add(mesh(new THREE.SphereGeometry(0.75, 32, 16, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), M("#1E7A70", { side: THREE.DoubleSide }), 0, 0.75, 0));
  g.add(mesh(SPH(0.7), M("#FFFFFF", { roughness: 0.9 }), 0, 0.78, 0, 1, 0.45, 1));
  g.add(mesh(new THREE.TorusGeometry(0.74, 0.05, 8, 40), M("#13534F"), 0, 0.75, 0).rotateX(Math.PI / 2));
  for (const x of [-0.25, 0.25]) g.add(mesh(CYL(0.02, 0.02, 1.4), M("#B5803C"), x, 1.3, -0.1).rotateZ(x * 0.4));
  return g;
}
function family() {
  const g = group();
  const a = makeChar({ shirt: "#1E7A70" }), b = makeChar({ shirt: "#E8664A", head: "tudung", hijab: "#F2B33D" }), c = makeChar({ shirt: "#6FA77F", head: "hair" });
  a.root.position.set(-0.75, 0, 0); b.root.position.set(0.75, 0, 0); c.root.position.set(0, 0, 0.4); c.root.scale.setScalar(0.62);
  [a, b, c].forEach((x) => { x.pose("stand", 0); g.add(x.root); });
  g.userData.chars = [a, b, c];
  return g;
}
function cloud(color = "#FFFFFF", dark = false) {
  const g = group();
  const m = M(color, { roughness: 0.95 });
  [[-0.9, 0, 0.7], [0, 0.35, 0.95], [0.9, 0, 0.75], [0.35, -0.15, 0.7], [-0.4, -0.15, 0.7]].forEach(([x, y, r]) => g.add(mesh(SPH(r, 24), m, x, y, 0)));
  return g;
}
function tree() { const g = group(mesh(CYL(0.16, 0.22, 1.2), M("#8A5A3B"), 0, 0.6, 0)); [[0, 1.75, 0.75], [-0.5, 1.35, 0.55], [0.5, 1.4, 0.55]].forEach(([x, y, r]) => g.add(mesh(SPH(r, 24), M("#6FA77F", { roughness: 0.8 }), x, y, 0))); g.add(blob(0.9)); return g; }
function fence(len = 8) { const g = group(); for (let x = 0; x <= len; x += 0.55) { g.add(mesh(BOX(0.22, 1.1, 0.12), M("#FFF1DA"), x, 0.55, 0)); g.add(mesh(new THREE.ConeGeometry(0.16, 0.22, 4), M("#FFF1DA"), x, 1.21, 0).rotateY(Math.PI / 4)); } g.add(mesh(BOX(len, 0.12, 0.08), M("#FFE7C2"), len / 2, 0.75, 0.08)); g.add(mesh(BOX(len, 0.12, 0.08), M("#FFE7C2"), len / 2, 0.35, 0.08)); return g; }
function thoughtBubble(inner) {
  const g = group();
  const m = M("#FFFFFF", { roughness: 0.9 });
  g.add(mesh(SPH(1.0, 32), m, 0, 0, -0.3, 1.55, 1.05, 0.45));
  g.add(mesh(SPH(0.18), m, -1.3, -1.2, -0.3)); g.add(mesh(SPH(0.28), m, -1.0, -0.95, -0.3));
  if (inner) g.add(inner);
  return g;
}
function banSign() { const g = group(); const t = mesh(new THREE.TorusGeometry(1.0, 0.13, 16, 48), M("#E5484D", { roughness: 0.35 })); g.add(t); const b = mesh(BOX(1.95, 0.24, 0.24), M("#E5484D", { roughness: 0.35 })); b.rotation.z = -Math.PI / 4; g.add(b); return g; }
function balance(left, right) {
  const post = group(mesh(CYL(0.08, 0.1, 2.6), M("#2B3446", { metalness: 0.3, roughness: 0.4 }), 0, 1.3, 0), mesh(CYL(0.55, 0.7, 0.18), M("#2B3446", { metalness: 0.3, roughness: 0.4 }), 0, 0.09, 0), blob(1.0));
  const beam = new THREE.Group(); beam.position.y = 2.6;
  beam.add(mesh(BOX(3.4, 0.14, 0.14), M("#2B3446", { metalness: 0.3, roughness: 0.4 })));
  beam.add(mesh(SPH(0.2), M("#F2B33D", { metalness: 0.5, roughness: 0.3 })));
  const pans = [];
  for (const [s, cont] of [[-1, left], [1, right]]) {
    const pan = new THREE.Group(); pan.position.set(s * 1.6, 0, 0);
    pan.add(mesh(CYL(0.012, 0.012, 1.0), M("#2B3446"), 0, -0.5, 0));
    const dish = mesh(new THREE.SphereGeometry(0.62, 32, 12, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), M("#F2B33D", { metalness: 0.5, roughness: 0.3, side: THREE.DoubleSide }), 0, -0.85, 0, 1, 0.35, 1);
    pan.add(dish); cont.position.y = -0.85; pan.add(cont);
    beam.add(pan); pans.push(pan);
  }
  return { post, beam, pans };
}
const CRESCENT = (() => { const s = new THREE.Shape(); s.absarc(0, 0, 1, Math.PI * 0.35, Math.PI * 1.65, false); s.absarc(0.42, 0, 0.82, Math.PI * 1.45, Math.PI * 0.55, true); return s; })();
function moon(color = "#FFD27A") { const geo = new THREE.ExtrudeGeometry(CRESCENT, { depth: 0.18, bevelEnabled: true, bevelThickness: 0.08, bevelSize: 0.06, bevelSegments: 4, curveSegments: 40 }); geo.center(); const g = group(mesh(geo, E(color, 0.85))); g.add(glow(5, 0.55)); return g; }
const STAR = (() => { const s = new THREE.Shape(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 0.42 : 1, a = (i / 10) * Math.PI * 2 + Math.PI / 2; const x = Math.cos(a) * r, y = Math.sin(a) * r; i ? s.lineTo(x, y) : s.moveTo(x, y); } s.closePath(); return s; })();
function star(color = "#FFD27A") { const geo = new THREE.ExtrudeGeometry(STAR, { depth: 0.2, bevelEnabled: true, bevelThickness: 0.08, bevelSize: 0.06, bevelSegments: 3 }); geo.center(); return group(mesh(geo, E(color, 0.7))); }
function lantern() {
  const g = group();
  g.add(mesh(CYL(0.015, 0.015, 3.0), M("#C9A24A"), 0, 1.5, 0));
  g.add(mesh(new THREE.ConeGeometry(0.42, 0.35, 8), M("#E0A43A", { metalness: 0.5, roughness: 0.35 }), 0, 0.05, 0));
  g.add(mesh(SPH(0.42, 8), E("#FFD27A", 0.9), 0, -0.45, 0, 1, 1.35, 1));
  g.add(mesh(CYL(0.3, 0.2, 0.18, 8), M("#E0A43A", { metalness: 0.5, roughness: 0.35 }), 0, -1.05, 0));
  const gl = glow(2.6, 0.7); gl.position.y = -0.45; g.add(gl);
  return g;
}
function rehal() {
  const g = group();
  for (const s of [-1, 1]) { const leg = mesh(BOX(0.18, 2.1, 0.5), M("#8A5A3B", { roughness: 0.6 }), 0, 0.75, 0); leg.rotation.z = s * 0.6; g.add(leg); }
  for (const s of [-1, 1]) { const p = mesh(BOX(1.15, 0.08, 0.95), M("#FFF4E0"), s * 0.56, 1.58, 0.05); p.rotation.z = s * 0.2; g.add(p); const c = mesh(BOX(1.2, 0.06, 1.0), M("#1E7A70"), s * 0.57, 1.53, 0.05); c.rotation.z = s * 0.2; g.add(c); }
  for (let i = 0; i < 4; i++) for (const s of [-1, 1]) { const l = mesh(BOX(0.8, 0.012, 0.03), M("#9C8B6E"), s * 0.56, 1.63, -0.25 + i * 0.16); l.rotation.z = s * 0.2; g.add(l); }
  g.add(blob(1.2));
  return g;
}
function sajadah() { const g = group(mesh(BOX(1.6, 0.05, 2.4), M("#1E7A70"), 0, 0.03, 0), mesh(BOX(1.4, 0.06, 2.2), M("#13534F"), 0, 0.04, 0), mesh(CYL(0.4, 0.4, 0.07, 32, 1), M("#F2B33D"), 0, 0.05, -0.75, 1, 1, 0.8)); return g; }
function orb() { const g = group(mesh(SPH(0.45), E("#FFD27A", 1.0))); g.add(glow(3.2, 0.9)); const st = star("#FFFFFF"); st.scale.setScalar(0.25); st.position.z = 0.5; g.add(st); return g; }
function globeObj() {
  const g = group(mesh(SPH(1.6, 48), M("#4F8FC0", { roughness: 0.45 })));
  const r = rng(7);
  for (let i = 0; i < 14; i++) { const th = r() * Math.PI * 2, ph = 0.4 + r() * 2.3; const p = new THREE.Vector3(Math.sin(ph) * Math.cos(th), Math.cos(ph), Math.sin(ph) * Math.sin(th)).multiplyScalar(1.5); const c = mesh(SPH(0.35 + r() * 0.3, 20), M("#7CC08E", { roughness: 0.7 }), p.x, p.y, p.z, 1, 1, 0.45); c.lookAt(p.clone().multiplyScalar(2)); g.add(c); }
  return g;
}
function stormCloud() {
  const g = group();
  const c = cloud("#4A3F57"); c.scale.setScalar(1.25); g.add(c);
  const bolt = (() => { const s = new THREE.Shape(); s.moveTo(-0.1, 0); s.lineTo(-0.55, -1.2); s.lineTo(-0.1, -1.2); s.lineTo(-0.35, -2.3); s.lineTo(0.55, -0.85); s.lineTo(0.05, -0.85); s.lineTo(0.3, 0); s.closePath(); const geo = new THREE.ExtrudeGeometry(s, { depth: 0.15, bevelEnabled: true, bevelThickness: 0.05, bevelSize: 0.04, bevelSegments: 2 }); return mesh(geo, E("#FFD23F", 1.0), 0, -0.3, 0.2); })();
  g.add(bolt); g.userData.bolt = bolt;
  const rain = [];
  for (let i = 0; i < 9; i++) { const d = mesh(CAP(0.035, 0.25), M("#9DB7DE", { roughness: 0.2 }), -1.4 + i * 0.35, -1.0, 0.3 - (i % 3) * 0.2); d.rotation.z = 0.25; g.add(d); rain.push(d); }
  g.userData.rain = rain;
  return g;
}
function boulder() { const g = group(mesh(new THREE.DodecahedronGeometry(0.9, 1), M("#7C7F8C", { roughness: 0.9, flatShading: true }), 0, 0, 0, 1.15, 0.9, 1)); return g; }
function hourglass() {
  const g = group();
  const wood = M("#8A5A3B", { roughness: 0.6 });
  g.add(mesh(CYL(0.62, 0.62, 0.14), wood, 0, 0.07, 0)); g.add(mesh(CYL(0.62, 0.62, 0.14), wood, 0, 1.93, 0));
  for (const [x, z] of [[-0.5, 0.25], [0.5, 0.25], [0, -0.5]]) g.add(mesh(CYL(0.05, 0.05, 1.8), wood, x, 1.0, z));
  const glass = M("#CFE9F7", { transparent: true, opacity: 0.45, roughness: 0.1 });
  g.add(mesh(new THREE.ConeGeometry(0.45, 0.85, 32, 1, true), glass, 0, 1.43, 0).rotateX(Math.PI));
  g.add(mesh(new THREE.ConeGeometry(0.45, 0.85, 32, 1, true), glass, 0, 0.57, 0));
  g.add(mesh(new THREE.ConeGeometry(0.33, 0.45, 32), M("#F2B33D"), 0, 1.55, 0).rotateX(Math.PI));
  g.add(mesh(new THREE.ConeGeometry(0.4, 0.35, 32), M("#F2B33D"), 0, 0.32, 0));
  g.add(blob(0.8));
  return g;
}
function calendar() {
  const g = group(mesh(BOX(1.3, 1.4, 0.25), M("#FFFFFF"), 0, 0.7, 0), mesh(BOX(1.32, 0.38, 0.28), M("#E8664A"), 0, 1.25, 0));
  const t = textSprite("7", "#1D2B36", 200); t.scale.set(1.6, 0.8, 1); t.position.set(0, 0.6, 0.2); g.add(t);
  g.add(blob(0.8));
  return g;
}
function gate() {
  const g = group();
  const white = M("#FFFFFF", { roughness: 0.5 }), gold = M("#F2B33D", { metalness: 0.4, roughness: 0.3 });
  for (const s of [-1, 1]) { g.add(mesh(CYL(0.22, 0.26, 2.4), white, s * 1.1, 1.2, 0)); g.add(mesh(SPH(0.28), gold, s * 1.1, 2.5, 0)); }
  g.add(mesh(new THREE.TorusGeometry(1.1, 0.18, 16, 40, Math.PI), white, 0, 2.4, 0));
  g.add(mesh(new THREE.CircleGeometry(1.0, 32, 0, Math.PI), E("#FFE9A8", 1), 0, 2.4, -0.05));
  g.add(mesh(new THREE.PlaneGeometry(2.0, 2.4), E("#FFE9A8", 1), 0, 1.2, -0.05));
  const gl = glow(6, 0.8); gl.position.set(0, 1.8, -0.2); g.add(gl);
  const c1 = cloud(); c1.scale.setScalar(0.55); c1.position.set(-1.5, 0.2, 0.4); g.add(c1);
  const c2 = cloud(); c2.scale.setScalar(0.5); c2.position.set(1.5, 0.15, 0.4); g.add(c2);
  return g;
}
const RAYS_TEX = canvasTex(1024, 1024, (g) => { g.translate(512, 512); for (let i = 0; i < 24; i++) { g.rotate((Math.PI * 2) / 24); g.beginPath(); g.moveTo(0, 0); g.lineTo(600, -70); g.lineTo(600, 70); g.closePath(); const gr = g.createLinearGradient(0, 0, 600, 0); gr.addColorStop(0, "rgba(255,226,140,0.55)"); gr.addColorStop(1, "rgba(255,226,140,0)"); g.fillStyle = gr; g.fill(); } });
function rays(size, opacity = 1) { const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshBasicMaterial({ map: RAYS_TEX, transparent: true, depthWrite: false, opacity })); return m; }
function stone() { return group(mesh(CYL(0.42, 0.48, 0.12, 20), M("#C79A6B", { roughness: 0.8 }), 0, 0.06, 0, 1, 1, 0.7)); }
function sparkle() { const s = star("#FFE38A"); return s; }

// ---------------------------------------------------------------- world: sky, ground, light
function gradTex(top, bottom) { return canvasTex(8, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, top); gr.addColorStop(1, bottom); g.fillStyle = gr; g.fillRect(0, 0, w, h); }); }
const sky = new THREE.Mesh(new THREE.PlaneGeometry(90, 70), new THREE.MeshBasicMaterial({ fog: false }));
sky.position.set(0, 8, -40); scene.add(sky);
const groundMesh = new THREE.Mesh(new THREE.CircleGeometry(60, 64), new THREE.MeshBasicMaterial({ color: "#9CC9A6" }));
groundMesh.rotation.x = -Math.PI / 2; scene.add(groundMesh);
const hills = group();
[[-12, -22, 9], [6, -26, 11], [18, -20, 8], [-24, -30, 12]].forEach(([x, z, r]) => hills.add(mesh(SPH(r, 40), new THREE.MeshLambertMaterial({ color: "#7DB58B" }), x, -r * 0.62, z, 1.4, 1, 1)));
scene.add(hills);
const hemi = new THREE.HemisphereLight("#FFFFFF", "#B9A58C", 0.62); scene.add(hemi);
const key = new THREE.DirectionalLight("#FFF1DD", 0.85); key.position.set(-5, 9, 8); scene.add(key);
const rim = new THREE.DirectionalLight("#CFE3FF", 0.5); rim.position.set(6, 5, -8); scene.add(rim);
scene.fog = new THREE.Fog("#FFFFFF", 30, 75);

// ---------------------------------------------------------------- sets
const SETS = [];
function addSet(start, look, build) {
  const g = new THREE.Group(); g.visible = false; scene.add(g);
  const s = { start, g, look, update: null };
  s.update = build(g, s);
  SETS.push(s);
}
function at(obj, p, px, refH) { obj.position.copy(p); if (px) obj.scale.setScalar((px * upp(p)) / refH); obj.userData.s = obj.scale.x; return obj; }
const CH_H = 2.85; // character height in its own units

// look: {sky:[top,bottom], ground, hills, fog, hemi, key, night}
const DAY = (top, bottom, gr, hl, extra = {}) => Object.assign({ sky: [top, bottom], ground: gr, hills: hl, fog: bottom, hemi: 0.62, key: 0.85 }, extra);
const NIGHT = (top, bottom, gr, hl) => ({ sky: [top, bottom], ground: gr, hills: hl, fog: bottom, hemi: 0.42, key: 0.5, night: true });

// S01 hook
addSet(0, DAY("#FFE9C9", "#FFF6E6", "#9CC9A6", "#7DB58B"), (g) => {
  const me = makeChar({ shirt: "#1E7A70" }); const bin = binoculars(); bin.position.set(0, 0.06, 0.72); me.hd.add(bin);
  g.add(at(me.root, ground(430, 1440), 560, CH_H)); me.root.rotation.y = 0.35;
  const myHouse = at(house({ roof: "#E8664A" }), ground(200, 1250), 330, 2.4); g.add(myHouse);
  const fen = fence(9); at(fen, ground(600, 1270), null); fen.position.x = ground(600, 1270).x; g.add(fen);
  const big = at(house({ big: true, roof: "#1E7A70", door: "#E8664A" }), ground(850, 1235), 520, 4.1); g.add(big);
  const cr = at(car("#D94A3D"), ground(800, 1470), 230, 1.3); g.add(cr);
  const tb = thoughtBubble(group(at(coins(4), new THREE.Vector3(-0.55, -0.45, 0), null), at(car("#F2B33D"), new THREE.Vector3(0.55, -0.45, 0), null)));
  tb.children[tb.children.length - 1].children[1].scale.setScalar(0.45); tb.children[tb.children.length - 1].children[0].scale.setScalar(0.75);
  at(tb, plane(690, 790, 0), 300, 2.1); g.add(tb);
  const cl = at(cloud(), plane(180, 640, -6), 230, 2.4); g.add(cl);
  const tr = at(tree(), ground(80, 1190), 300, 2.5); g.add(tr);
  return (T) => {
    me.pose("look", T); me.hd.rotation.y = -0.25;
    big.scale.setScalar(big.userData.s * pop(T, 6.4));
    cr.position.x = ground(800, 1470).x + 6 * (1 - eOutCubic(k(T, 7.0, 0.8)));
    tb.scale.setScalar(tb.userData.s * pop(T, 8.3));
    cl.position.x = plane(180, 640, -6).x + T * 0.12;
  };
});

// S02 nampak
addSet(9.6, DAY("#DDEFD8", "#F1F8EC", "#9CC9A6", "#7DB58B"), (g) => {
  const me = makeChar({ shirt: "#1E7A70" }); const bin = binoculars(); bin.position.set(0, 0.06, 0.72); me.hd.add(bin);
  g.add(at(me.root, ground(540, 1460), 560, CH_H));
  const items = [
    [at(house({ roof: "#E8664A" }), plane(220, 900, 1), 200, 2.4), 12.1],
    [at(family(), plane(840, 930, 1), 210, 2.85), 12.9],
    [at(heart(), plane(220, 1150, 1), 150, 1.3), 14.1],
    [at(bowl(), plane(840, 1180, 1), 150, 1.6), 15.0],
  ];
  items.forEach(([o]) => g.add(o));
  const tb = thoughtBubble(group(at(car("#D94A3D"), new THREE.Vector3(-0.5, -0.45, 0), null), at(coins(3), new THREE.Vector3(0.65, -0.45, 0), null)));
  tb.children[tb.children.length - 1].children[0].scale.setScalar(0.45); tb.children[tb.children.length - 1].children[1].scale.setScalar(0.7);
  at(tb, plane(560, 690, 0), 280, 2.1); g.add(tb);
  return (T) => {
    me.pose("look", T);
    me.hd.rotation.y = T > 17.6 ? -0.5 * eOutCubic(k(T, 17.6, 0.5)) : 0;
    items.forEach(([o, t0], i) => { const dim = 1 - 0.35 * k(T, 17.7, 0.4); o.scale.setScalar(o.userData.s * pop(T, t0) * dim); o.rotation.y = 0.35 * wave(T, 4, i); o.position.y = o.userData.y0 ?? (o.userData.y0 = o.position.y); o.position.y = o.userData.y0 + 0.08 * wave(T, 2.4, i * 0.6); });
    tb.scale.setScalar(tb.userData.s * pop(T, 18.3));
  };
});

// S03 bandingkan
addSet(20.75, DAY("#FFDDB8", "#FFF0DF", "#F2C9A0", "#E9A979"), (g) => {
  const L = house({ roof: "#E8664A" }); L.scale.setScalar(0.38); const R = house({ big: true, roof: "#1E7A70" }); R.scale.setScalar(0.3);
  const bal = balance(L, R);
  const rig = group(bal.post, bal.beam); at(rig, ground(540, 1420), 640, 3.2); g.add(rig);
  const ban = at(banSign(), plane(540, 1010, 2.5), 620, 2.2); g.add(ban);
  return (T) => {
    rig.scale.setScalar(rig.userData.s * pop(T, 23.3, 0.6));
    let a = 0;
    a += -0.16 * eInOut(k(T, 25.0, 0.9)); a += 0.32 * eInOut(k(T, 28.2, 1.2)); a += -0.26 * eInOut(k(T, 30.2, 1.2));
    bal.beam.rotation.z = a; bal.pans.forEach((p) => (p.rotation.z = -a));
    const s = k(T, 26.65, 0.32); ban.scale.setScalar(ban.userData.s * (s > 0 ? 2.2 - 1.2 * eOutCubic(s) : 0)); ban.rotation.z = -0.14 * eOutCubic(s);
  };
});

// S04 tunggu (card is HTML)
addSet(32.45, DAY("#1E6B64", "#2C8378", "#1E7A70", "#155E58"), (g) => {
  const sun = at(group(mesh(SPH(1), E("#F2B33D", 0.8)), glow(4, 0.6)), plane(910, 1300, -3), 230, 2); g.add(sun);
  const cr = at(car("#E8664A"), ground(180, 1500), 260, 1.3); cr.rotation.y = 0.5; g.add(cr);
  const cn = at(coins(5), ground(330, 1560), 130, 0.8); g.add(cn);
  const hs = at(house({ big: true, roof: "#F2B33D" }), ground(880, 1450), 360, 4.1); hs.rotation.y = -0.4; g.add(hs);
  return (T) => {
    sun.position.y = sun.userData.y0 ?? (sun.userData.y0 = sun.position.y); sun.position.y = sun.userData.y0 + 0.1 * wave(T, 3);
    cr.scale.setScalar(cr.userData.s * pop(T, 33.0)); cn.scale.setScalar(cn.userData.s * pop(T, 33.3)); hs.scale.setScalar(hs.userData.s * pop(T, 33.6));
  };
});

// S05 amanah
addSet(39.5, DAY("#FFE9C9", "#FFF6E6", "#9CC9A6", "#7DB58B"), (g) => {
  const me = makeChar({ shirt: "#1E7A70" }); g.add(at(me.root, ground(370, 1440), 520, CH_H));
  const mat = at(sajadah(), ground(370, 1450), 300, 1.6); g.add(mat);
  const o = at(orb(), plane(370, 790, 0), 140, 1.0); g.add(o);
  const fr = makeChar({ shirt: "#E8664A", head: "tudung", hijab: "#F2B33D" }); g.add(at(fr.root, ground(810, 1430), 470, CH_H)); fr.root.rotation.y = -0.4;
  const gf = at(gift("#F2B33D", "#E8664A"), plane(600, 1180, 0.8), 130, 1.2); g.add(gf);
  return (T) => {
    me.pose("fold", T); me.root.scale.setScalar(me.root.userData.s * pop(T, 40.2));
    mat.scale.set(mat.userData.s * eOutCubic(k(T, 46.0, 0.5)), mat.userData.s, mat.userData.s);
    o.scale.setScalar(o.userData.s * pop(T, 43.65)); o.rotation.y = T * 0.8; o.position.y = (o.userData.y0 ?? (o.userData.y0 = o.position.y)) + 0.1 * wave(T, 2);
    fr.pose("give", T, 0.7); fr.arms[1].rotation.set(0, 0, 0.14); fr.arms[0].rotation.set(-1.3, 0, 0.1);
    fr.root.scale.setScalar(fr.root.userData.s * pop(T, 47.1));
    const gk = eOutCubic(k(T, 47.4, 0.6)); gf.scale.setScalar(gf.userData.s * pop(T, 47.4)); gf.position.x = plane(450, 1180, 0.8).x + (plane(600, 1180, 0.8).x - plane(450, 1180, 0.8).x) * gk;
  };
});

// S06 firman (night)
addSet(48.5, NIGHT("#0E1F3A", "#1B3560", "#14284A", "#0F203D"), (g) => {
  const r = rng(11); const stars = [];
  for (let i = 0; i < 26; i++) { const s = at(star(), plane(40 + r() * 1000, 190 + r() * 1100, -8), 14 + r() * 22, 2.2); g.add(s); stars.push(s); }
  const mn = at(moon(), plane(930, 215, -6), 150, 2.0); mn.rotation.z = 0.5; g.add(mn);
  const ln = at(lantern(), plane(150, 460, -1), 230, 1.6); g.add(ln);
  const rh = at(rehal(), ground(540, 1470), 330, 1.9); g.add(rh);
  return (T) => {
    stars.forEach((s, i) => s.scale.setScalar(s.userData.s * (0.75 + 0.25 * wave(T, 1.6 + (i % 4) * 0.3, i))));
    ln.rotation.z = 0.06 * wave(T, 3);
    rh.scale.setScalar(rh.userData.s * pop(T, 48.6, 0.7));
    mn.scale.setScalar(mn.userData.s * pop(T, 48.9, 0.7));
  };
});

// S07 maksud (warm top / storm bottom)
addSet(58.0, DAY("#FFE9C9", "#FFF6E6", "#FFF6E6", "#FFF6E6", { noGround: true }), (g) => {
  const dark = new THREE.Mesh(new THREE.PlaneGeometry(40, 30), new THREE.MeshBasicMaterial({ color: "#2C2238", fog: false }));
  const pTop = plane(540, 800, -5); dark.position.set(0, pTop.y - 15, -5); g.add(dark);
  const gs = [[290, "#E8664A", "#F2B33D", 60.75], [540, "#1E7A70", "#F2B33D", 60.45], [790, "#F2B33D", "#E8664A", 61.0]].map(([x, c, rb, t0]) => { const o = at(gift(c, rb), plane(x, 720, 0), x === 540 ? 180 : 150, 1.2); g.add(o); return [o, t0]; });
  const st = at(stormCloud(), plane(540, 1200, 0), 330, 2.6); g.add(st);
  return (T) => {
    dark.scale.y = eInOut(k(T, 61.4, 0.5)); dark.position.y = pTop.y - 15 * dark.scale.y;
    gs.forEach(([o, t0], i) => { o.scale.setScalar(o.userData.s * pop(T, t0)); o.rotation.y = 0.3 * wave(T, 3, i); });
    st.scale.setScalar(st.userData.s * eOutCubic(k(T, 63.0, 0.7)));
    const f = T > 65.2 && T < 65.6 && Math.floor((T - 65.2) / 0.06) % 2 === 0; st.userData.bolt.visible = f || T > 65.6;
    st.userData.rain.forEach((d, i) => (d.position.y = -1.0 - ((T * 2.2 + i * 0.37) % 1.4)));
  };
});

// S08 umat
addSet(66.85, DAY("#CFE7F2", "#EEF7FB", "#BFE0C8", "#A6D2B3"), (g) => {
  const gl = at(globeObj(), plane(540, 990, 0), 470, 3.2); g.add(gl);
  const figs = [[-300, 230, "#E8664A", "kopiah"], [-170, 330, "#F2B33D", "tudung"], [0, 360, "#1E7A70", "kopiah"], [170, 330, "#6FA77F", "tudung"], [300, 230, "#D94A3D", "hair"]].map(([dx, dy, c, h], i) => {
    const ch = makeChar({ shirt: c, head: h, hijab: "#13534F" }); g.add(at(ch.root, plane(540 + dx, 1000 + dy, 1.8), 190, CH_H)); return ch; });
  const c1 = at(cloud(), plane(160, 720, -6), 220, 2.4), c2 = at(cloud(), plane(920, 640, -8), 200, 2.4); g.add(c1); g.add(c2);
  return (T) => {
    gl.scale.setScalar(gl.userData.s * pop(T, 67.6, 0.7)); gl.rotation.y = T * 0.35;
    figs.forEach((ch, i) => { ch.pose(i === 2 ? "wave" : "stand", T, i); ch.root.scale.setScalar(ch.root.userData.s * pop(T, 71.3 + i * 0.12, 0.4)); });
    c1.position.x = plane(160, 720, -6).x + (T - 66.85) * 0.15; c2.position.x = plane(920, 640, -8).x - (T - 66.85) * 0.12;
  };
});

// S09 syukur saja
addSet(74.0, DAY("#1E6B64", "#2C8378", "#1E7A70", "#155E58"), (g) => {
  const ry = rays(30); ry.position.copy(plane(540, 1060, -10)); g.add(ry);
  const me = makeChar({ shirt: "#E8664A" }); g.add(at(me.root, ground(540, 1480), 620, CH_H));
  const gl = glow(7, 0.5); gl.position.copy(plane(540, 1150, -1)); g.add(gl);
  return (T) => { ry.rotation.z = -T * 0.06; me.pose("doa", T); me.root.scale.setScalar(me.root.userData.s * pop(T, 74.2, 0.6)); me.hd.rotation.x = -0.12; };
});

// S10 tambah
addSet(80.0, DAY("#FFDDB8", "#FFF0DF", "#F2C9A0", "#E9A979"), (g) => {
  const base = ground(330, 1430);
  const g1 = at(gift("#E8664A", "#F2B33D"), base, 300, 1.2), g2 = gift("#1E7A70", "#F2B33D"), g3 = gift("#F2B33D", "#E8664A");
  g.add(g1); g.add(g2); g.add(g3);
  const s1 = g1.userData.s; g2.scale.setScalar(s1 * 0.78); g3.scale.setScalar(s1 * 0.6);
  const p1 = at(textSprite("+1", "#1E7A70"), plane(600, 1010, 1), 170, 1), p2 = at(textSprite("+2", "#E8664A"), plane(640, 830, 1), 210, 1);
  [p1, p2].forEach((p) => { p.userData.sx = p.scale.x; p.scale.set(p.scale.x * 2, p.scale.x, 1); g.add(p); });
  const pk = group(mesh(SPH(0.9, 32), M("#6FA77F", { roughness: 0.5 }), 0, 0.75, 0, 1.2, 0.85, 1.2), mesh(new THREE.TorusGeometry(0.95, 0.08, 10, 40), M("#F2B33D"), 0, 0.75, 0).rotateX(Math.PI / 2), mesh(new THREE.TorusGeometry(0.22, 0.07, 10, 24), M("#F2B33D"), 0, 1.55, 0), blob(1.1));
  at(pk, ground(790, 1440), 220, 1.6); g.add(pk);
  const H1 = 1.12 * s1;
  return (T) => {
    const drop = (o, t0, y) => { const x = k(T, t0, 0.75); o.visible = T >= t0; o.position.set(base.x, y + (1 - eBounce(x)) * 4, base.z); };
    drop(g1, 81.4, 0); drop(g2, 82.6, H1); drop(g3, 83.45, H1 + 1.12 * s1 * 0.78);
    g2.rotation.y = 0.2; g3.rotation.y = -0.25;
    [[p1, 82.9], [p2, 84.65]].forEach(([p, t0]) => { const s = p.userData.sx * pop(T, t0, 0.45); p.scale.set(s * 2, s, 1); });
    pk.scale.setScalar(pk.userData.s * pop(T, 86.4)); pk.rotation.z = 0.12 * wave(T, 0.7) * k(T, 87.0, 0.2);
  };
});

// S11 kufur
addSet(88.05, NIGHT("#1E1526", "#33263F", "#2E2338", "#251C2F"), (g) => {
  const st = at(stormCloud(), plane(470, 930, 0), 380, 2.6); g.add(st);
  const me = makeChar({ shirt: "#AEB6BF" }); g.add(at(me.root, ground(800, 1460), 450, CH_H));
  const flash = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshBasicMaterial({ color: "#FFFFFF", transparent: true, opacity: 0, depthWrite: false, fog: false }));
  flash.position.copy(plane(540, 960, 6)); g.add(flash);
  return (T) => {
    st.scale.setScalar(st.userData.s * eOutCubic(k(T, 88.4, 0.8))); st.position.x = plane(470, 930, 0).x - (T - 88.05) * 0.05;
    const on = T > 92.45 && T < 92.9 && Math.floor((T - 92.45) / 0.05) % 2 === 0;
    st.userData.bolt.visible = on || T > 92.9;
    flash.material.opacity = on ? 0.35 : 0;
    st.userData.rain.forEach((d, i) => (d.position.y = -1.0 - ((T * 2.2 + i * 0.37) % 1.4)));
    me.pose("sad", T); me.root.scale.setScalar(me.root.userData.s * pop(T, 88.6) * (1 - 0.08 * eOutCubic(k(T, 91.7, 0.6))));
    me.hd.rotation.x = 0.25 * eOutCubic(k(T, 91.7, 0.6));
  };
});

// S12 balasan
addSet(96.4, NIGHT("#2C2238", "#3B2E4A", "#3A2C45", "#2A1F33"), (g) => {
  const h = heart("#7CC08E"); h.scale.setScalar(0.45); h.position.y = 0.25; const b = boulder(); b.scale.setScalar(0.42); b.position.y = 0.3;
  const bal = balance(h, b); const rig = group(bal.post, bal.beam); at(rig, ground(540, 1420), 600, 3.2); g.add(rig);
  const me = makeChar({ shirt: "#AEB6BF" }); g.add(at(me.root, ground(560, 1450), 470, CH_H));
  const rock = boulder(); g.add(rock);
  return (T) => {
    const out = 1 - k(T, 99.15, 0.25);
    rig.scale.setScalar(rig.userData.s * pop(T, 96.9, 0.6) * out); rig.visible = out > 0;
    const a = -0.3 * eBounce(k(T, 97.6, 1.2)); bal.beam.rotation.z = a; bal.pans.forEach((p) => (p.rotation.z = -a));
    me.root.visible = T >= 99.6; me.pose("carry", T); me.root.scale.setScalar(me.root.userData.s * pop(T, 99.6));
    const sq = T > 102.25 ? 1 - 0.1 * Math.sin(Math.PI * k(T, 102.25, 0.8)) : 1; me.body.scale.set(1, sq, 1);
    const top = me.root.position.clone(); top.y += 3.3 * me.root.userData.s * sq;
    const x = k(T, 101.75, 0.75); rock.visible = T >= 101.75; rock.scale.setScalar(me.root.userData.s * 1.0);
    rock.position.set(top.x, top.y + (1 - eBounce(x)) * 5, top.z);
    me.mouth.rotation.z = 0; me.mouth.position.y = -0.24;
  };
});

// S13 syukurlah
addSet(104.55, DAY("#FFE9C9", "#FFF6E6", "#9CC9A6", "#7DB58B"), (g) => {
  const me = makeChar({ shirt: "#1E7A70" }); const hr = heart(); hr.scale.setScalar(0.32); hr.position.set(0, 1.25, 0.55); me.body.add(hr);
  g.add(at(me.root, ground(540, 1450), 540, CH_H));
  const orbit = [[at(house({ roof: "#E8664A" }), plane(250, 960, 1), 190, 2.4)], [at(family(), plane(830, 990, 1), 200, 2.85)], [at(heart(), plane(270, 1240, 1), 140, 1.3)], [at(bowl(), plane(810, 1260, 1), 140, 1.6)]];
  orbit.forEach(([o]) => g.add(o));
  const gf = at(gift("#E8664A", "#F2B33D"), ground(280, 1440), 230, 1.2); g.add(gf);
  const hg = at(hourglass(), ground(820, 1440), 260, 2.0); g.add(hg);
  return (T) => {
    const gone = 1 - k(T, 107.75, 0.25);
    me.pose("hug", T); me.root.scale.setScalar(me.root.userData.s * pop(T, 105.0) * gone); me.root.visible = gone > 0;
    orbit.forEach(([o], i) => { o.scale.setScalar(o.userData.s * pop(T, 106.1 + i * 0.2) * gone); o.rotation.y = 0.4 * wave(T, 4, i); });
    gf.scale.setScalar(gf.userData.s * pop(T, 108.5)); gf.rotation.y = 0.3 * wave(T, 3);
    hg.scale.setScalar(hg.userData.s * pop(T, 110.9));
    const f = eInOut(k(T, 111.5, 0.6)); hg.rotation.z = Math.PI * f; hg.position.y = Math.sin(Math.PI * f) * 1.2 * hg.userData.s + (f >= 1 ? 2.0 * hg.userData.s : 2.0 * hg.userData.s * f);
  };
});

// S14 masa
addSet(112.45, DAY("#FFD9A8", "#FFF0DC", "#F2C9A0", "#E9A979"), (g) => {
  const nodes = [[at(hourglass(), ground(240, 1330), 200, 2.0), 114.4], [at(calendar(), ground(560, 1200), 180, 1.6), 115.6], [at(gate(), ground(810, 1085), 340, 3.0), 116.75]];
  nodes.forEach(([o]) => g.add(o));
  const path = [[120, 1500], [200, 1430], [330, 1380], [420, 1320], [480, 1260], [640, 1230], [700, 1180], [740, 1135], [790, 1105]];
  const stones = path.map(([x, y], i) => { const s = at(stone(), ground(x, y), 90 - i * 4, 0.95); g.add(s); return s; });
  return (T) => {
    stones.forEach((s, i) => s.scale.setScalar(s.userData.s * pop(T, 113.8 + i * 0.3, 0.4)));
    nodes.forEach(([o, t0]) => o.scale.setScalar(o.userData.s * pop(T, t0)));
  };
});

// S15 tahu (night)
addSet(118.05, NIGHT("#0E1F3A", "#1B3560", "#14284A", "#0F203D"), (g) => {
  const r = rng(23); const stars = [];
  for (let i = 0; i < 28; i++) { const s = at(star(), plane(40 + r() * 1000, 180 + r() * 900, -8), 12 + r() * 22, 2.2); g.add(s); stars.push(s); }
  const mn = at(moon(), plane(790, 860, -4), 300, 2.0); mn.rotation.z = 0.4; g.add(mn);
  const me = makeChar({ shirt: "#1E7A70" }); g.add(at(me.root, ground(320, 1460), 500, CH_H)); me.root.rotation.y = 0.45;
  return (T) => {
    stars.forEach((s, i) => s.scale.setScalar(s.userData.s * (0.7 + 0.3 * wave(T, 1.5 + (i % 5) * 0.3, i))));
    mn.scale.setScalar(mn.userData.s * pop(T, 118.6, 0.8));
    me.pose("doa", T); me.hd.rotation.x = -0.3; me.root.scale.setScalar(me.root.userData.s * pop(T, 118.9));
  };
});

// S16 penutup
addSet(122.85, DAY("#1E6B64", "#2C8378", "#1E7A70", "#155E58"), (g) => {
  const ry = rays(32, 0.55); ry.position.copy(plane(540, 820, -10)); g.add(ry);
  const l1 = at(lantern(), plane(150, 380, -1), 230, 1.6), l2 = at(lantern(), plane(930, 400, -1), 200, 1.6); g.add(l1); g.add(l2);
  const me = makeChar({ shirt: "#E8664A" }); g.add(at(me.root, ground(540, 1480), 560, CH_H));
  const sp = [[250, 870], [830, 900], [170, 690], [910, 680]].map(([x, y]) => { const s = at(sparkle(), plane(x, y, 1), 60, 2.2); g.add(s); return s; });
  return (T) => {
    ry.rotation.z = -T * 0.05; l1.rotation.z = 0.06 * wave(T, 3); l2.rotation.z = 0.06 * wave(T, 3.4, 1);
    me.pose("doa", T); me.hd.rotation.x = -0.15; me.root.scale.setScalar(me.root.userData.s * pop(T, 123.3, 0.6));
    sp.forEach((s, i) => { s.scale.setScalar(s.userData.s * pop(T, 131.2 + i * 0.08, 0.5)); s.rotation.z = T * 0.6 + i; });
  };
});

// ---------------------------------------------------------------- render
const LOOKS = SETS.map((s) => ({ sky: gradTex(s.look.sky[0], s.look.sky[1]) }));
const WHIP = 2.6;
function render(T) {
  let i = 0;
  for (let j = 0; j < SETS.length; j++) if (T >= SETS[j].start) i = j;
  SETS.forEach((s, j) => (s.g.visible = j === i));
  const s = SETS[i], L = s.look;
  sky.material.map = LOOKS[i].sky; sky.material.needsUpdate = true;
  groundMesh.material.color.set(L.ground); hills.children.forEach((h) => h.material.color.set(L.hills));
  scene.fog.color.set(L.fog);
  hemi.intensity = L.hemi; key.intensity = L.key; rim.intensity = L.night ? 0.7 : 0.5;
  groundMesh.visible = hills.visible = !L.noGround;
  s.update(T);
  // whip-pan camera across each cut
  let off = 0;
  if (i > 0) off += WHIP * (1 - eOutCubic(k(T, s.start, 0.45)));
  const nx = SETS[i + 1];
  if (nx) off -= WHIP * Math.pow(k(T, nx.start - 0.2, 0.2), 2);
  camera.position.set(CAM.x + off, CAM.y, CAM.z);
  camera.lookAt(LOOK.x + off, LOOK.y, LOOK.z);
  renderer.render(scene, camera);
}
// one shared material per hill/ground colour change: give hills their own material
hills.children.forEach((h) => (h.material = h.material.clone()));
groundMesh.material = groundMesh.material.clone();

window.__stageRender = render;
window.__stageCuts = SETS.slice(1).map((s) => s.start);
render(0);
