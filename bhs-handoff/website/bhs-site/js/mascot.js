// Mascot page: a light three.js turntable for mascot/mascot.glb. Drag to turn; it rests when the pointer is still.
// Loads only when the viewer scrolls into view; static pictures stay on the page for no-WebGL and reduced motion.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const box = document.getElementById('mascot-viewer');
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const glOk = (() => { try { return !!document.createElement('canvas').getContext('webgl2'); } catch { return false; } })();
if (box && glOk) new IntersectionObserver((es, io) => { if (es[0].isIntersecting) { io.disconnect(); start().catch(e => console.info('[mascot] static only:', e?.message || e)); } }).observe(box);

async function start() {
  const canvas = box.querySelector('canvas');
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.AgXToneMapping;
  const scene = new THREE.Scene(); const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture; pmrem.dispose();
  const camera = new THREE.PerspectiveCamera(30, 1, 0.05, 20); camera.position.set(0, 0.55, 3.1); camera.lookAt(0, 0.48, 0);
  const key = new THREE.DirectionalLight(0xffffff, 1.4); key.position.set(1.5, 2, 2); scene.add(key);
  const gltf = await new GLTFLoader().loadAsync(box.dataset.model);
  const turn = new THREE.Group(); turn.add(gltf.scene); scene.add(turn);
  const resize = () => { const w = canvas.clientWidth, h = canvas.clientHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); };
  new ResizeObserver(resize).observe(canvas); resize();
  let target = -0.35, angle = target, dragX = null;
  canvas.addEventListener('pointerdown', e => { dragX = e.clientX; canvas.setPointerCapture(e.pointerId); canvas.style.cursor = 'grabbing'; });
  canvas.addEventListener('pointermove', e => { if (dragX === null) return; target += (e.clientX - dragX) * 0.01; dragX = e.clientX; });
  const end = () => { dragX = null; canvas.style.cursor = ''; };
  canvas.addEventListener('pointerup', end); canvas.addEventListener('pointercancel', end);
  canvas.tabIndex = 0;   // keyboard: arrow keys turn the model
  canvas.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') target -= 0.3; if (e.key === 'ArrowRight') target += 0.3; });
  await renderer.compileAsync(scene, camera); box.classList.add('ready');
  const clock = new THREE.Clock();
  renderer.setAnimationLoop(() => {
    const dt = Math.min(clock.getDelta(), 0.05);
    if (!reduced && dragX === null) target += dt * 0.25;            // slow idle turn, off under reduced motion
    angle += (target - angle) * (1 - Math.exp(-6 * dt)); turn.rotation.y = angle;
    renderer.render(scene, camera);
  });
}
