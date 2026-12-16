"""BHS mascot "Plus" (working name), version 2.
The figure from the logo, given a fuller character: a big expressive head with eyes, brows and cheeks,
a plus-shaped tuft that makes the silhouette readable at icon size, a body split along the logo's swoosh,
a white collar and a BHS badge, a courier bag (BHS ships medicines across borders), arms with mitten
hands and shoes, standing on the logo's cross. Deliberately not a pill, and it never carries medicine.
Principles taken from mascot design writing: strong silhouette, exaggerated readable face, a prop that
tells the brand's story, a simple colour hierarchy, and a set of poses and views so it stays consistent.

Run:  python -m pip install bpy==5.2.3 ; python tools/build_mascot.py OUTDIR  [--only=wave,rest]
Outputs: mascot-<pose>.png for rest, wave, point, cheer, think; turn-<angle>.png views; mascot.glb (wave)."""
import sys, math, bpy, bmesh
from mathutils import Vector, Euler

OUT = [a for a in sys.argv if not a.startswith("--")][-1]
# linear values of the logo colours: green #2C8A1E, blue #0B4EA2, navy #0A2238
GREEN = (0.025, 0.254, 0.013, 1); BLUE = (0.0034, 0.074, 0.362, 1); NAVY = (0.003, 0.016, 0.040, 1)
WHITE = (0.90, 0.92, 0.93, 1); BLACK = (0.002, 0.003, 0.006, 1); CHEEK = (0.62, 0.16, 0.13, 1)
MOUTH = (0.08, 0.008, 0.012, 1); TONGUE = (0.70, 0.20, 0.18, 1); SILVER = (0.80, 0.81, 0.83, 1)
HEAD_C = Vector((0.0, 0.0, 0.84))

def reset(): bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name, col, rough=0.42, coat=0.25, metal=0.0, sheen=0.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name)
    try: m.use_nodes = True
    except Exception: pass
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = col; b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    for k, v in (("Coat Weight", coat), ("Sheen Weight", sheen)):
        if k in b.inputs: b.inputs[k].default_value = v
    return m

def link(o): bpy.context.scene.collection.objects.link(o); return o
def smooth(me):
    for p in me.polygons: p.use_smooth = True

def obj(name, me, m, loc=(0, 0, 0), parent=None):
    o = link(bpy.data.objects.new(name, me)); o.location = loc
    if m is not None: o.data.materials.append(m)
    if parent: o.parent = parent
    return o

def sphere(name, r, loc, m, scale=(1, 1, 1), parent=None, rot=None, cut_top=False):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=18, radius=r)
    if cut_top:  # keep the lower half and close it: a "D" shaped open mouth
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > 1e-4], context="VERTS")
        bmesh.ops.holes_fill(bm, edges=bm.edges, sides=0)
    for v in bm.verts: v.co = Vector((v.co.x * scale[0], v.co.y * scale[1], v.co.z * scale[2]))
    if rot: bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Euler(rot).to_matrix())
    bm.to_mesh(me); bm.free(); smooth(me)
    return obj(name, me, m, loc, parent)

def box(name, size, loc, m, bevel=0.035, parent=None, rot=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    bmesh.ops.bevel(bm, geom=list(bm.edges) + list(bm.verts), offset=bevel, segments=4, affect="EDGES", profile=0.5)
    if rot: bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Euler(rot).to_matrix())
    bm.to_mesh(me); bm.free(); smooth(me)
    return obj(name, me, m, loc, parent)

def disc(name, r, depth, loc, m, rot=(0, 0, 0), parent=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=40, radius1=r, radius2=r, depth=depth)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Euler(rot).to_matrix())
    bm.to_mesh(me); bm.free()
    return obj(name, me, m, loc, parent)

def tube(name, pts, radii, m, depth, parent=None, cyclic=False):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = depth; cu.bevel_resolution = 5
    cu.use_fill_caps = True; cu.resolution_u = 14
    sp = cu.splines.new("BEZIER"); sp.bezier_points.add(len(pts) - 1); sp.use_cyclic_u = cyclic
    for bp, p, r in zip(sp.bezier_points, pts, radii):
        bp.co = p; bp.handle_left_type = bp.handle_right_type = "AUTO"; bp.radius = r
    return obj(name, cu, m, (0, 0, 0), parent)

