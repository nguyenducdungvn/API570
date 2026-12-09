// Mạch ống 3D minh hoạ: CML, điểm phun, ống bọc cách nhiệt (CUI), mặt tiếp giáp đất–không khí (SAI), nhánh cụt (dead leg).
// Số liệu CML là ví dụ học tập do PHATECO đặt ra.
import * as THREE from '../vendor/three.module.min.js';
import { OrbitControls } from '../vendor/OrbitControls.js';

const CMLS = [
  { id: 'CML-01', pos: [-6, 0, 0], where: 'Đoạn ống thẳng sau bơm', ti: 0.375, tp: 0.352, ta: 0.344, yLT: 12, yST: 4, tr: 0.180, note: 'Ăn mòn đều, chậm.' },
  { id: 'CML-02', pos: [-2, 0, 0], where: 'Ngay sau điểm phun (vùng xáo trộn)', ti: 0.375, tp: 0.300, ta: 0.262, yLT: 12, yST: 4, tr: 0.180, note: 'Điểm phun: Table 1 giới hạn đo chiều dày tối đa 3 năm; vùng xáo trộn sau điểm phun thường ăn mòn mạnh hơn.' },
  { id: 'CML-03', pos: [2, 0, 0], where: 'Co 90° (elbow), phía lưng co', ti: 0.375, tp: 0.330, ta: 0.312, yLT: 12, yST: 4, tr: 0.180, note: 'Co là vị trí hay bị erosion-corrosion.' },
  { id: 'CML-04', pos: [2, 3, 0], where: 'Đoạn ống đứng có bọc cách nhiệt', ti: 0.375, tp: 0.335, ta: 0.316, yLT: 12, yST: 4, tr: 0.180, note: 'Ăn mòn dưới lớp cách nhiệt (CUI) xảy ra mặt ngoài; cần kiểm tra theo chương trình CUI.' },
  { id: 'CML-05', pos: [7, 3, 0], where: 'Đoạn xuống đất, sát mặt đất', ti: 0.375, tp: 0.320, ta: 0.296, yLT: 12, yST: 4, tr: 0.180, note: 'Mặt tiếp giáp đất–không khí (SAI): ẩm đọng, lớp bọc dễ hỏng.' },
  { id: 'CML-06', pos: [-2, 0, 2.6], where: 'Nhánh cụt (dead leg)', ti: 0.375, tp: 0.345, ta: 0.330, yLT: 12, yST: 4, tr: 0.180, note: 'Dead leg: dòng chảy đứng, cặn và nước tụ lại.' }
];

function cr(c) {
  const lt = (c.ti - c.ta) / c.yLT, st = (c.tp - c.ta) / c.yST;
  const rlL = (c.ta - c.tr) / lt, rlS = (c.ta - c.tr) / st;
  return { lt, st, rlL, rlS, rl: Math.min(rlL, rlS) };
}

