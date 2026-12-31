# Velario NOMADE "Origin of a Scent" v2 - grey-box previs, 296 frames @24fps, 9:16
# Run: blender -b -P previs.py -- <outdir>
import bpy, math, sys, json
from mathutils import Vector

OUT = sys.argv[sys.argv.index("--") + 1]

# ---------- palette (sRGB hex -> linear) ----------
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1.0,)
OBS, IVO, AMB, GOLD, PLUM, ORNG = lin("07060A"), lin("F4EEE4"), lin("C8781E"), lin("D4AF37"), lin("2A1222"), lin("D8641E")
WHITE, BLACK, GREY, PALE, RED = (1,1,1,1), (0,0,0,1), lin("8A8A8A"), lin("EADCC4"), lin("A3121E")
VIOLET, CRIMSON, BENZ = lin("6B3FA0"), lin("8E0F24"), lin("D9B77A")

# ---------- shot table (frames, inclusive) ----------
SHOTS = [
 ("01 ember streak", 1, 5), ("02 oud-ember burst", 6, 6), ("03 profile rim light", 7, 12),
 ("04 3x3 x-ray to CT disc", 13, 15), ("05 whip", 16, 16), ("B1 agarwood evolution", 17, 35),
 ("07 chip smears to smoke", 36, 38), ("B2 nomad pictogram", 39, 52), ("09 smear", 53, 53),
 ("B3 dune sunrise flare", 54, 76), ("11 saffron crocus", 77, 84), ("12 dark rose on plum", 85, 90),
 ("B4 circle match cuts", 91, 102), ("14 bottle radiograph", 103, 114), ("15 glass flash", 115, 115),
 ("16 amber floods glass", 116, 128), ("17 hero turn + cap seat", 129, 144), ("18 atomizer press", 145, 151),
 ("19 black", 152, 155), ("20 sillage nebula", 156, 171), ("21 profile in gold mist", 172, 196),
 ("22 ivory out", 197, 202), ("23 halftone smoke to infinity", 203, 242), ("EC end card", 243, 290),
 ("24 strobe loop", 291, 296),
]
# integrity: contiguous, 296 frames
assert SHOTS[0][1] == 1 and SHOTS[-1][2] == 296
for a, b in zip(SHOTS, SHOTS[1:]): assert b[1] == a[2] + 1, (a, b)

# ---------- scene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, 296
sc.render.fps = 24
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 50
sc.render.engine = "CYCLES"; sc.cycles.samples = 4; sc.cycles.use_denoising = False
sc.cycles.max_bounces = 0; sc.view_settings.view_transform = "Standard"
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT + "/frames/"
w = bpy.data.worlds.new("W"); sc.world = w; w.color = (0, 0, 0)

# flat emission material driven by object colour
mat = bpy.data.materials.new("flat"); mat.use_nodes = True
nt = mat.node_tree; nt.nodes.clear()
oi = nt.nodes.new("ShaderNodeObjectInfo"); em = nt.nodes.new("ShaderNodeEmission"); mo = nt.nodes.new("ShaderNodeOutputMaterial")
nt.links.new(oi.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs[0], mo.inputs[0])

ALL = []
def obj(kind, name, loc=(0,0,0), scale=(1,1,1), rot=(0,0,0), col=GREY, **kw):
    getattr(bpy.ops.mesh, "primitive_%s_add" % kind)(location=loc, rotation=rot, **kw)
    o = bpy.context.object; o.name = name; o.scale = scale; o.color = col
    o.data.materials.append(mat); ALL.append(o); return o

def show(o, frames):
    """o visible only on frames (set of ints)."""
    for f in range(0, 298):
        o.hide_render = f not in frames
        o.keyframe_insert("hide_render", frame=f)
def rng(a, b): return set(range(a, b + 1))
def key(o, path, f, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=f)
def colkey(o, f, c): o.color = c; o.keyframe_insert("color", frame=f)

# camera, backdrop parented to camera
bpy.ops.object.camera_add(location=(0, -12, 0), rotation=(math.radians(90), 0, 0))
cam = bpy.context.object; sc.camera = cam; cam.data.lens = 50; cam.data.sensor_width = 36
bpy.ops.mesh.primitive_plane_add(size=1)
bd = bpy.context.object; bd.name = "backdrop"; bd.data.materials.append(mat)
bd.parent = cam; bd.location = (0, 0, -40); bd.scale = (60, 60, 1)

