// 핀데이터 그룹 지하 데이터센터 — 3D 첫 화면 (three.js).
// 목차: 지상 1층 데이터 센터 + 땅속 단면(지하 1~15층), 회차: 그 층을 땅속에서 꺼내 평면으로 안내
const TW = document.getElementById('tower');
const TD = JSON.parse(document.getElementById('towerData').textContent);
const $t = s => TW.querySelector(s);
const stage = $t('.tw-stage'), cvBox = $t('.tw-cv'), lbBox = $t('.tw-labels'), card = $t('.tw-card');
const REDUCED = matchMedia('(prefers-reduced-motion: reduce)').matches;
const IDX = TD.cur === '00';

// ── 1층 창구 탭(데이터 내역서 · Colab으로 받기 · 아래층 안내) ──────────
const tabs = [...TW.querySelectorAll('.tw-tabs [role=tab]')];
function selTab(b, focus) {
  tabs.forEach(x => {
    const on = x === b;
    x.setAttribute('aria-selected', on ? 'true' : 'false'); x.tabIndex = on ? 0 : -1;
    const p = document.getElementById(x.getAttribute('aria-controls')); if (p) p.hidden = !on;
  });
  if (focus) b.focus();
}
tabs.forEach((b, i) => {
  b.addEventListener('click', () => selTab(b));
  b.addEventListener('keydown', ev => {
    const d = ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowLeft' ? -1 : 0;
    if (d) { ev.preventDefault(); selTab(tabs[(i + d + tabs.length) % tabs.length], true); }
  });
});
const dirTab = document.getElementById('twt-dir');

// ── 코드 복사(Colab 셀에 붙여 넣기용) ───────────────────────────
function copyText(t) {
  if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(t);
  return new Promise((ok, no) => {
    const a = document.createElement('textarea'); a.value = t; a.setAttribute('readonly', ''); a.style.position = 'fixed'; a.style.opacity = '0';
    document.body.appendChild(a); a.select();
    try { document.execCommand('copy') ? ok() : no(); } catch (e) { no(e); } finally { a.remove(); }
  });
}
TW.addEventListener('click', ev => {
  const b = ev.target.closest('button[data-copy]'); if (!b) return;
  const t0 = b.dataset.t0 || (b.dataset.t0 = b.textContent);
  copyText(b.dataset.copy).then(() => { b.textContent = '복사됨 ✓'; b.classList.add('ok'); })
    .catch(() => { b.textContent = '복사 실패 — 직접 선택'; })
    .finally(() => setTimeout(() => { b.textContent = t0; b.classList.remove('ok'); }, 1800));
});

const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const goSec = id => { const el = document.getElementById(id); if (el) { el.scrollIntoView({ behavior: REDUCED ? 'auto' : 'smooth', block: 'start' }); history.replaceState(null, '', '#' + id); } };

let api = null;
// 휴대폰·데이터 절약 모드에서는 3D를 바로 불러오지 않고 버튼을 눌렀을 때만 불러온다 (첫 화면을 가볍게)
const LIGHT = matchMedia('(max-width: 700px)').matches || !!(navigator.connection && navigator.connection.saveData);
async function start() {
  try { api = await build(); } catch (err) { console.error(err); $t('.tw-err').hidden = false; }
  $t('.tw-load').hidden = true;
}
if (LIGHT) {
  $t('.tw-load').hidden = true;
  const bt = document.createElement('button');
  bt.type = 'button'; bt.className = 'tw-go3d';
  bt.textContent = '3D 데이터센터 보기';
  TW.classList.add('tw-light');
  bt.addEventListener('click', () => { bt.remove(); TW.classList.remove('tw-light'); $t('.tw-load').hidden = false; start(); });
  cvBox.appendChild(bt);
} else {
  await start();
}