def body(m_blue, m_green):
    """A bean-shaped body split diagonally like the logo's swoosh: blue below, green above."""
    me = bpy.data.meshes.new("body"); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=28, radius=1)
    for v in bm.verts:
        zn = v.co.z; taper = 1 - 0.28 * max(zn, 0) + 0.06 * min(zn, 0)
        v.co = Vector((v.co.x * 0.165 * taper, v.co.y * 0.14 * taper, v.co.z * 0.205))
    # cut along the swoosh line so the colour edge is clean, not stepped
    bmesh.ops.bisect_plane(bm, geom=list(bm.verts) + list(bm.edges) + list(bm.faces), dist=1e-5,
                           plane_co=(0, 0, 0.01), plane_no=Vector((-0.30, 0, 1)).normalized())
    bm.to_mesh(me); bm.free(); smooth(me)
    o = obj("body", me, m_blue, (0, 0, 0.43)); o.data.materials.append(m_green)
    for p in me.polygons:
        c = p.center; p.material_index = 1 if c.z > 0.01 + 0.30 * c.x + 1e-6 else 0
    return o

# pose: arm (elbow, hand) per side in world space, head tilt (degrees), brows, mouth, eyes, gaze, finger
POSES = {
    "rest":  dict(r=((0.20, 0.0, 0.45), (0.22, -0.04, 0.34)), l=((-0.20, 0.0, 0.45), (-0.22, -0.04, 0.34)),
                  tilt=3, brow=(0.0, 0.0), mouth="smile", eyes=("open", "open"), gaze=(0, 0)),
    "wave":  dict(r=((0.28, -0.02, 0.66), (0.36, -0.04, 0.88)), l=((-0.20, 0.0, 0.45), (-0.22, -0.04, 0.34)),
                  tilt=8, brow=(0.018, 0.018), mouth="open", eyes=("open", "open"), gaze=(0.004, 0.002)),
    "point": dict(r=((0.27, -0.06, 0.55), (0.44, -0.12, 0.60)), l=((-0.20, 0.0, 0.45), (-0.22, -0.04, 0.34)),
                  tilt=-4, brow=(0.004, 0.02), mouth="smile", eyes=("open", "wink"), gaze=(0.010, 0.0), finger=True),
    "cheer": dict(r=((0.26, 0.0, 0.70), (0.31, -0.03, 0.94)), l=((-0.26, 0.0, 0.70), (-0.31, -0.03, 0.94)),
                  tilt=0, brow=(0.022, 0.022), mouth="open", eyes=("happy", "happy"), gaze=(0, 0)),
    "think": dict(r=((0.21, -0.14, 0.52), (0.07, -0.20, 0.70)), l=((-0.17, -0.10, 0.44), (0.02, -0.17, 0.47)),
                  tilt=-7, brow=(0.024, -0.004), mouth="flat", eyes=("open", "open"), gaze=(-0.008, 0.008)),
}

