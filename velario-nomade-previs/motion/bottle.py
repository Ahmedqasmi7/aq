"""Velario NOMADE bottle, Blender 4.0 Cycles. args after --: mode outdir [frame_start frame_end] [samples]
modes: test | hero | macro | ec | xray"""
import bpy, bmesh, math, sys, os
from mathutils import Vector
argv = sys.argv[sys.argv.index('--')+1:]
MODE = argv[0]; OUT = argv[1]
FS = int(argv[2]) if len(argv) > 2 else 1
FE = int(argv[3]) if len(argv) > 3 else 1
SAMP = int(argv[4]) if len(argv) > 4 else 64
D = '/tmp/claude-0/s/242261611449/scratchpad/bottle/'

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = SAMP
sc.cycles.use_denoising = False
sc.cycles.max_bounces = 16; sc.cycles.transmission_bounces = 16; sc.cycles.glossy_bounces = 8
sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
sc.cycles.blur_glossy = 1.0
sc.cycles.sample_clamp_indirect = 3.0; sc.cycles.sample_clamp_direct = 20.0
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920; sc.render.resolution_percentage = int(os.environ.get("PCT","100"))
sc.render.fps = 24
sc.view_settings.view_transform = 'Filmic' if 'Filmic' in [x.identifier for x in bpy.types.ColorManagedViewSettings.bl_rna.properties['view_transform'].enum_items] else 'AgX'
sc.view_settings.look = 'None'
sc.render.film_transparent = False

def mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    return m, m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']

R = 1.0; HB = 2.83; BASE = 0.42
# glass body: cylinder, hollow (outer + inner), bevelled
bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=R, depth=HB, location=(0, 0, HB/2))
body = bpy.context.object; body.name = 'body'
bv = body.modifiers.new('bev', 'BEVEL'); bv.width = 0.06; bv.segments = 6; bv.limit_method = 'ANGLE'
bpy.ops.object.shade_smooth()
# thick base: solid glass puck
bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=R-0.05, depth=BASE, location=(0, 0, BASE/2+0.01))
base = bpy.context.object; base.name = 'base'
b2 = base.modifiers.new('bev', 'BEVEL'); b2.width = 0.04; b2.segments = 4
bpy.ops.object.shade_smooth()
mg, n, l, p = mat('glass')
p.inputs['Transmission Weight' if 'Transmission Weight' in p.inputs else 'Transmission'].default_value = 1.0
p.inputs['Roughness'].default_value = 0.01; p.inputs['IOR'].default_value = 1.5
p.inputs['Base Color'].default_value = (0.98, 0.98, 0.97, 1)
for o in (body, base): o.data.materials.append(mg)
# liquid
LT = HB-0.10
bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=R-0.055, depth=LT-BASE-0.02, location=(0, 0, BASE+0.02+(LT-BASE-0.02)/2))
liq = bpy.context.object; liq.name = 'liquid'
bpy.ops.object.shade_smooth()
ml, n, l, p = mat('amber')
p.inputs['Transmission Weight' if 'Transmission Weight' in p.inputs else 'Transmission'].default_value = 1.0
p.inputs['Roughness'].default_value = 0.0; p.inputs['IOR'].default_value = 1.36
p.inputs['Base Color'].default_value = (1.0, 0.80, 0.45, 1)
va = n.new('ShaderNodeVolumeAbsorption'); va.inputs['Color'].default_value = (1.0, 0.70, 0.30, 1); va.inputs['Density'].default_value = 0.12
l.new(va.outputs[0], n['Material Output'].inputs['Volume'])
liq.data.materials.append(ml)
# label: cylinder arc +-69deg facing -Y, planar UV from front
ANG = math.radians(69); LH = 1.93; LZ = 0.56+LH/2
lr = R+0.004
bm = bmesh.new(); seg = 96; rows = 2
verts = []
for j in range(rows):
    z = LZ-LH/2+LH*j/(rows-1); row = []
    for i in range(seg+1):
        a = -ANG+2*ANG*i/seg
        row.append(bm.verts.new((lr*math.sin(a), -lr*math.cos(a), z)))
    verts.append(row)
for i in range(seg):
    bm.faces.new((verts[0][i], verts[0][i+1], verts[1][i+1], verts[1][i]))
me = bpy.data.meshes.new('label'); bm.to_mesh(me); bm.free()
lab = bpy.data.objects.new('label', me); sc.collection.objects.link(lab)
uvl = me.uv_layers.new()
sx = lr*math.sin(ANG)
for poly in me.polygons:
    for li in poly.loop_indices:
        v = me.vertices[me.loops[li].vertex_index].co
        uvl.data[li].uv = ((v.x+sx)/(2*sx), (v.z-(LZ-LH/2))/LH)