export function mount(box) {
  box.innerHTML = '';
  const W = box.clientWidth, H = box.clientHeight;
  const renderer = new THREE.WebGLRenderer({ antialias: true });
  renderer.setPixelRatio(Math.min(2, window.devicePixelRatio));
  renderer.setSize(W, H);
  box.appendChild(renderer.domElement);
  const hud = document.createElement('div');
  hud.className = 'hud';
  hud.innerHTML = 'Kéo để xoay, cuộn để phóng to. Chạm vào điểm cam (CML) để xem số liệu.';
  box.appendChild(hud);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x0f2236);
  const cam = new THREE.PerspectiveCamera(45, W / H, 0.1, 200);
  cam.position.set(4, 9, 16);
  const ctl = new OrbitControls(cam, renderer.domElement);
  ctl.target.set(1, 1.5, 0.5);
  ctl.enableDamping = true;
  scene.add(new THREE.HemisphereLight(0xdbe6f0, 0x223344, 1.6));
  const sun = new THREE.DirectionalLight(0xffffff, 1.6); sun.position.set(6, 12, 8); scene.add(sun);

  const steel = new THREE.MeshStandardMaterial({ color: 0x8fa9c4, metalness: 0.6, roughness: 0.4 });
  const R = 0.32;
  function pipe(a, b, mat = steel, r = R) {
    const va = new THREE.Vector3(...a), vb = new THREE.Vector3(...b);
    const len = va.distanceTo(vb);
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, 28), mat);
    m.position.copy(va).add(vb).multiplyScalar(0.5);
    m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), vb.clone().sub(va).normalize());
    scene.add(m); return m;
  }
  function joint(p) { const s = new THREE.Mesh(new THREE.SphereGeometry(R * 1.02, 24, 16), steel); s.position.set(...p); scene.add(s); }

  // bình/bơm đầu tuyến
  const tank = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.1, 2.6, 32), new THREE.MeshStandardMaterial({ color: 0x5c7a99, metalness: 0.4, roughness: 0.5 }));
  tank.position.set(-9, 0.6, 0); scene.add(tank);
  // tuyến chính
  pipe([-8, 0, 0], [2, 0, 0]); joint([2, 0, 0]);
  pipe([2, 0, 0], [2, 3, 0]); joint([2, 3, 0]);
  pipe([2, 3, 0], [7, 3, 0]); joint([7, 3, 0]);
  pipe([7, 3, 0], [7, -2, 0]);
  // ống bọc cách nhiệt (CUI) trên đoạn đứng
  const ins = pipe([2, 0.7, 0], [2, 2.6, 0], new THREE.MeshStandardMaterial({ color: 0xd9d4c7, transparent: true, opacity: 0.55, roughness: 0.9 }), R * 1.8);
  void ins;
  // điểm phun
  pipe([-3, 0, 0], [-3, 1.4, 0], new THREE.MeshStandardMaterial({ color: 0xf6c343 }), 0.1);
  const inj = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.4, 16), new THREE.MeshStandardMaterial({ color: 0xf6c343 }));
  inj.position.set(-3, 1.6, 0); scene.add(inj);
  // nhánh cụt
  joint([-2, 0, 0]); pipe([-2, 0, 0], [-2, 0, 3]);
  const cap = new THREE.Mesh(new THREE.SphereGeometry(R, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2), steel);
  cap.rotation.x = Math.PI / 2; cap.position.set(-2, 0, 3); scene.add(cap);
  // mặt đất (SAI)
  const ground = new THREE.Mesh(new THREE.BoxGeometry(8, 0.1, 6), new THREE.MeshStandardMaterial({ color: 0x6b4f2f, roughness: 1 }));
  ground.position.set(7, -0.9, 0); scene.add(ground);
  const grid = new THREE.GridHelper(30, 30, 0x2c4560, 0x1e3650); grid.position.y = -1.6; scene.add(grid);

  // nhãn
  function label(text, p, color = '#dbe6f0') {
    const c = document.createElement('canvas'); c.width = 512; c.height = 96;
    const g = c.getContext('2d'); g.font = '600 40px "Be Vietnam Pro", sans-serif'; g.fillStyle = color; g.fillText(text, 8, 60);
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true }));
    sp.scale.set(3.2, 0.6, 1); sp.position.set(...p); scene.add(sp);
  }
  label('Điểm phun', [-3, 2.3, 0], '#f6c343');
  label('Cách nhiệt (CUI)', [3.9, 1.6, 0]);
  label('Đất–không khí (SAI)', [8.9, -0.4, 0]);
  label('Nhánh cụt', [-2, 0.9, 3.2]);

  // CML
  const pick = [];
  const mk = new THREE.MeshStandardMaterial({ color: 0xe8772e, emissive: 0x7a3000 });
  CMLS.forEach((c) => {
    const ring = new THREE.Mesh(new THREE.TorusGeometry(R * 1.25, 0.07, 10, 32), mk);
    ring.position.set(...c.pos);
    if (c.pos[1] !== 0 && c.pos[0] === 2) ring.rotation.x = Math.PI / 2; // ống đứng
    else if (c.pos[2] > 0) ring.rotation.y = 0; else ring.rotation.y = Math.PI / 2;
    if (c.id === 'CML-05') { ring.rotation.set(Math.PI / 2, 0, 0); ring.position.set(7, -0.6, 0); }
    ring.userData = c; scene.add(ring); pick.push(ring);
  });

  const ray = new THREE.Raycaster(), v2 = new THREE.Vector2();
  renderer.domElement.addEventListener('pointerup', (e) => {
    const b = renderer.domElement.getBoundingClientRect();
    v2.set(((e.clientX - b.left) / b.width) * 2 - 1, -((e.clientY - b.top) / b.height) * 2 + 1);
    ray.setFromCamera(v2, cam);
    const hit = ray.intersectObjects(pick)[0];
    if (!hit) return;
    const c = hit.object.userData, k = cr(c);
    const f = (x, d = 4) => (Math.round(x * 10 ** d) / 10 ** d).toString();
    hud.innerHTML = `<b>${c.id}</b> · ${c.where}<br>t<sub>initial</sub> ${c.ti} · t<sub>previous</sub> ${c.tp} (${c.yST} năm trước) · t<sub>actual</sub> ${c.ta} · t<sub>required</sub> ${c.tr} in<br>` +
      `CR(LT) = ${f(k.lt, 5)} in/năm · CR(ST) = ${f(k.st, 5)} in/năm → RL ngắn nhất = <b>${f(k.rl, 1)} năm</b>, ½ RL = ${f(k.rl / 2, 1)} năm<br>${c.note}`;
  });

  function size() { const w = box.clientWidth, h = box.clientHeight; renderer.setSize(w, h); cam.aspect = w / h; cam.updateProjectionMatrix(); }
  window.addEventListener('resize', size);
  (function loop() { ctl.update(); renderer.render(scene, cam); requestAnimationFrame(loop); })();
}