def build(pose):
    reset(); P = POSES[pose]
    g = mat("bhs_green", GREEN, 0.45, 0.25, sheen=0.25); b = mat("bhs_blue", BLUE, 0.4, 0.3)
    n = mat("bhs_navy", NAVY, 0.3, 0.6); w = mat("bhs_white", WHITE, 0.5, 0.2, sheen=0.2)
    k = mat("bhs_black", BLACK, 0.15, 1.0); s = mat("bhs_silver", SILVER, 0.22, 0.0, metal=1.0)
    ch = mat("bhs_cheek", CHEEK, 0.7, 0.0); mo = mat("bhs_mouth", MOUTH, 0.6); tg = mat("bhs_tongue", TONGUE, 0.55)

    # base: the logo's cross, back and left arms green, front and right arms blue
    box("cross_l", (0.62, 0.30, 0.08), (-0.16, 0, 0.04), g); box("cross_back", (0.30, 0.62, 0.079), (0, 0.16, 0.0405), g)
    box("cross_r", (0.46, 0.30, 0.081), (0.24, 0, 0.0395), b); box("cross_front", (0.30, 0.46, 0.082), (0, -0.24, 0.039), b)

    # legs and shoes
    for x in (-0.075, 0.075):
        tube(f"leg_{x}", [(x * 0.9, 0, 0.30), (x, -0.005, 0.20), (x * 1.05, -0.01, 0.125)], [1, 1, 1], b, 0.042)
        sphere(f"shoe_{x}", 0.07, (x * 1.12, -0.035, 0.118), n, (0.85, 1.3, 0.55))
        box(f"sole_{x}", (0.11, 0.17, 0.018), (x * 1.12, -0.035, 0.088), w, 0.008)

    body(b, g)
    ring = [(0.092 * math.cos(a), 0.078 * math.sin(a), 0.605 + 0.012 * math.cos(a + 1.2)) for a in [i * math.pi / 8 for i in range(16)]]
    tube("collar", ring, [1] * len(ring), w, 0.026, cyclic=True)

    # BHS badge on the chest: a silver disc with a blue plus
    disc("badge", 0.036, 0.012, (0.055, -0.118, 0.505), s, rot=(math.radians(80), 0, math.radians(-14)))
    for i, size in enumerate(((0.038, 0.006, 0.011), (0.011, 0.006, 0.038))):
        box(f"badge_plus_{i}", size, (0.057, -0.126, 0.505), b, 0.003, rot=(math.radians(-10), 0, math.radians(-14)))

    # courier bag: BHS ships medicines across borders. Strap from the right shoulder, bag at the left hip.
    tube("strap", [(0.10, -0.06, 0.60), (0.035, -0.125, 0.53), (-0.06, -0.135, 0.43), (-0.15, -0.09, 0.36)], [1, 1, 1, 1], n, 0.011)
    brot = (0, math.radians(-8), math.radians(20))
    box("bag", (0.15, 0.07, 0.12), (-0.19, -0.075, 0.31), b, 0.022, rot=brot)
    box("bag_flap", (0.152, 0.03, 0.065), (-0.198, -0.105, 0.338), n, 0.014, rot=brot)
    for i, size in enumerate(((0.04, 0.008, 0.012), (0.012, 0.008, 0.04))):
        box(f"bag_plus_{i}", size, (-0.207, -0.122, 0.336), w, 0.003, rot=brot)

    # arms with mitten hands
    for side, key in ((1, "r"), (-1, "l")):
        sh = Vector((0.125 * side, -0.005, 0.555)); el = Vector(P[key][0]); hd = Vector(P[key][1])
        tube(f"arm_{key}", [sh, el, hd], [1.0, 0.92, 0.85], g, 0.038)
        d = (hd - el).normalized(); palm = hd + d * 0.03
        if hd.z > 0.8:  # raised hand: an open, flat mitten facing the viewer reads as a wave
            sphere(f"hand_{key}", 0.052, palm, g, (1.0, 0.45, 1.25))
            sphere(f"thumb_{key}", 0.02, palm + Vector((-0.05 * side, -0.005, -0.01)), g, (1.3, 0.8, 0.9))
        else:
            sphere(f"hand_{key}", 0.048, palm, g, (1, 0.82, 1.05))
            sphere(f"thumb_{key}", 0.019, palm + Vector((-0.03 * side, -0.03, 0.012)), g, (1, 1, 1.2))
        if key == "r" and P.get("finger"):
            tube("finger", [palm + d * 0.02, palm + d * 0.065, palm + d * 0.085], [1, 1, 0.9], g, 0.016)

    # head and face, parented to a pivot so the whole head can tilt
    piv = link(bpy.data.objects.new("head_pivot", None)); piv.location = HEAD_C
    sphere("head", 0.205, (0, 0, 0), g, (1.06, 0.95, 0.93), piv)
    # plus-shaped tuft: makes the silhouette readable even as a small icon
    tube("tuft_stem", [(0, 0.01, 0.175), (0.008, 0.012, 0.215), (0.02, 0.012, 0.245)], [1, 1, 1], g, 0.018, piv)
    for i, size in enumerate(((0.10, 0.034, 0.034), (0.034, 0.034, 0.10))):
        box(f"tuft_plus_{i}", size, (0.022, 0.012, 0.275), b, 0.014, piv, rot=(math.radians(-10), 0, 0))
    gx, gz = P["gaze"]
    for side in (-1, 1):
        ex = 0.075 * side; kind = P["eyes"][0 if side < 0 else 1]
        if kind == "open":
            sphere(f"eye_{side}", 0.058, (ex, -0.150, 0.010), w, (0.82, 0.48, 1.12), piv)
            sphere(f"iris_{side}", 0.036, (ex + gx, -0.172, 0.004 + gz), n, (0.95, 0.42, 1.08), piv)
            sphere(f"pupil_{side}", 0.019, (ex + gx * 1.15, -0.183, 0.003 + gz * 1.15), k, (1, 0.4, 1.1), piv)
            sphere(f"glint_{side}", 0.009, (ex + gx + 0.012, -0.192, 0.020 + gz), w, (1, 0.5, 1), piv)
            sphere(f"glint2_{side}", 0.005, (ex + gx - 0.010, -0.191, -0.010 + gz), w, (1, 0.5, 1), piv)
        else:  # closed eye: a happy arc for "happy", a wink for "wink"
            tube(f"eye_arc_{side}", [(ex - 0.035, -0.176, -0.004), (ex, -0.186, 0.026), (ex + 0.035, -0.176, -0.004)], [1, 1, 1], n, 0.0105, piv)
        rb = P["brow"][0 if side < 0 else 1]
        tube(f"brow_{side}", [(ex - 0.040 * side, -0.170, 0.092 + rb), (ex, -0.178, 0.101 + rb), (ex + 0.038 * side, -0.165, 0.080 + rb * 0.6)], [1, 1, 0.8], n, 0.011, piv)
        sphere(f"cheek_{side}", 0.03, (0.135 * side, -0.142, -0.052), ch, (1, 0.35, 0.62), piv)
    m = P["mouth"]
    if m == "open":
        sphere("mouth", 0.05, (0, -0.170, -0.060), mo, (1.0, 0.42, 0.78), piv, cut_top=True)
        sphere("tongue", 0.024, (0.0, -0.181, -0.083), tg, (1.2, 0.45, 0.6), piv)
        box("teeth", (0.06, 0.01, 0.012), (0, -0.184, -0.064), w, 0.004, piv)
    elif m == "smile":
        tube("smile", [(-0.05, -0.172, -0.048), (0, -0.188, -0.076), (0.05, -0.172, -0.048)], [0.8, 1.1, 0.8], n, 0.009, piv)
    else:
        tube("mouth_flat", [(-0.03, -0.182, -0.066), (0.005, -0.186, -0.070), (0.035, -0.18, -0.060)], [1, 1, 1], n, 0.008, piv)
    piv.rotation_euler = (0, math.radians(-P["tilt"]), 0)

