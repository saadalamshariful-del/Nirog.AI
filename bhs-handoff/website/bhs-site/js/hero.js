// Home hero: the capsule-pot scene, scrubbed by scroll. Self-hosted three.js 0.187 + Lenis 1.3.30, no CDN.
// One frame driver: three's animation loop also drives Lenis (no second rAF loop, no GSAP needed).
// Harness: index.html?p=0.5 freezes the scene at progress 0.5 for screenshots.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import Lenis from 'lenis';
import { createPourTimeline } from './timeline.js';

const root = document.documentElement;
const MODELS = 'models/';
const params = new URLSearchParams(location.search);
const frozenP = params.has('p') ? Math.min(1, Math.max(0, +params.get('p'))) : null;
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const saveData = navigator.connection?.saveData === true;
const hero = document.getElementById('hero');
const canvas = document.getElementById('gl');
const steps = [...hero.querySelectorAll('.step')];
const bar = hero.querySelector('.hero-progress i');

function updateCopy(p) {
  for (const s of steps) s.classList.toggle('on', p >= +s.dataset.from && p < +s.dataset.to);
  if (bar) bar.style.transform = `scaleX(${p.toFixed(3)})`;
}
function fallback(reason) {            // poster + flowing copy; nothing is hidden
  root.classList.remove('pin', 'gl-ready');
  if (reason) console.info('[hero] static version:', reason);
}

// Pin and scrub only when motion is welcome and WebGL exists. Decide before first paint of the hero.
const glOk = (() => { try { return !!document.createElement('canvas').getContext('webgl2'); } catch { return false; } })();
if (reduced || saveData || !glOk) {
  fallback(reduced ? 'reduced motion' : saveData ? 'save-data' : 'no WebGL');
} else {
  root.classList.add('pin');
  updateCopy(frozenP ?? 0);
  start().catch(err => fallback(err?.message || err));
}