for poly in me.polygons: poly.use_smooth = True
mlb, n, l, p = mat('label')
tx = n.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(D+'label.png'); tx.interpolation = 'Cubic'
l.new(tx.outputs['Color'], p.inputs['Base Color'])
p.inputs['Roughness'].default_value = 0.6
if 'Specular IOR Level' in p.inputs: p.inputs['Specular IOR Level'].default_value = 0.15
# gold foil areas (bright in texture) more metallic
sep = n.new('ShaderNodeSeparateColor'); l.new(tx.outputs['Color'], sep.inputs[0])
mr = n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.25; mr.inputs['From Max'].default_value = 0.6
l.new(sep.outputs[0], mr.inputs['Value']); l.new(mr.outputs[0], p.inputs['Metallic'])
em = n.new('ShaderNodeEmission'); l.new(tx.outputs['Color'], em.inputs['Color']); em.inputs['Strength'].default_value = float(os.environ.get('LEM','0.55'))
ad = n.new('ShaderNodeAddShader'); l.new(p.outputs[0], ad.inputs[0]); l.new(em.outputs[0], ad.inputs[1])
l.new(ad.outputs[0], n['Material Output'].inputs['Surface'])
lab.data.materials.append(mlb)
# collar (gold)
CR = 0.48; CH = 0.21
bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=CR, depth=CH, location=(0, 0, HB+CH/2))
col = bpy.context.object; col.name = 'collar'
c2 = col.modifiers.new('bev', 'BEVEL'); c2.width = 0.02; c2.segments = 3
bpy.ops.object.shade_smooth()
mgd, n, l, p = mat('gold')
p.inputs['Base Color'].default_value = (1.0, 0.78, 0.40, 1); p.inputs['Metallic'].default_value = 1.0; p.inputs['Roughness'].default_value = 0.10
col.data.materials.append(mgd)
# neck (short gold stem under cap)
# cap: black glossy sphere
CAPR = 0.60
bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=CAPR, location=(0, 0, HB+CH+0.44))
cap = bpy.context.object; cap.name = 'cap'
bpy.ops.object.shade_smooth()
mcp, n, l, p = mat('cap')
p.inputs['Base Color'].default_value = (0.002, 0.002, 0.002, 1); p.inputs['Roughness'].default_value = 0.025
cap.data.materials.append(mcp)
# parent all to an empty for turns
bpy.ops.object.empty_add(location=(0, 0, 0)); rig = bpy.context.object; rig.name = 'rig'
for o in (body, base, liq, lab, col, cap): o.parent = rig
capgrp = cap
# floor: black marble (glossy, faint veins)
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, 0)); fl = bpy.context.object
mf, n, l, p = mat('marble')
nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.0; nz.inputs['Detail'].default_value = 12; nz.inputs['Distortion'].default_value = 6
cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = 0.48; cr.color_ramp.elements[0].color = (0.004, 0.004, 0.005, 1)
cr.color_ramp.elements[1].position = 0.52; cr.color_ramp.elements[1].color = (0.03, 0.028, 0.026, 1)
l.new(nz.outputs['Fac'], cr.inputs[0]); l.new(cr.outputs[0], p.inputs['Base Color'])
p.inputs['Roughness'].default_value = 0.05
fl.data.materials.append(mf)
# world: near black warm
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.004, 0.003, 0.003, 1)
# lights: big warm softbox left, cool-neutral strip right rim, back rim, top
def area(name, loc, rot, size, power, color, shape='RECTANGLE', sy=None):
    bpy.ops.object.light_add(type='AREA', location=loc); L = bpy.context.object; L.name = name
    L.data.shape = shape; L.data.size = size; L.data.size_y = sy or size; L.data.energy = power; L.data.color = color
    L.rotation_euler = rot; return L
area('key', (-6.0, -1.2, 3.0), (math.radians(70), 0, math.radians(-80)), 3.0, 1000, (1.0, 0.78, 0.52), sy=4.5)
area('rimR', (3.6, 1.2, 2.2), (math.radians(80), 0, math.radians(110)), 0.5, 500, (1.0, 0.9, 0.78), sy=5)
area('rimL', (-3.2, 2.0, 2.2), (math.radians(80), 0, math.radians(-120)), 0.5, 380, (1.0, 0.75, 0.45), sy=5)
area('back', (0, 3.5, 1.6), (math.radians(-80), 0, 0), 2.5, 260, (1.0, 0.62, 0.25), sy=3)
area('top', (0, -0.5, 6), (0, 0, 0), 2.0, 160, (1.0, 0.9, 0.8))
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 2.6, 1.55)); gc = bpy.context.object; gc.name='glowcard'
gc.scale = (3.4, 3.2, 1); gc.rotation_euler = (math.radians(90), 0, 0)
mgc = bpy.data.materials.new('glow'); mgc.use_nodes = True; nn = mgc.node_tree.nodes; nn.clear()
e2 = nn.new('ShaderNodeEmission'); e2.inputs['Color'].default_value = (1.0, 0.55, 0.18, 1); e2.inputs['Strength'].default_value = float(os.environ.get('GLOW','8'))
oo = nn.new('ShaderNodeOutputMaterial'); mgc.node_tree.links.new(e2.outputs[0], oo.inputs[0]); gc.data.materials.append(mgc)
gc.visible_glossy = False; gc.visible_camera = False
# camera
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 85; cam.data.sensor_width = 36
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.8
tgt = bpy.data.objects.new('tgt', None); sc.collection.objects.link(tgt); tgt.location = (0, 0, 1.75)
tc = cam.constraints.new('TRACK_TO'); tc.target = tgt; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
cam.data.dof.focus_object = tgt