# backdrop colour per frame
BG = {}
def bg(a, b, c):
    for f in range(a, b + 1): BG[f] = c
bg(1, 16, OBS)
for i, f in enumerate(range(17, 36)): BG[f] = IVO if ((f - 17) // 2) % 2 == 0 else OBS   # on twos
bg(36, 38, OBS)
for f, c in zip(range(39, 53), [OBS]*4 + [IVO]*3 + [OBS]*3 + [ORNG]*4): BG[f] = c
bg(53, 53, OBS)
# B3 treatment flicker: negative, blue, yellow 7f hold, red, halftone, white, black, halftone, orange
fl = [IVO]*2 + [lin("1B3FA8")]*2 + [lin("E8C21A")]*7 + [RED]*2 + [GREY]*2 + [WHITE]*2 + [BLACK]*1 + [GREY]*2 + [ORNG]*3
for f, c in zip(range(54, 77), fl): BG[f] = c
bg(77, 84, IVO); bg(85, 90, PLUM); bg(91, 102, IVO); bg(103, 114, OBS); bg(115, 115, WHITE)
bg(116, 151, OBS); bg(152, 155, BLACK); bg(156, 171, OBS)
for f in range(172, 197): t = (f - 172) / 24; BG[f] = tuple(GOLD[i]*(1-t)**2 + IVO[i]*(1-(1-t)**2) for i in range(3)) + (1,)
bg(197, 202, IVO); bg(203, 290, OBS)
for f, c in zip(range(291, 297), [WHITE, WHITE, BLACK, BLACK, WHITE, BLACK]): BG[f] = c
for f in range(1, 297): colkey(bd, f, BG[f])

# ---------- camera moves (constant between shots) ----------
def camkey(f, loc, rot=(90, 0, 0), lens=50):
    cam.location = loc; cam.rotation_euler = [math.radians(r) for r in rot]; cam.data.lens = lens
    cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
    cam.data.keyframe_insert("lens", frame=f)
camkey(1, (0, -12, 0))
camkey(7, (0, -12, 0)); camkey(12, (0, -8, 0), (90, 10, 0))          # push-in + 10 deg roll
camkey(13, (0, -12, 0)); camkey(16, (0, -12, 0)); camkey(16.5, (6, -12, 0), (90, 0, -25))  # whip
camkey(17, (0, -12, 0)); camkey(116, (0, -12, 0)); camkey(117, (0, -4, 0.8), lens=85)    # macro
camkey(128, (0, -3.2, 0.2), lens=85); camkey(129, (0, -12, 0)); camkey(172, (0, -12, 0))
camkey(196, (0, -10, 0)); camkey(197, (0, -12, 0))

# ---------- set pieces ----------
# 01 ember streak L->R, 02 burst
e = obj("uv_sphere", "ember", col=AMB, radius=0.12); e.scale = (7, 1, 1); show(e, rng(1, 5))
key(e, "location", 1, Vector((-3.5, 0, 0.5))); key(e, "location", 5, Vector((2.0, 0, 0.5)))
for i in range(10):
    s = obj("cylinder", "burst%d" % i, rot=(0, math.radians(i * 18), 0), col=AMB, radius=0.04, depth=5)
    show(s, {6})
# 03 + 21 profile: head sphere, nose cone, halo disc
def head(name, loc=(0,0,0), sc_=1.0, col=BLACK):
    h = obj("uv_sphere", name + "_h", loc=loc, col=col, radius=1.2 * sc_)
    n = obj("cone", name + "_n", loc=(loc[0] + 1.25 * sc_, loc[1], loc[2] - 0.1 * sc_), rot=(0, math.radians(90), 0), col=col, radius1=0.25 * sc_, depth=0.5 * sc_)
    nk = obj("cylinder", name + "_neck", loc=(loc[0] - 0.2 * sc_, loc[1], loc[2] - 1.6 * sc_), col=col, radius=0.5 * sc_, depth=1.4 * sc_)
    return [h, n, nk]
halo = obj("cylinder", "halo", loc=(0, 3, 0), rot=(math.radians(90), 0, 0), col=AMB, radius=2.4, depth=0.01)
show(halo, rng(7, 12))
for o in head("prof"): show(o, rng(7, 12))
smoke3 = obj("cube", "oud_smoke_3", loc=(2.2, -0.5, -0.3), scale=(1.2, 0.02, 0.08), col=GREY); show(smoke3, rng(7, 12))
key(smoke3, "location", 7, Vector((3, -0.5, -0.4))); key(smoke3, "location", 12, Vector((1.4, -0.5, -0.1)))
# 04 3x3 x-ray heads collapse to CT disc
for i, (x, z) in enumerate([(x, z) for z in (2.6, 0, -2.6) for x in (-2, 0, 2)]):
    hs = obj("uv_sphere", "xr%d" % i, loc=(x, 0, z), col=PALE, radius=0.75)
    show(hs, {13, 14}); key(hs, "location", 13, Vector((x, 0, z))); key(hs, "location", 14, Vector((x * .4, 0, z * .4)))
ct = obj("cylinder", "ct_disc", rot=(math.radians(90), 0, 0), col=PALE, radius=1.6, depth=0.01); show(ct, {15})
for i in range(4):
    v = obj("cube", "vein%d" % i, loc=(0, -0.05, 0), rot=(0, math.radians(i * 45), 0), scale=(1.4, .01, .04), col=lin("3A1C08")); show(v, {15})
# 05 whip: streak bar
wh = obj("cube", "whip_bar", scale=(8, .01, .05), col=GREY); show(wh, {16})
# B1 agarwood evolution: 5 stages, photo on ivory / radiograph on obsidian, on twos, drifting right
stages = [("sapling", 0.08, 1.2), ("tree", 0.3, 3.2), ("wounded", 0.6, 2.6), ("heartwood", 0.7, 1.6), ("chip", 0.35, 0.5)]
f0 = 17
for i, (nm, r, h) in enumerate(stages):
    frames = rng(f0 + i * 4, min(f0 + i * 4 + 3, 35))
    t = obj("cylinder", "B1_" + nm, col=lin("5A3A22"), radius=r, depth=h)
    resin = obj("cube", "B1_resin_" + nm, loc=(0, -r - .02, 0), scale=(r * .9, .01, h * .12 * (i + 1)), col=lin("2A1206"))
    for o in (t, resin):
        show(o, frames)
        for f in frames:
            dark = BG.get(f) == OBS
            o.color = PALE if (dark and o is t) else (AMB if dark else o.color); o.keyframe_insert("color", frame=f)
            o.location.x = -2.5 + (f - 17) * 0.45; o.keyframe_insert("location", frame=f)
# 07 + 09 smears
for i in range(5):
    sm = obj("cube", "smear%d" % i, loc=(0, 0, -1 + i * .5), scale=(5, .01, .03), col=GREY); show(sm, rng(36, 38) | {53})
# B2 nomad pictogram, cloak + smoke trail, jump cuts
nb = obj("cone", "nomad_cloak", col=GREY, radius1=0.7, depth=2.4); nh = obj("uv_sphere", "nomad_head", loc=(0, 0, 1.45), col=GREY, radius=0.35)
tr = obj("cube", "nomad_trail", loc=(-1.6, 0, 0), scale=(1.4, .01, .15), col=GREY)
for o, dz in ((nb, 0), (nh, 1.45), (tr, -0.3)):
    show(o, rng(39, 52))
    for k, f in enumerate(range(39, 53)):
        o.location = Vector(((-3 + (k // 2) * 1.0) + (-1.6 if o is tr else 0), 0, dz)); o.keyframe_insert("location", frame=f)
        o.color = BLACK if BG[f] in (IVO, ORNG) else IVO; o.keyframe_insert("color", frame=f)
# B3 horizon + anamorphic flare
hz = obj("cube", "horizon", loc=(0, 0, -1.5), scale=(10, .01, .02), col=GREY); show(hz, rng(54, 76))
fl_ = obj("cube", "flare", loc=(0, -.1, -1.4), scale=(6, .01, .08), col=WHITE); show(fl_, rng(54, 76))
sun = obj("uv_sphere", "sun", loc=(0, .2, -1.5), col=WHITE, radius=0.4); show(sun, rng(54, 76))
key(sun, "location", 54, Vector((0, .2, -1.9))); key(sun, "location", 76, Vector((0, .2, -1.3)))
# 11 saffron crocus opening, three stigmas
for i in range(6):
    p = obj("cone", "crocus_p%d" % i, col=VIOLET, radius1=0.35, depth=1.6); show(p, rng(77, 84))
    for f in (77, 84):
        a = math.radians(i * 60); spread = 0.05 if f == 77 else 0.9
        p.rotation_euler = (math.sin(a) * spread, math.cos(a) * spread, 0); p.keyframe_insert("rotation_euler", frame=f)
for i in range(3):
    st = obj("cylinder", "stigma%d" % i, loc=((i - 1) * .12, -.4, .4), col=RED, radius=.03, depth=1.2); show(st, rng(81, 84))
# 12 rose bloom on plum (posterised in grade)
for i in range(8):
    rp = obj("uv_sphere", "rose_p%d" % i, col=CRIMSON, radius=0.5); show(rp, rng(85, 90))
    a = math.radians(i * 45)
    key(rp, "location", 85, Vector((math.cos(a) * .2, 0, math.sin(a) * .2))); key(rp, "location", 90, Vector((math.cos(a) * .7, 0, math.sin(a) * .7)))
# B4 same-size circle match cuts, 2f each, cap 4f
for i, (nm, c, fr) in enumerate([("crocus", VIOLET, (91, 92)), ("rose", CRIMSON, (93, 94)), ("benzoin", BENZ, (95, 96)),
                                 ("oud_bead", lin("140C08"), (97, 98)), ("cap_top_FLOW", BLACK, (99, 102))]):
    d = obj("cylinder", "B4_" + nm, rot=(math.radians(90), 0, 0), col=c, radius=1.0, depth=.01); show(d, rng(*fr))
    if nm.startswith("cap"):
        hl = obj("uv_sphere", "B4_cap_glint", loc=(-.35, -.05, .35), col=GREY, radius=.15); show(hl, rng(*fr))
# bottle proxy (stand-in for FLOW plate only): 3.5in tall, h/w 2.0, cap/body 0.62
def bottle(name, col=GREY, capcol=BLACK):
    H = 3.0; W = H / 2.0
    body = obj("cylinder", name + "_body", loc=(0, 0, -.5), col=col, radius=W / 2, depth=H * 0.7)
    collar = obj("cylinder", name + "_collar", loc=(0, 0, H * .35 - .5 + .08), col=GOLD, radius=W * .14, depth=.18)
    cap = obj("uv_sphere", name + "_cap", loc=(0, 0, H * .35 - .5 + .45), col=capcol, radius=W * 0.62 / 2)
    label = obj("cube", name + "_label", loc=(0, -W / 2 - .01, -.5), scale=(W * .32, .005, H * .2), col=BLACK)
    return dict(body=body, collar=collar, cap=cap, label=label)
b14 = bottle("rad", col=PALE, capcol=PALE)
amb14 = obj("cylinder", "rad_amber", loc=(0, -.02, -1.55), col=AMB, radius=.72, depth=.05)
for o in list(b14.values()) + [amb14]: show(o, rng(103, 114))
for g, c in (("oud", lin("3A1C08")), ("rose", CRIMSON), ("saffron", RED), ("benzoin", BENZ)):
    gh = obj("uv_sphere", "ghost_" + g, loc=(0, -.8, -.5 + 0.3 * ["oud", "rose", "saffron", "benzoin"].index(g) - .4), col=c, radius=.12)
    show(gh, rng(103, 114))
amb14.scale = (1, 1, 1); amb14.keyframe_insert("scale", frame=103); amb14.scale = (1, 1, 40); amb14.keyframe_insert("scale", frame=114)
b16 = bottle("mac", col=lin("2A2830")); amb16 = obj("cylinder", "mac_amber", loc=(0, -.02, -1.55), col=AMB, radius=.74, depth=.05)
for o in list(b16.values()) + [amb16]: show(o, rng(116, 128))
amb16.scale = (1, 1, 1); amb16.keyframe_insert("scale", frame=116); amb16.scale = (1, 1, 40); amb16.keyframe_insert("scale", frame=128)
b17 = bottle("hero")
rig = bpy.data.objects.new("hero_rig", None); bpy.context.collection.objects.link(rig)
for o in b17.values(): o.parent = rig; show(o, rng(129, 151) | rng(255, 290))
rig.rotation_euler = (0, 0, math.radians(-7.5)); rig.keyframe_insert("rotation_euler", frame=129)
rig.rotation_euler = (0, 0, math.radians(7.5)); rig.keyframe_insert("rotation_euler", frame=144)
cz = b17["cap"].location.z
key(b17["cap"], "location", 129, Vector((0, 0, cz + .5))); key(b17["cap"], "location", 140, Vector((0, 0, cz + .5)))
key(b17["cap"], "location", 144, Vector((0, 0, cz)))
# 18 fingertip press + bead
fing = obj("cylinder", "fingertip", col=lin("C9A07E"), radius=.25, depth=1.6); show(fing, rng(145, 151))
key(fing, "location", 145, Vector((0, 0, 2.6))); key(fing, "location", 147, Vector((0, 0, 2.0))); key(fing, "location", 151, Vector((0, 0, 2.6)))
bead = obj("uv_sphere", "bead", loc=(.45, -.2, 1.0), col=WHITE, radius=.05); show(bead, rng(148, 151))
# 20 nebula: point explodes
neb = obj("uv_sphere", "nebula", col=AMB, radius=1); show(neb, rng(156, 171))
key(neb, "scale", 156, Vector((.02, .02, .02))); key(neb, "scale", 159, Vector((.4, .4, .4))); key(neb, "scale", 171, Vector((3.2, 3.2, 1.6)))
neb2 = obj("torus", "nebula_ring", rot=(math.radians(70), 0, math.radians(30)), col=PLUM, major_radius=2, minor_radius=.08); show(neb2, rng(160, 171))
# 21 profile again inside gold mist above planet
for o in head("prof21", loc=(0, 0, .6), sc_=.8, col=OBS): show(o, rng(172, 196))
pl = obj("uv_sphere", "planet", loc=(0, 4, -6), col=lin("6B3A12"), radius=4.5); show(pl, rng(172, 196))
# 23 two figures drawn together -> infinity
fa = obj("cone", "fig_a", col=GREY, radius1=.5, depth=2.2); fb = obj("cone", "fig_b", col=GREY, radius1=.5, depth=2.2)
for o, x0 in ((fa, -2.2), (fb, 2.2)):
    show(o, rng(203, 226)); key(o, "location", 203, Vector((x0, 0, 0))); key(o, "location", 226, Vector((x0 * .15, 0, 0)))
for x in (-.9, .9):
    ring = obj("torus", "inf_%s" % ("L" if x < 0 else "R"), loc=(x, 0, 0), rot=(math.radians(90), 0, 0), col=GREY, major_radius=.85, minor_radius=.07)
    show(ring, rng(227, 242))
# EC text (placeholder face; final uses Cinzel + Glacial Indifference Bold)
def txt(s, z, size, col):
    bpy.ops.object.text_add(location=(0, -1.2, z), rotation=(math.radians(90), 0, 0)); t = bpy.context.object
    t.data.body = s; t.data.align_x = "CENTER"; t.data.size = size; t.color = col; t.data.materials.append(mat); show(t, rng(255, 290)); return t
txt("NOMADE", 3.0, .9, GOLD); txt("$49", 2.2, .5, WHITE); txt("35% OIL · 10+ HRS", -2.55, .2, WHITE)
txt("INSPIRED BY LOUIS VUITTON OMBRÉ NOMADE", -2.95, .14, GREY); txt("wearvelario.com", -3.4, .24, GOLD)
ecsmoke = obj("uv_sphere", "ec_smoke", col=lin("3A3438"), radius=2.5); show(ecsmoke, rng(243, 254))
key(ecsmoke, "scale", 243, Vector((1, .1, 1.4))); key(ecsmoke, "scale", 254, Vector((.01, .01, .01)))
glint = obj("uv_sphere", "loop_glint", loc=(.3, -.6, 1.4), col=WHITE, radius=.18); glint.scale=(4,4,4); show(glint, {295})

# constant interpolation everywhere except continuous moves
for o in bpy.data.objects:
    ad = o.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = "CONSTANT" if fc.data_path in ("hide_render", "color") else "LINEAR"
if cam.data.animation_data:
    for fc in cam.data.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = "LINEAR"

json.dump([dict(name=n, start=a, end=b, frames=b - a + 1) for n, a, b in SHOTS], open(OUT + "/shots.json", "w"), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=OUT + "/nomade_previs.blend")
bpy.ops.render.render(animation=True)