async function build() {
  const THREE = await import('three');
  const { OrbitControls } = await import('three/addons/controls/OrbitControls.js');
  const W = 7, DP = 5, PULL = DP + 2.6;
  const FL = TD.floors;
  const KEYS = FL.map(f => f.key);
  const FH = k => k === '00' ? 1.8 : k === '08' ? 0.95 : k === '15' ? 1.35 : 1.0;
  // 지상 1층(데이터 센터) 아래로 지하 1층 → 지하 15층
  let yy = 0;
  FL.forEach(f => {
    f.tx = 0; f.w = W; f.h = FH(f.key);
    if (f.key === '00') f.y = 0;
    else { yy -= f.h; f.y = yy; }
  });
  const BOT = yy, ROOF = FH('00') + 0.7, SPAN = W;
  const cur = FL.find(f => f.key === TD.cur);

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  cvBox.appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  scene.fog = new THREE.Fog(0xf4f1ec, 70, 150);
  const camera = new THREE.PerspectiveCamera(32, 1, 0.1, 400);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true; controls.dampingFactor = 0.08; controls.enablePan = false;
  controls.minPolarAngle = 0.15; controls.maxPolarAngle = Math.PI / 2 + 0.05;
  controls.minDistance = 6; controls.maxDistance = 120;
  controls.autoRotateSpeed = 0.55;

  scene.add(new THREE.HemisphereLight(0xffffff, 0xcfc4b6, 1.5));
  const sun = new THREE.DirectionalLight(0xffffff, 1.6); sun.position.set(16, 30, 26); scene.add(sun);
  const fill = new THREE.DirectionalLight(0xdfe8ff, 0.7); fill.position.set(-14, -6, 20); scene.add(fill);

  const M = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: 0.75, metalness: 0.05 }, o));
  const box = (w, h, d, mat) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);

  // 글자 판(캔버스)
  function signTex(lines, w = 1024, h = 256, bg = '#1d2a44', fg = '#ffffff') {
    const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d');
    x.fillStyle = bg; x.fillRect(0, 0, w, h); x.fillStyle = fg; x.textAlign = 'center'; x.textBaseline = 'middle';
    const n = lines.length;
    lines.forEach((t, i) => { x.font = `${i === 0 ? 700 : 500} ${i === 0 ? h * 0.42 / n * 1.25 : h * 0.22}px "IBM Plex Sans KR", system-ui, sans-serif`; x.fillText(t, w / 2, h * (i + 0.5) / n + (n > 1 ? (i === 0 ? h * 0.06 : -h * 0.04) : 0)); });
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
  }

  // ── 땅 단면: 건물 둘레의 흙(뒤·왼쪽·오른쪽), 앞면은 잘라서 지하 층이 보이게 ──
  const EV_X = -W / 2 - 0.75;                 // 왼쪽 앞 유리 엘리베이터 샤프트
  const DEEP = BOT - 1.2, FZ = DP / 2 + 0.3;   // 흙 바닥 · 잘린 앞면
  const strata = [[0, -0.5, 0x6f8f5a], [-0.5, -4.2, 0xb08b62], [-4.2, -10, 0x9c7a58], [-10, DEEP, 0x8a8a8f]];
  const soilParts = [   // [x0, x1, z0, z1]
    [-14, 14, -13, -DP / 2 - 0.3],
    [-14, EV_X - 0.55, -DP / 2 - 0.3, FZ],
    [W / 2 + 0.3, 14, -DP / 2 - 0.3, FZ],
  ];
  soilParts.forEach(([x0, x1, z0, z1]) => strata.forEach(([y0, y1, c]) => {
    const h = y0 - y1; if (h <= 0) return;
    const b = box(x1 - x0, h, z1 - z0, M(c, { roughness: 1 })); b.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); scene.add(b);
  }));
  const grass = M(0xd8e3cc, { roughness: 1 });
  soilParts.forEach(([x0, x1, z0, z1]) => { const g = box(x1 - x0, 0.04, z1 - z0, grass); g.position.set((x0 + x1) / 2, 0.02, (z0 + z1) / 2); scene.add(g); });
  // 앞면 단면 위 가는 테두리(지표선)
  { const lg = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(-14, 0.04, FZ + 0.01), new THREE.Vector3(14, 0.04, FZ + 0.01)]);
    scene.add(new THREE.Line(lg, new THREE.LineBasicMaterial({ color: 0x5b6b4b }))); }
  // 바닥 암반 아래 판
  { const bed = box(28, 0.3, 13 + FZ, M(0x7d7d84, { roughness: 1 })); bed.position.set(0, DEEP - 0.15, (FZ - 13) / 2); scene.add(bed); }
  // 지상: 나무 · 냉각탑 · 뒤편 낮은 건물
  const treeG = new THREE.ConeGeometry(0.55, 1.6, 10), trunkG = new THREE.CylinderGeometry(0.08, 0.08, 0.5, 6);
  const treeM = M(0x6fae84), trunkM = M(0x9b7b5c);
  [[-11, -2], [-11, 1.5], [-8.5, -7], [10.5, -1], [10.5, 1.8], [8, -8], [-3, -9], [3, -9.5]].forEach(([x, z]) => {
    const t = new THREE.Mesh(treeG, treeM); t.position.set(x, 1.05, z); scene.add(t);
    const k = new THREE.Mesh(trunkG, trunkM); k.position.set(x, 0.25, z); scene.add(k);
  });
  [[-9, -10, 4, 2.6, 3], [9.5, -10.5, 3.5, 2, 3.5]].forEach(([x, z, w, h, d]) => {
    const a = box(w, h, d, M(0xdfe5ef)); a.position.set(x, h / 2, z); scene.add(a);
    const g = box(w + 0.02, h * 0.55, d + 0.02, M(0xa9bfdc, { transparent: true, opacity: 0.55, roughness: 0.2 })); g.position.set(x, h * 0.55, z); scene.add(g);
  });

  // 유리 엘리베이터 샤프트(지붕 ~ 최하층)와 엘리베이터 카
  const shaftH = ROOF - BOT;
  const shaft = box(0.9, shaftH, 0.9, M(0xbfd6e6, { transparent: true, opacity: 0.28, roughness: 0.1, depthWrite: false }));
  shaft.position.set(EV_X, BOT + shaftH / 2, DP / 2 - 0.55); scene.add(shaft);
  { const se = new THREE.LineSegments(new THREE.EdgesGeometry(shaft.geometry), new THREE.LineBasicMaterial({ color: 0x6d7f99 })); se.position.copy(shaft.position); scene.add(se); }
  const carM = M(0xf2a516, { emissive: new THREE.Color(0xf2a516), emissiveIntensity: 0.35 });
  const evCar = box(0.7, 0.62, 0.7, carM); evCar.position.set(EV_X, FH('00') * 0.2, DP / 2 - 0.55); scene.add(evCar);
  const carStop = f => f.y + 0.12;

  const tower = new THREE.Group(); scene.add(tower);
  const hits = [], floorObj = {};
  const glassUp = M(0x8cc3c4, { transparent: true, opacity: 0.4, roughness: 0.15, metalness: 0.2, depthWrite: false });
  const glassDn = M(0x9fb0c8, { transparent: true, opacity: 0.34, roughness: 0.2, metalness: 0.15, depthWrite: false });
  const glassG = M(0xa7d4bb, { transparent: true, opacity: 0.42, roughness: 0.2, depthWrite: false });
  const slabM = M(0xd9dde6), mullM = new THREE.LineBasicMaterial({ color: 0x7d8aa3, transparent: true, opacity: 0.6 });
  const rackM = M(0x2b3446, { roughness: 0.5, metalness: 0.3 });

  FL.forEach(f => {
    const g = new THREE.Group(); g.position.set(f.tx, f.y, 0); tower.add(g);
    const col = new THREE.Color(f.color);
    const bandM = M(col, { emissive: col.clone(), emissiveIntensity: 0.0 });
    const band = box(W + 0.3, 0.1, DP + 0.3, bandM); band.position.y = 0.06; g.add(band);
    const slab = box(W + 0.2, 0.04, DP + 0.2, slabM); slab.position.y = 0.12; g.add(slab);
    const o = { f, g, bandM, glass: null, deco: [] };
    const gh = f.h - 0.12;
    const gm = f.key === '00' ? glassUp.clone() : f.key === '08' ? glassG.clone() : glassDn.clone();
    const glass = box(W, gh, DP, gm); glass.position.y = 0.12 + gh / 2; g.add(glass); o.glass = glass;
    const edges = new THREE.LineSegments(new THREE.EdgesGeometry(glass.geometry), mullM); edges.position.copy(glass.position); g.add(edges);
    const pts = []; const hw = W / 2, hd = DP / 2;
    for (let x = -hw + 1; x < hw - 0.01; x += 1) pts.push(x, 0.12, hd + 0.001, x, 0.12 + gh, hd + 0.001);
    const mg = new THREE.BufferGeometry(); mg.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3));
    g.add(new THREE.LineSegments(mg, mullM));

    if (f.key === '00') {
      // 지상 1층 데이터 센터: 앞 차양 · 간판 · 지붕 냉각기 · 데이터 창구 책상
      const can = box(3.6, 0.1, 1.0, M(0xdfe5ee)); can.position.set(0.6, 1.3, DP / 2 + 0.5); g.add(can);
      const sign = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 0.42), new THREE.MeshBasicMaterial({ map: signTex(['FINDATA DATA CENTER  ·  1F'], 1024, 128) }));
      sign.position.set(0.6, 1.5, DP / 2 + 1.01); g.add(sign);
      const roof = box(W + 0.2, 0.1, DP + 0.2, M(0xc9d0dc)); roof.position.y = FH('00') + 0.05; g.add(roof);
      const fanM = M(0x9aa6b8), bladeM = new THREE.MeshBasicMaterial({ color: 0x3f4a5e });
      o.fans = [];
      [-2, 0, 2].forEach(x => {
        const u = box(1.4, 0.45, 1.4, fanM); u.position.set(x, FH('00') + 0.33, -0.9); g.add(u);
        const fan = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.04, 3), bladeM); fan.position.set(x, FH('00') + 0.57, -0.9); g.add(fan); o.fans.push(fan);
      });
      const desk = box(2.2, 0.45, 0.5, M(0xf2a516)); desk.position.set(0.8, 0.35, 0.6); g.add(desk); o.deco.push(desk);
      [-1.4, 3.0].forEach(x => { const s = box(0.5, 1.2, 0.8, rackM); s.position.set(x, 0.72, -1.2); g.add(s); o.deco.push(s); });
    } else {
      // 지하 층: 서버 랙 두 줄 + 층 색 표시등
      const n = 6, rh = Math.min(0.7, gh * 0.72);
      const rG = new THREE.BoxGeometry(0.62, rh, 0.6), lG = new THREE.BoxGeometry(0.5, 0.05, 0.02);
      const racks = new THREE.InstancedMesh(rG, rackM, n * 2);
      const leds = new THREE.InstancedMesh(lG, new THREE.MeshBasicMaterial({ color: col }), n * 2);
      const m4 = new THREE.Matrix4(); let k = 0;
      [-1.35, 0.15].forEach(z => { for (let i = 0; i < n; i++) {
        const x = -W / 2 + 0.95 + i * ((W - 1.6) / (n - 1)) * 0.86 + 0.3;
        m4.makeTranslation(x, 0.14 + rh / 2, z); racks.setMatrixAt(k, m4);
        m4.makeTranslation(x, 0.14 + rh * 0.75, z + 0.31); leds.setMatrixAt(k, m4); k++;
      } });
      g.add(racks, leds); o.deco.push(racks, leds); o.leds = leds;
      if (f.key === '08') { [[-2.6, 1.6], [2.6, 1.6]].forEach(([x, z]) => { const t = new THREE.Mesh(new THREE.SphereGeometry(0.28, 10, 8), treeM); t.position.set(x, 0.42, z); g.add(t); o.deco.push(t); }); }
      if (f.key === '15') {
        // 코어 볼트: 빛나는 데이터 코어
        const core = new THREE.Mesh(new THREE.IcosahedronGeometry(0.5, 1), new THREE.MeshBasicMaterial({ color: 0x3f5fa8, wireframe: true, transparent: true, opacity: 0.85 }));
        core.position.set(2.3, 0.75, 1.3); g.add(core); o.globe = core; o.deco.push(core);
        const ped = box(0.7, 0.2, 0.7, M(0x5d6278)); ped.position.set(2.3, 0.22, 1.3); g.add(ped); o.deco.push(ped);
        const vs = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 0.36), new THREE.MeshBasicMaterial({ map: signTex(['CORE VAULT  ·  B15'], 1024, 150, '#138a52') }));
        vs.position.set(-1.2, gh - 0.1, -DP / 2 + 0.05); g.add(vs); o.deco.push(vs);
      }
    }
    const hit = new THREE.Mesh(new THREE.BoxGeometry(W + 0.4, Math.max(f.h, 0.6), DP + 0.4), new THREE.MeshBasicMaterial({ visible: false }));
    hit.position.y = Math.max(f.h, 0.6) / 2; hit.userData.key = f.key; g.add(hit); hits.push(hit);
    floorObj[f.key] = o;
  });

  // ── 층 평면(회차 쪽) ──────────────────────────────────
  let plan = null, rooms = [], route = null, walker = null, routeLen = 0, desk = null;
  const PW = Math.max(cur.w, 7);
  if (!IDX) {
    plan = new THREE.Group(); plan.visible = false; floorObj[cur.key].g.add(plan);
    const W = PW;
    const PY = 0.16;
    const floorM = M(0xf7f8fb, { roughness: 1 });
    const pf = box(W - 0.1, 0.02, DP - 0.1, floorM); pf.position.y = PY; plan.add(pf);
    const corr = box(W - 1.6, 0.012, 0.9, M(0xe7ebf3, { roughness: 1 })); corr.position.set(0.7, PY + 0.016, 0); plan.add(corr);
    const hall0 = -W / 2, hall1 = -W / 2 + 1.5;
    const ev = box(1.0, 0.9, 1.3, M(0x5d6a85)); ev.position.set(hall0 + 0.65, PY + 0.45, -1.55); plan.add(ev);
    const evs = new THREE.Mesh(new THREE.PlaneGeometry(0.8, 0.3), new THREE.MeshBasicMaterial({ map: signTex(['EV  ▲▼'], 512, 192, '#5d6a85') }));
    evs.position.set(hall0 + 0.65, PY + 0.7, -0.89); plan.add(evs);
    const rs = cur.rooms;
    desk = { r: rs[0], i: 0, x: hall0 + 0.75, z: 1.0 };
    const dm = M(cur.color, { transparent: true, opacity: 0.85 });
    const dk = box(1.0, 0.4, 0.5, dm); dk.position.set(desk.x, PY + 0.2, desk.z); dk.userData.room = 0; plan.add(dk);
    desk.mesh = dk; desk.mat = dm; desk.pos = new THREE.Vector3(desk.x, PY + 0.55, desk.z);
    rooms.push(desk);
    const rest = rs.slice(1), n1 = Math.ceil(rest.length / 2), n2 = rest.length - n1;
    const x0 = hall1, x1 = W / 2, cw = 0.45;
    const roomCol = r => ({ dash: '#2563c9', duel: '#d23f2c', sum: '#138a52', kg: '#5d6278', cast: '#a8329f', summary: '#3f5fa8', orig: '#b77800', calc: '#14899a', score: '#d23f2c', export: '#5d6278' }[r.id] || cur.color);
    rest.forEach((r, j) => {
      const top = j < n1, k = top ? j : j - n1, n = top ? n1 : n2;
      const w = (x1 - x0) / n;
      const xi = top ? k : (n - 1 - k);
      const cx = x0 + w * (xi + 0.5), d = DP / 2 - cw, cz = top ? -(cw + d / 2) : (cw + d / 2);
      const c = new THREE.Color(roomCol(r));
      const fm = M(c, { transparent: true, opacity: 0.28, emissive: c.clone(), emissiveIntensity: 0, depthWrite: false });
      const tile = box(w - 0.14, 0.03, d - 0.12, fm); tile.position.set(cx, PY + 0.03, cz); tile.userData.room = rooms.length; plan.add(tile);
      const wallG = new THREE.BoxGeometry(w - 0.14, 0.55, d - 0.12);
      const wm = M(c, { transparent: true, opacity: 0.1, depthWrite: false });
      const wall = new THREE.Mesh(wallG, wm); wall.position.set(cx, PY + 0.3, cz); wall.userData.room = rooms.length; plan.add(wall);
      const le = new THREE.LineSegments(new THREE.EdgesGeometry(wallG), new THREE.LineBasicMaterial({ color: c, transparent: true, opacity: 0.85 }));
      le.position.copy(wall.position); plan.add(le);
      const tb = box(Math.min(0.9, w * 0.45), 0.22, 0.5, M(0xffffff)); tb.position.set(cx, PY + 0.14, cz); plan.add(tb);
      rooms.push({ r, i: rooms.length, x: cx, z: cz, w, top, fm, wm, pos: new THREE.Vector3(cx, PY + 0.75, cz), meshes: [tile, wall] });
    });
    const P = [[hall0 + 0.65, -0.6], [hall0 + 0.75, 0.45], [x0, -0.18], [x1 - 0.3, -0.18], [x1 - 0.3, 0.18], [x0, 0.18], [hall0 + 0.9, 0.18], [hall0 + 0.65, -0.6]]
      .map(([x, z]) => new THREE.Vector3(x, PY + 0.05, z));
    route = new THREE.CurvePath(); for (let i = 0; i < P.length - 1; i++) route.add(new THREE.LineCurve3(P[i], P[i + 1]));
    routeLen = route.getLength();
    const rg = new THREE.BufferGeometry().setFromPoints(route.getSpacedPoints(160));
    const rl = new THREE.Line(rg, new THREE.LineDashedMaterial({ color: new THREE.Color(cur.color), dashSize: 0.18, gapSize: 0.12 })); rl.computeLineDistances(); plan.add(rl);
    const arG = new THREE.ConeGeometry(0.09, 0.22, 8), arM = new THREE.MeshBasicMaterial({ color: new THREE.Color(cur.color) });
    for (let t = 0.04; t < 1; t += 0.06) {
      const p = route.getPointAt(t), q = route.getTangentAt(t);
      const a = new THREE.Mesh(arG, arM); a.position.copy(p); a.position.y += 0.02;
      a.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), q); plan.add(a);
    }
    walker = new THREE.Group();
    const body = new THREE.Mesh(new THREE.CapsuleGeometry(0.13, 0.28, 4, 10), M(new THREE.Color(cur.color), { emissive: new THREE.Color(cur.color), emissiveIntensity: 0.25 }));
    body.position.y = 0.27; walker.add(body);
    const head = new THREE.Mesh(new THREE.SphereGeometry(0.11, 12, 10), M(0xf2d2b6)); head.position.y = 0.6; walker.add(head);
    plan.add(walker);
  }

  // ── 라벨 ─────────────────────────────────────────────
  const labels = [];
  function mkLabel(cls, html, color, onClick) {
    const el = document.createElement('div'); el.className = 'tw-lb ' + cls; el.innerHTML = html; el.style.setProperty('--c', color);
    if (onClick) el.addEventListener('click', onClick);
    lbBox.appendChild(el); return el;
  }
  FL.forEach(f => {
    const short = f.key === '00' ? '데이터 센터' : f.dept;
    const el = mkLabel('fl' + (f.key === TD.cur ? ' cur' : ''), `<b>${esc(f.label)}</b><span>${esc(short)}</span><small>${esc(f.ep)}</small>`, f.color, () => openCard(f.key));
    labels.push({ el, kind: 'fl', key: f.key, f });
  });
  rooms.forEach((rm, i) => {
    const el = mkLabel('rm', `<b>${i === 0 ? 'EV' : i}</b><span>${esc(rm.r.name)}</span><small>${esc(rm.r.sec)}</small>`, rm.i === 0 ? cur.color : (rm.fm ? '#' + rm.fm.color.getHexString() : cur.color), () => goSec(rm.r.id));
    labels.push({ el, kind: 'rm', rm, i });
  });
  const lbGround = mkLabel('fl gl', '<b>▼</b><span>지표면 · 여기부터 지하</span>', '#5b6b4b');

  // ── 카메라 시점 ───────────────────────────────────────
  const tmp = new THREE.Vector3();
  function viewBuilding() {
    const a = Math.max(camera.aspect, 0.45), t = Math.tan(THREE.MathUtils.degToRad(camera.fov / 2));
    const narrow = camera.aspect < 0.9;
    const H = ROOF - BOT;
    const d = Math.max((H + 3) / 2 / t, (SPAN * 2.6) / 2 / (t * a)) * (narrow ? 1.1 : 1.02);
    const dir = new THREE.Vector3(0.62, 0.3, 1).normalize();
    const tg = new THREE.Vector3(narrow ? 0 : 1.2, (ROOF + BOT) / 2, 1.0);
    return { pos: tg.clone().addScaledVector(dir, d), tg };
  }
  function viewPlan() {
    const a = Math.max(camera.aspect, 0.45), t = Math.tan(THREE.MathUtils.degToRad(camera.fov / 2));
    const narrow = camera.aspect < 0.9;
    const d = Math.max(4.2 / t, (PW + 1.0) / 2 / (t * a)) * (narrow ? 1.0 : 1.12);
    const dir = (narrow ? new THREE.Vector3(0.05, 1.5, 0.75) : new THREE.Vector3(0.18, 0.95, 0.85)).normalize();
    const tg = new THREE.Vector3(cur.tx + 0.2, cur.y + 0.2, PULL + (narrow ? 0.3 : 0.55));
    return { pos: tg.clone().addScaledVector(dir, d), tg };
  }
  let tween = null;
  function flyTo(v, ms = 1400) {
    if (REDUCED) { camera.position.copy(v.pos); controls.target.copy(v.tg); controls.update(); return; }
    tween = { p0: camera.position.clone(), t0: controls.target.clone(), p1: v.pos, t1: v.tg, s: performance.now(), ms };
  }
  const ease = x => x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;

  let mode = 'b', pull = 0, pullTo = 0;
  function setMode(m, fly = true) {
    mode = m;
    TW.querySelectorAll('.tw-tools button[data-v=b],.tw-tools button[data-v=p]').forEach(b => b.classList.toggle('on', b.dataset.v === m));
    if (!IDX) pullTo = m === 'p' ? 1 : 0;
    if (m === 'p') { controls.autoRotate = false; closeCard(); }
    $t('.tw-hint').textContent = m === 'p' ? '방을 누르면 그 자리로 내려갑니다 · 드래그로 돌려 보기' : (IDX ? '드래그로 돌려 보고 지하 층을 누르면 안내 카드가 열려요' : '층을 누르면 안내 카드가 열려요 · 「이 층 평면」으로 돌아가기');
    if (fly) flyTo(m === 'p' ? viewPlan() : viewBuilding(), m === 'p' ? 1700 : 1300);
  }

  // ── 카드 ─────────────────────────────────────────────
  let cardKey = null;
  function openCard(key) {
    const f = FL.find(x => x.key === key); if (!f) return;
    if (!IDX && mode === 'p') return;
    cardKey = key; card.style.setProperty('--c', f.color);
    const here = key === TD.cur;
    const upward = KEYS.indexOf(key) < KEYS.indexOf(TD.cur);
    const go = here ? (IDX ? `<a class="go" href="#" data-dir>데이터 내역서 · 층 안내 보기</a>` : `<a class="go" href="#" data-plan>이 층 평면 보기</a>`)
      : `<a class="go" href="${esc(f.file)}">${esc(f.label)} ${key === '00' ? '데이터 센터(목차)로 올라가기' : upward ? '이 층으로 올라가기' : '이 층으로 내려가기'} →</a>`;
    const where = key === '00' ? '지상 1층' : `지하 ${esc(f.label.slice(1))}층`;
    card.innerHTML = `<button class="x" type="button" aria-label="닫기">×</button><span class="k">${where} · ${esc(f.en)} · ${esc(f.branch)}</span><h4>${esc(f.dept)}</h4><p><b>${esc(f.ep)}</b> ${esc(f.title)}</p><p>${esc(f.biz)}</p>${here && !IDX ? '<p class="k">지금 계신 층입니다.</p>' : ''}${go}`;
    card.hidden = false;
    card.querySelector('.x').onclick = closeCard;
    const pl = card.querySelector('[data-plan]'); if (pl) pl.onclick = ev => { ev.preventDefault(); setMode('p'); };
    const dr = card.querySelector('[data-dir]'); if (dr) dr.onclick = ev => { ev.preventDefault(); const t0 = document.getElementById('twt-inv'); if (t0) selTab(t0, true); };
    if (IDX) { markDir(key); evTo = f; }
  }
  function closeCard() { card.hidden = true; cardKey = null; if (IDX) markDir(null); }
  function markDir(k) { TW.querySelectorAll('.tw-dir li').forEach(li => li.classList.toggle('on', li.dataset.k === k)); }

  // ── 포인터 ───────────────────────────────────────────
  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2();
  let hoverKey = null, hoverRoom = -1, downAt = null;
  function pick(ev) {
    const r = renderer.domElement.getBoundingClientRect();
    ndc.set(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ndc, camera);
    if (!IDX && mode === 'p') {
      const ms = []; rooms.forEach(rm => { if (rm.meshes) ms.push(...rm.meshes); else ms.push(rm.mesh); });
      const h = ray.intersectObjects(ms, false)[0];
      return { room: h ? h.object.userData.room : -1 };
    }
    const h = ray.intersectObjects(hits, false)[0];
    return { key: h ? h.object.userData.key : null };
  }
  renderer.domElement.addEventListener('pointermove', ev => {
    const p = pick(ev);
    hoverKey = p.key || null; hoverRoom = p.room ?? -1;
    renderer.domElement.style.cursor = (hoverKey || hoverRoom >= 0) ? 'pointer' : '';
  });
  renderer.domElement.addEventListener('pointerleave', () => { hoverKey = null; hoverRoom = -1; });
  renderer.domElement.addEventListener('pointerdown', ev => { downAt = [ev.clientX, ev.clientY]; controls.autoRotate = false; setSpin(false); tween = null; });
  renderer.domElement.addEventListener('pointerup', ev => {
    if (!downAt || Math.hypot(ev.clientX - downAt[0], ev.clientY - downAt[1]) > 6) return;
    const p = pick(ev);
    if (p.room >= 0) goSec(rooms[p.room].r.id);
    else if (p.key) openCard(p.key);
    else closeCard();
  });

  // 안내판과 연동(목록에 마우스를 올리면 그 층이 빛나고 엘리베이터가 그 층으로)
  TW.querySelectorAll('.tw-dir li[data-k]').forEach(li => {
    const on = () => { hoverKey = li.dataset.k; const f = FL.find(x => x.key === li.dataset.k); if (f && IDX) evTo = f; };
    li.addEventListener('mouseenter', on); li.addEventListener('focusin', on);
    li.addEventListener('mouseleave', () => { hoverKey = null; });
  });
  const routeLis = [...TW.querySelectorAll('.tw-route li')];
  routeLis.forEach((li, i) => { li.addEventListener('mouseenter', () => { hoverRoom = i; }); li.addEventListener('mouseleave', () => { hoverRoom = -1; }); });

  function setSpin(on) {
    const b = $t('.tw-tools button[data-v=spin]'); if (!b) return;
    b.setAttribute('aria-pressed', on ? 'true' : 'false'); controls.autoRotate = on && !REDUCED;
  }
  TW.querySelectorAll('.tw-tools button').forEach(b => b.addEventListener('click', () => {
    const v = b.dataset.v;
    if (v === 'spin') { setSpin(b.getAttribute('aria-pressed') !== 'true'); return; }
    setMode(v);
  }));

  // ── 크기 · 화면에 보일 때만 그리기 ──────────────────────
  function resize() {
    const w = stage.clientWidth, h = stage.clientHeight; if (!w || !h) return;
    renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
  }
  new ResizeObserver(() => resize()).observe(stage); resize();
  let visible = true;
  new IntersectionObserver(es => { visible = es[0].isIntersecting; }, { threshold: 0.01 }).observe(stage);

  // 엘리베이터: 목차에서는 천천히 오르내리고, 회차 쪽에서는 1층에서 그 층까지 내려간다
  let evTo = IDX ? null : cur;
  if (REDUCED && evTo) evCar.position.y = carStop(evTo);

  // 첫 시점
  const vb = viewBuilding(); camera.position.copy(vb.pos); controls.target.copy(vb.tg); controls.update();
  if (IDX) { setSpin(true); }
  else {
    floorObj[cur.key].bandM.emissiveIntensity = 0.6;
    if (REDUCED) { setMode('p'); pull = 1; }
    else setTimeout(() => { if (mode === 'b' && !tween) setMode('p'); }, 1500);
  }

  // ── 그리기 ───────────────────────────────────────────
  const clock = new THREE.Clock();
  let walkT = 0, lastNow = -1;
  const right = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), fwd = new THREE.Vector3();
  function frame() {
    requestAnimationFrame(frame);
    const dt = Math.min(clock.getDelta(), 0.05);
    if (!visible || document.hidden) return;
    const now = performance.now();
    if (tween) {
      const k = Math.min(1, (now - tween.s) / tween.ms), e2 = ease(k);
      camera.position.lerpVectors(tween.p0, tween.p1, e2); controls.target.lerpVectors(tween.t0, tween.t1, e2);
      if (k >= 1) tween = null;
    }
    controls.update();
    // 엘리베이터 카
    if (!REDUCED) {
      const ty = evTo ? carStop(evTo) : (FH('00') * 0.2 + (BOT - FH('00') * 0.2) * (0.5 - 0.5 * Math.cos(now / 9000)));
      evCar.position.y += (ty - evCar.position.y) * Math.min(1, dt * (evTo ? 2.2 : 6));
    }
    // 층 꺼내기
    if (!IDX) {
      pull += (pullTo - pull) * Math.min(1, dt * (REDUCED ? 60 : 3.2));
      if (Math.abs(pullTo - pull) < 0.001) pull = pullTo;
      const o = floorObj[cur.key]; o.g.position.z = PULL * pull; o.g.position.x = cur.tx;
      plan.visible = pull > 0.55;
      if (o.glass) { o.glass.visible = pull < 0.35; }
      if (o.deco) o.deco.forEach(m => { m.visible = pull < 0.35; });
      FL.forEach(f => { const g = floorObj[f.key].glass; if (g && f.key !== cur.key) g.material.opacity = (f.key === '00' ? 0.4 : f.key === '08' ? 0.42 : 0.34) * (1 - 0.45 * pull); });
    }
    // 강조 · 서버 표시등 깜빡임
    FL.forEach((f, i) => {
      const o = floorObj[f.key];
      const on = f.key === hoverKey || f.key === cardKey;
      const base = (!IDX && f.key === cur.key) ? 0.35 + 0.3 * Math.sin(now / 380) : 0;
      o.bandM.emissiveIntensity = on ? 0.9 : base;
      if (o.glass) o.glass.material.emissive?.set(on ? f.color : 0x000000), o.glass.material.emissiveIntensity = on ? 0.25 : 0;
      if (o.globe) { o.globe.rotation.y += dt * 0.6; o.globe.rotation.x += dt * 0.25; }
      if (o.fans) o.fans.forEach(fn => { fn.rotation.y += dt * (REDUCED ? 0 : 3); });
      if (o.leds && !REDUCED) o.leds.material.color.setStyle(f.color).multiplyScalar(0.75 + 0.25 * Math.sin(now / 260 + i * 1.7));
    });
    // 걷는 사람
    let nowRoom = -1;
    if (walker && plan.visible) {
      walkT = (walkT + dt * (REDUCED ? 0 : 0.9) / routeLen) % 1;
      const p = route.getPointAt(walkT), q = route.getTangentAt(walkT);
      walker.position.copy(p); walker.rotation.y = Math.atan2(q.x, q.z);
      walker.children[0].position.y = 0.27 + Math.abs(Math.sin(now / 140)) * 0.04;
      if (p.x < -PW / 2 + 1.55) nowRoom = 0;
      else rooms.forEach(rm => { if (rm.fm && Math.abs(p.x - rm.x) < rm.w / 2 && (rm.top ? p.z < 0 : p.z > 0)) nowRoom = rm.i; });
    }
    rooms.forEach(rm => {
      const on = rm.i === hoverRoom, w = rm.i === nowRoom;
      if (rm.fm) { rm.fm.opacity = on ? 0.6 : w ? 0.45 : 0.28; rm.fm.emissiveIntensity = on ? 0.5 : w ? 0.25 : 0; rm.wm.opacity = on ? 0.22 : 0.1; }
      else if (rm.mat) rm.mat.emissive?.set(on || w ? cur.color : 0x000000);
    });
    if (nowRoom !== lastNow) { routeLis.forEach((li, i) => li.classList.toggle('now', i === nowRoom)); lastNow = nowRoom; }
    // 라벨 위치
    const cw = stage.clientWidth, ch = stage.clientHeight;
    camera.getWorldDirection(fwd); right.crossVectors(fwd, up).normalize();
    const place = (el, vis, left) => {
      el.classList.toggle('hide', !vis);
      if (vis) el.style.transform = `translate(${((tmp.x + 1) / 2 * cw).toFixed(1)}px,${((1 - tmp.y) / 2 * ch).toFixed(1)}px) ${left === 'c' ? 'translate(-50%,-100%)' : left ? 'translate(-100%,-50%)' : 'translate(0,-50%)'}`;
    };
    labels.forEach(L => {
      let show;
      if (L.kind === 'fl') {
        show = IDX || mode === 'b' || L.key === TD.cur;
        if (!IDX && mode === 'p' && L.key === TD.cur) show = false;
        const f = L.f, o = floorObj[f.key];
        tmp.set(f.tx, f.y + Math.max(f.h, 0.6) / 2, o.g.position.z + DP / 2).addScaledVector(right, W * 0.55 + 0.35);
      } else {
        show = mode === 'p' && plan.visible;
        tmp.copy(L.rm.pos); plan.localToWorld(tmp);
      }
      tmp.project(camera);
      const vis = show && tmp.z < 1 && tmp.x > -1.2 && tmp.x < 1.2 && tmp.y > -1.2 && tmp.y < 1.2;
      place(L.el, vis, L.kind === 'fl' ? false : 'c');
      const on = L.kind === 'fl' ? (L.key === hoverKey || L.key === cardKey) : (L.i === hoverRoom || L.i === nowRoom);
      L.el.classList.toggle('on', on);
    });
    // 지표면 표시(왼쪽)
    tmp.set(-14, 0.05, FZ); tmp.project(camera);
    place(lbGround, (IDX || mode === 'b') && tmp.z < 1 && tmp.x > -1.05 && tmp.x < 1.2 && tmp.y > -1 && tmp.y < 1, false);
    renderer.render(scene, camera);
  }
  frame();
  return { setMode };
}
