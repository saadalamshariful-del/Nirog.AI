// timeline.js - the capsule-pot hero as a PURE FUNCTION of scroll progress p (0..1).
// Nothing here keeps state between calls, so scrolling back up replays every frame in reverse:
// the lid screws back on and the capsules fly back into the pot. Shared by the page and the tests.

export const TIMELINE = { unscrew: [0.06, 0.28], liftAway: [0.28, 0.40], pour: [0.40, 0.86], settle: [0.86, 1.0] };
export const THREAD = { turns: 1.5, pitch: 0.004 };   // must match blender/build_capsule_pot.py

const clamp01 = x => Math.min(1, Math.max(0, x));
export const seg = (p, [a, b]) => clamp01((p - a) / (b - a));
export const easeInOut = t => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
export const easeOut = t => 1 - Math.pow(1 - t, 3);

/**
 * @param THREE  the three.js namespace (passed in so this file has no import map dependency)
 * @param o.pour   parsed capsule_pour.json
 * @param o.pot    Object3D 'Pot' (parent: the pour group, turned -90deg about Y so the pour falls screen-right)
 * @param o.lid    Object3D 'Lid' (parent: the stage, not the pour group)
 * @param o.shells InstancedMesh[] (one per capsule shell), count = pour.count, parent: the pour group.
 *                 Put the shell's own glTF node matrix in mesh.userData.offset: optimized (quantized) GLBs keep
 *                 scale and offset on the node, and InstancedMesh ignores node transforms.
 * @returns apply(p)
 */
export function createPourTimeline(THREE, { pour, pot, lid, shells }) {
  const N = pour.count;
  const lidBase = lid.position.clone();
  const START = pour.settled_frame - 1, END = pour.frames - 1;

  // final "constellation": capsules lie in neat staggered rows in front of and right of the pot.
  // Pour-group axes: local -Z = screen right, local +X = towards the camera.
  const targets = Array.from({ length: N }, (_, i) => {
    // 4 columns x 6 rows: column pitch > capsule length (21.7 mm), row pitch > capsule diameter (7.6 mm)
    const col = i % 4, row = Math.floor(i / 4), jitter = Math.sin(i * 12.9898) * 0.25;   // deterministic
    const screenX = 0.022 + col * 0.025 + (row % 2) * 0.008, depth = -0.012 + row * 0.0095;
    return {
      p: new THREE.Vector3(depth, 0.0037, -screenX),
      q: new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.PI / 2, 0, jitter * 0.6)),   // long axis along screen-x
    };
  });
  const UPRIGHT = new THREE.Quaternion();

  const vA = new THREE.Vector3(), vB = new THREE.Vector3(), qA = new THREE.Quaternion(), qB = new THREE.Quaternion();
  const P = new THREE.Vector3(), Q = new THREE.Quaternion(), M = new THREE.Matrix4(), MS = new THREE.Matrix4(), ONE = new THREE.Vector3(1, 1, 1);
  const IDENTITY = new THREE.Matrix4();
  const sample = (rowA, rowB, t) => {
    vA.fromArray(rowA, 0); vB.fromArray(rowB, 0); P.lerpVectors(vA, vB, t);
    qA.fromArray(rowA, 3); qB.fromArray(rowB, 3); Q.slerpQuaternions(qA, qB, t);
  };

  return function apply(p) {
    // 1 + 2: the lid unscrews along the thread (turns x pitch of lift), then lifts and swings away to the left
    const u = easeInOut(seg(p, TIMELINE.unscrew));
    const l = easeOut(seg(p, TIMELINE.liftAway));
    lid.rotation.set(-0.35 * l, -u * THREAD.turns * Math.PI * 2, 0.45 * l);
    lid.position.set(lidBase.x - 0.06 * l,
                     lidBase.y + u * THREAD.turns * THREAD.pitch + 0.022 * Math.sin(l * Math.PI * 0.5),
                     lidBase.z + 0.02 * l);

    // 3: scrub the baked rigid-body pour (pot + every capsule), interpolating between baked frames
    const f = START + seg(p, TIMELINE.pour) * (END - START);
    const f0 = Math.floor(f), f1 = Math.min(END, f0 + 1), ft = f - f0;
    sample(pour.pot[f0], pour.pot[f1], ft);
    pot.position.copy(P); pot.quaternion.copy(Q);

    // 4: the pot sets itself back upright (open) while the capsules ease into the constellation
    const s = easeInOut(seg(p, TIMELINE.settle));
    if (s > 0) { pot.position.multiplyScalar(1 - s); pot.quaternion.slerp(UPRIGHT, s); }
    for (let i = 0; i < N; i++) {
      sample(pour.data[f0][i], pour.data[f1][i], ft);
      if (s > 0) { P.lerp(targets[i].p, s); Q.slerp(targets[i].q, s); }
      M.compose(P, Q, ONE);
      for (const m of shells) m.setMatrixAt(i, MS.multiplyMatrices(M, m.userData.offset ?? IDENTITY));
    }
    for (const m of shells) m.instanceMatrix.needsUpdate = true;
  };
}