async function start() {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  const mobile = matchMedia('(max-width: 760px)').matches;
  renderer.setPixelRatio(Math.min(devicePixelRatio, mobile ? 1.5 : 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.AgXToneMapping;
  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  pmrem.dispose();
  const camera = new THREE.PerspectiveCamera(30, 1, 0.01, 10);
  const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(0.4, 0.8, 0.6); scene.add(key);

  const stage = new THREE.Group();
  const pourGroup = new THREE.Group(); pourGroup.rotation.y = -Math.PI / 2;   // baked pour falls screen-right
  stage.add(pourGroup); scene.add(stage);

  // soft contact shadow (a gradient plane, cheaper than a shadow map)
  {
    const c = document.createElement('canvas'); c.width = c.height = 128;
    const g = c.getContext('2d'); const grd = g.createRadialGradient(64, 64, 0, 64, 64, 64);
    grd.addColorStop(0, 'rgba(12,29,46,.28)'); grd.addColorStop(1, 'rgba(12,29,46,0)');
    g.fillStyle = grd; g.fillRect(0, 0, 128, 128);
    const shadow = new THREE.Mesh(new THREE.PlaneGeometry(0.16, 0.16),
      new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
    shadow.rotation.x = -Math.PI / 2; shadow.position.y = -0.0005; stage.add(shadow);
  }

  const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
  const [potGltf, capGltf, pour] = await Promise.all([
    loader.loadAsync(MODELS + 'pot_lid.meshopt.glb'),
    loader.loadAsync(MODELS + 'capsule.meshopt.glb'),
    fetch(MODELS + 'capsule_pour.json').then(r => { if (!r.ok) throw new Error('pour data ' + r.status); return r.json(); }),
  ]);
  const logo = await new Promise(res => { const im = new Image(); im.onload = () => res(im); im.onerror = () => res(null); im.src = 'img/logo-180.png'; });

  // Animate pivot groups, never optimised glTF nodes (meshopt moves node origins and adds scale).
  const pot = new THREE.Group(); pot.add(potGltf.scene.getObjectByName('Pot')); pourGroup.add(pot);
  const lidNode = potGltf.scene.getObjectByName('Lid');
  const lid = new THREE.Group(); lid.position.set(0, 0.0725, 0);   // POT_H - NECK_H + 0.0005 (Blender script)
  lidNode.position.y -= lid.position.y; lid.add(lidNode); stage.add(lid);

  // Label sleeve painted at run time in the BHS pack style (white label, blue fine lines, green and blue wave),
  // taken from the hex-pot concept artwork. The mark is the client's own logo file.
  {
    const POT_R = 0.028, BODY_TOP = 0.085 - 0.010 - 0.013, y0 = 0.2 * BODY_TOP, y1 = 0.72 * BODY_TOP;
    const c = document.createElement('canvas'); c.width = 2048; c.height = 512;
    const g = c.getContext('2d');
    g.fillStyle = '#fbfcfb'; g.fillRect(0, 0, 2048, 512);
    g.lineWidth = 5; g.strokeStyle = '#0b4ea2';
    for (let k = 0; k < 6; k++) { g.beginPath(); g.moveTo(1180, 30 + k * 16); g.bezierCurveTo(1420, -10 + k * 16, 1560, 150 + k * 16, 1900, 60 + k * 16); g.stroke(); }
    const wave = (y, h, col) => { g.beginPath(); g.moveTo(0, y + 60); g.bezierCurveTo(600, y + 120, 1100, y - 40, 2048, y); g.lineTo(2048, y + h); g.bezierCurveTo(1100, y - 40 + h, 600, y + 120 + h, 0, y + 60 + h); g.closePath(); g.fillStyle = col; g.fill(); };
    wave(370, 34, '#2c8a1e'); wave(410, 30, '#0b4ea2');
    g.fillStyle = '#0b1b2b'; g.font = '500 112px system-ui, sans-serif'; g.fillText('Bio Health', 330, 210); g.fillText('Sciences', 330, 320);
    if (logo) g.drawImage(logo, 120, 120, 180, 180);
    const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    const sleeve = new THREE.Mesh(
      new THREE.CylinderGeometry(POT_R + 0.0002, POT_R + 0.0002, y1 - y0, 96, 1, true, -Math.PI * 0.05, Math.PI * 1.1),
      new THREE.MeshStandardMaterial({ map: tex, roughness: 0.75 }));
    sleeve.position.y = (y0 + y1) / 2; pot.add(sleeve);
  }
  // Lid in brushed silver, like the client's silver pot concept
  lid.traverse(o => { if (o.isMesh) { o.material = o.material.clone(); o.material.color.set('#d5dbe0'); o.material.metalness = 0.75; o.material.roughness = 0.32; } });

  // Capsules: one InstancedMesh per shell, sharing per-instance matrices (node matrix kept in userData.offset).
  const shells = [];
  capGltf.scene.updateMatrixWorld(true);
  capGltf.scene.traverse(o => {
    if (!o.isMesh) return;
    const m = new THREE.InstancedMesh(o.geometry, o.material, pour.count);
    m.userData.offset = o.matrixWorld.clone();
    m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.frustumCulled = false;
    shells.push(m); pourGroup.add(m);
  });
  const applyScene = createPourTimeline(THREE, { pour, pot, lid, shells });

  // Size and camera framing; hero geometry is measured here, never inside the scroll callback.
  let heroTop = 0, range = 1, needsRender = true;
  function resize() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / h; camera.updateProjectionMatrix();
    const wide = w / h > 1.1;
    stage.position.x = wide ? 0.045 : 0;
    camera.position.set(0, wide ? 0.075 : 0.11, wide ? 0.40 : 0.56);
    camera.lookAt(stage.position.x * 0.6, wide ? 0.04 : 0.055, 0);
    heroTop = hero.getBoundingClientRect().top + scrollY;
    range = Math.max(1, hero.offsetHeight - innerHeight);
    needsRender = true;
  }
  new ResizeObserver(resize).observe(hero);
  resize();

  let target = frozenP ?? 0, current = target;
  let lenis = null;
  if (frozenP === null) {
    lenis = new Lenis({ autoRaf: false, lerp: 0.1, anchors: true });
    const onScroll = ({ scroll }) => {
      target = Math.min(1, Math.max(0, (Math.round(scroll) - heroTop) / range));
      needsRender = true;
    };
    lenis.on('scroll', onScroll);
    onScroll({ scroll: scrollY });
    document.fonts?.ready.then(resize);
  }

  applyScene(current); updateCopy(current);
  await renderer.compileAsync(scene, camera);      // compile shaders before reveal, not mid-scroll
  renderer.render(scene, camera);
  root.classList.add('gl-ready');

  let visible = true;
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) needsRender = true; }).observe(canvas);
  canvas.addEventListener('webglcontextlost', ev => { ev.preventDefault(); renderer.setAnimationLoop(null); fallback('context lost'); });

  const clock = new THREE.Clock();
  renderer.setAnimationLoop(time => {
    lenis?.raf(time);                               // the only frame driver on the page
    const dt = Math.min(clock.getDelta(), 0.05);
    if (!visible) return;
    const prev = current;
    current += (target - current) * (1 - Math.exp(-7 * dt));   // frame-rate independent damping
    if (Math.abs(target - current) < 1e-4) current = target;
    if (!needsRender && current === prev) return;
    needsRender = false;
    applyScene(current); updateCopy(current);
    renderer.render(scene, camera);
    window.__ready = true;
  });
}