def stage(cam_angle=0.0, res=900, samples=int(__import__("os").environ.get("S","48"))):
    sc = bpy.context.scene
    world = bpy.data.worlds.new("w"); sc.world = world
    try: world.use_nodes = True
    except Exception: pass
    bg = world.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = (0.85, 0.89, 0.93, 1); bg.inputs["Strength"].default_value = 0.55
    for name, loc, power, size in (("key", (1.3, -1.6, 3.0), 165, 2.4), ("fill", (-2.1, -1.3, 1.1), 60, 2.2), ("rim", (-0.6, 2.2, 1.9), 160, 1.0), ("rim2", (1.4, 1.6, 1.2), 70, 1.0)):
        L = bpy.data.lights.new(name, "AREA"); L.energy = power; L.size = size
        if name != "key":
            try: L.use_shadow = False  # only the key light casts the ground shadow
            except Exception: pass
        o = link(bpy.data.objects.new(name, L)); o.location = loc
        o.rotation_euler = (Vector((0, 0, 0.55)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    # soft ground shadow that keeps the background transparent
    me = bpy.data.meshes.new("ground"); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=30); bm.to_mesh(me); bm.free()
    gr = obj("ground", me, None); gr.is_shadow_catcher = True
    cam = bpy.data.cameras.new("cam"); cam.lens = 62
    c = link(bpy.data.objects.new("cam", cam))
    a = math.radians(cam_angle) + math.atan2(0.95, 2.75)
    c.location = (2.91 * math.sin(a), -2.91 * math.cos(a), 1.0)
    c.rotation_euler = (Vector((0, 0, 0.53)) - c.location).to_track_quat("-Z", "Y").to_euler(); sc.camera = c
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = samples
    try: sc.cycles.use_denoising = True
    except Exception: pass
    sc.render.film_transparent = True; sc.render.resolution_x = sc.render.resolution_y = res
    sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"

def render(path):
    bpy.context.scene.render.filepath = path; bpy.ops.render.render(write_still=True)

def export_glb():
    sc = bpy.context.scene
    for o in [o for o in sc.objects if o.type in ("LIGHT", "CAMERA") or o.name == "ground"]: bpy.data.objects.remove(o)
    dg = bpy.context.evaluated_depsgraph_get()
    for o in [o for o in sc.objects if o.type == "CURVE"]:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); smooth(me)
        nobj = link(bpy.data.objects.new(o.name + "_mesh", me)); nobj.matrix_world = o.matrix_world.copy()
        bpy.data.objects.remove(o)
    for o in sc.objects: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=f"{OUT}/mascot.glb", export_format="GLB", use_selection=True, export_apply=True, export_yup=True)
    print("triangles", sum(len(p.vertices) - 2 for o in sc.objects if o.type == "MESH" for p in o.data.polygons))

if __name__ == "__main__":
    only = [a for a in sys.argv if a.startswith("--only=")]
    poses = only[0][7:].split(",") if only else list(POSES)
    for pose in poses:
        build(pose); stage(); render(f"{OUT}/mascot-{pose}.png"); print("rendered", pose)
    if not only:
        front = math.degrees(math.atan2(0.95, 2.75))
        for ang in (0, 45, 90, 180):  # turnaround views of the rest pose: front, three-quarter, side, back
            build("rest"); stage(cam_angle=ang - front, res=600, samples=32)
            render(f"{OUT}/turn-{ang}.png"); print("turn", ang)
        build("wave"); export_glb()