def key(obj, path, f, val, idx=None):
    if idx is None: setattr(obj, path, val); obj.keyframe_insert(path, frame=f)
    else:
        getattr(obj, path)[idx] = val; obj.keyframe_insert(path, index=idx, frame=f)

if MODE == 'ec':
    mf.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.3
    sc.frame_start, sc.frame_end = 1, 48
    cam.location = (0, -25.0, 2.1); key(cam, 'location', 1, Vector((0, -25.0, 2.1))); key(cam, 'location', 48, Vector((0, -23.2, 2.05)))
    tgt.location = (0, 0, 2.0)
    key(rig, 'rotation_euler', 1, math.radians(-6), 2); key(rig, 'rotation_euler', 48, math.radians(2), 2)
elif MODE == 'test':
    # front hero, slow push-in; EC: bottle sits mid frame (type above/below)
    sc.frame_start, sc.frame_end = 1, 36
    cam.location = (0, -16.5, 2.0); key(cam, 'location', 1, Vector((0, -16.5, 2.0)))
    key(cam, 'location', 36, Vector((0, -15.2, 1.95)))
    tgt.location = (0, 0, 1.85)
    key(rig, 'rotation_euler', 1, math.radians(-4), 2); key(rig, 'rotation_euler', 36, math.radians(3), 2)
elif MODE == 'hero':
    # 16f: 15deg turn, cap descends and seats on collar (last 8 frames)
    sc.frame_start, sc.frame_end = 1, 16
    cam.location = (0, -16.0, 2.1); key(cam, 'location', 1, Vector((0.6, -16.0, 2.1))); key(cam, 'location', 16, Vector((-0.3, -15.2, 2.05)))
    tgt.location = (0, 0, 2.15)
    key(rig, 'rotation_euler', 1, math.radians(-15), 2); key(rig, 'rotation_euler', 16, math.radians(0), 2)
    z0 = cap.location.z
    key(cap, 'location', 1, z0+0.6, 2); key(cap, 'location', 8, z0+0.6, 2); key(cap, 'location', 14, z0, 2)
elif MODE == 'macro':
    # 7f: tight macro on gold collar + cap, light glint travels
    sc.frame_start, sc.frame_end = 1, 7
    cam.data.lens = 135; cam.data.dof.aperture_fstop = 2.0
    cam.location = (0.4, -6.5, 3.3); key(cam, 'location', 1, Vector((0.5, -6.6, 3.25))); key(cam, 'location', 7, Vector((0.2, -6.2, 3.3)))
    tgt.location = (0, 0, HB+0.15)
    g = bpy.data.objects['key']; key(g, 'location', 1, Vector((-4.5, -3.5, 3.2))); key(g, 'location', 7, Vector((-1.0, -4.5, 3.6)))
elif MODE == 'xray':
    # 12f radiograph: emission fresnel shells on black, rotating
    sc.frame_start, sc.frame_end = 1, 12
    sc.cycles.samples = 16
    for o in (fl,): o.hide_render = True
    for L in [o for o in bpy.data.objects if o.type == 'LIGHT']: L.hide_render = True
    xm = bpy.data.materials.new('xray'); xm.use_nodes = True; nt = xm.node_tree; nt.nodes.clear()
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.15
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (0.95, 0.88, 0.75, 1)
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
    pw = nt.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.6
    nt.links.new(lw.outputs['Facing'], pw.inputs[0]); nt.links.new(pw.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
    o_ = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(mx.outputs[0], o_.inputs[0])
    for o in (body, base, liq, col, cap): o.data.materials.clear(); o.data.materials.append(xm)
    lab.hide_render = True
    cam.location = (0, -15.5, 1.9); tgt.location = (0, 0, 1.85); cam.data.dof.use_dof = False
    key(rig, 'rotation_euler', 1, math.radians(0), 2); key(rig, 'rotation_euler', 12, math.radians(40), 2)

os.makedirs(OUT, exist_ok=True)
sc.render.image_settings.file_format = 'PNG'
for f in range(FS, FE+1):
    sc.frame_set(f)
    sc.render.filepath = os.path.join(OUT, f'{f:03d}.png')
    bpy.ops.render.render(write_still=True)
    print('RENDERED', f, flush=True)
