"""3D models for the gene therapy diagram. Usage, in a Python with bpy: python model.py <gene|virus|cell> <pixels> <samples> [out]"""
import bpy, sys, math, random
from mathutils import Vector, Matrix, Quaternion, noise
import numpy as np
piece, PX, SPP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); OUT = sys.argv[4] if len(sys.argv) > 4 else f'out/{piece}.png'
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene

def lin(h): 
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [1]
def mat(name, col, rough=.38, sss=0., coat=.0, spec=.45):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = lin(col); I['Roughness'].default_value = rough; I['Specular IOR Level'].default_value = spec; I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .18
    if sss: I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (.25, .32, .28); I['Subsurface Scale'].default_value = .35
    return m
def film(name, col, lo, hi, power=2.2, rough=.22, glow=0.):
    """A thin skin: nearly clear where you look straight through it, denser toward the edge."""
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; N = t.nodes; L = t.links; b = N['Principled BSDF']; o = N['Material Output']
    b.inputs['Base Color'].default_value = lin(col); b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = .5
    if glow: b.inputs['Emission Color'].default_value = lin(col); b.inputs['Emission Strength'].default_value = glow
    tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); lw = N.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5
    p = N.new('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = power; r = N.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = lo; r.inputs['To Max'].default_value = hi
    L.new(lw.outputs['Facing'], p.inputs[0]); L.new(p.outputs[0], r.inputs['Value']); L.new(r.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(b.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs['Surface'])
    return m
GENE, PALE = mat('gene', '#007a55', .3, .0, .3), mat('pale', '#a9dcc7', .35, .15, .2)
SHELL, SHELLIN, KNOB = mat('shell', '#c6d5ce', .42, .12, .1), mat('shellin', '#b4c4bc', .5), mat('knob', '#93a89e', .4, .1, .1)
PROT = mat('protein', '#38b487', .3, .2, .3)

def link(o, parent=None):
    if o.name not in S.collection.objects: S.collection.objects.link(o)
    if parent: o.parent = parent
    return o
def tube(pts, r, m, parent=None, cyclic=False):
    c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 8; c.use_fill_caps = True; s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_cyclic_u = cyclic; s.use_smooth = True; o = link(bpy.data.objects.new('t', c), parent); c.materials.append(m)
    return o
def ball(p, r, m, parent=None, seg=48):
    me = bpy.data.meshes.new('b'); import bmesh; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r); bm.to_mesh(me); bm.free()
    for f in me.polygons: f.use_smooth = True
    me.materials.append(m); o = link(bpy.data.objects.new('b', me), parent); o.location = p
    return o
def empty(loc=(0, 0, 0), rot=(0, 0, 0), sc=1):
    e = bpy.data.objects.new('e', None); link(e); e.location = loc; e.rotation_euler = rot; e.scale = (sc,) * 3
    return e

def helix(path, R, pitch, rb, rr, per=7, parent=None, phase=0., groove=.42, m1=None, m2=None, mr1=None, mr2=None):
    """A double helix wound around any smooth path (list of points)."""
    P = [Vector(p) for p in path]; d = [0.]
    for a, b in zip(P, P[1:]): d.append(d[-1] + (b - a).length)
    T = [((P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized()) for i in range(len(P))]
    n = T[0].orthogonal().normalized(); F = []
    for i, t in enumerate(T):
        if i: n = (T[i - 1].rotation_difference(t) @ n); n = (n - t * n.dot(t)).normalized()
        F.append((n.copy(), t.cross(n)))
    def at(s, ph):
        i = max(0, min(len(d) - 2, int(np.searchsorted(d, s) - 1))); u = (s - d[i]) / max(1e-9, d[i + 1] - d[i]); a = 2 * math.pi * (s / pitch + ph) + phase
        c = P[i].lerp(P[i + 1], u); e1 = F[i][0].lerp(F[i + 1][0], u); e2 = F[i][1].lerp(F[i + 1][1], u)
        return c + (e1 * math.cos(a) + e2 * math.sin(a)) * R
    k = int(d[-1] / pitch * 64); ss = [d[-1] * i / k for i in range(k + 1)]; m1 = m1 or GENE; m2 = m2 or GENE
    for ph, m in ((0, m1), (groove, m2)):
        pts = [at(s, ph) for s in ss]; tube(pts, rb, m, parent)
        for q in (pts[0], pts[-1]): ball(q, rb, m, parent, 24)
    q = int(d[-1] / pitch * per)
    for i in range(q):
        s = d[-1] * (i + .5) / q; a, b = at(s, 0), at(s, groove); c = a.lerp(b, .5); tube([a, c], rr, mr1 or PALE, parent); tube([c, b], rr, mr2 or PALE, parent)

def ico(r):
    g = (1 + 5 ** .5) / 2; v = [Vector(p).normalized() * r for p in [(-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1)]]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    return v, f
def virus(r=1., opened=True, parent=None, face=(0, -1, .12), spin=0., shell=None):
    v, f = ico(r); q = v[0].normalized().rotation_difference(Vector(face).normalized()); q = Quaternion(Vector(face).normalized(), spin) @ q; v = [q @ p for p in v]
    keep = [t for t in f if not (opened and 0 in t)]; use = sorted({i for t in keep for i in t}); ix = {a: i for i, a in enumerate(use)}
    me = bpy.data.meshes.new('shell'); me.from_pydata([v[a] for a in use], [], [tuple(ix[a] for a in t) for t in keep]); me.update(); o = link(bpy.data.objects.new('shell', me), parent); me.materials.append(shell or SHELL)
    if opened: s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .17 * r; s.offset = -1
    b = o.modifiers.new('b', 'BEVEL'); b.width = .075 * r; b.segments = 6; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(20)
    for p in me.polygons: p.use_smooth = True
    w = o.modifiers.new('w', 'WEIGHTED_NORMAL'); w.keep_sharp = True
    for i, p in enumerate(v):
        if opened and i == 0: continue
        n = p.normalized(); tube([n * r * .93, n * r * 1.2], .05 * r, KNOB, parent); ball(n * r * 1.24, .105 * r, KNOB, parent, 32)
    return o

def stage(size, floor=None, elev=9, look=(0, 0, 0), shadow=.75):
    S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .012; c.use_denoising = True
    try: c.denoiser = 'OPENIMAGEDENOISE'
    except Exception as e: print('denoiser', e)
    c.max_bounces = 10; c.transparent_max_bounces = 24; c.transmission_bounces = 8; c.diffuse_bounces = 5; S.render.film_transparent = False; S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'
    S.render.resolution_x = S.render.resolution_y = PX; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.image_settings.color_depth = '16'
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.93, 1, .97, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .62
    N, L = w.node_tree.nodes, w.node_tree.links; wb = N.new('ShaderNodeBackground'); wb.inputs[0].default_value = (1, 1, 1, 1); lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixShader')
    L.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); L.new(N['Background'].outputs[0], mx.inputs[1]); L.new(wb.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N['World Output'].inputs['Surface'])
    def area(p, sz, e, col=(1, 1, 1)):
        l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = sz; l.color = col; o = link(bpy.data.objects.new('l', l)); o.location = p; o.rotation_euler = (Vector(look) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    k = size / 4; area((-5 * k, -5 * k, 7.5 * k), 5 * k, 620 * k * k); area((6 * k, -4 * k, 2 * k), 6 * k, 150 * k * k, (.9, 1, .96)); area((1 * k, 6 * k, 5 * k), 4 * k, 260 * k * k)
    cam = bpy.data.cameras.new('c'); cam.type = 'PERSP'; cam.lens = 110; co = link(bpy.data.objects.new('c', cam)); dist = size * 110 / 36 * 1.0; e = math.radians(elev); co.location = Vector(look) + Vector((0, -math.cos(e), math.sin(e))) * dist
    co.rotation_euler = (Vector(look) - co.location).to_track_quat('-Z', 'Y').to_euler(); S.camera = co
    if floor is not None:
        bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, floor)); g = bpy.context.object; g.is_shadow_catcher = True

if piece == 'gene':
    e = empty(rot=(math.radians(-6), math.radians(18), 0)); helix([(0, 0, z) for z in np.linspace(-1.75, 1.75, 90)], .62, 2.15, .15, .075, 6.5, e, phase=.6); stage(4.5, None, look=(0, 0, 0))
if piece == 'virus':
    e = empty(rot=(0, math.radians(8), math.radians(-14))); virus(1.45, True, e, (0, -1, .1), .35)
    th = np.linspace(-.35, 2 * math.pi * 1.28, 200); path = [(.62 * math.cos(t) * (1 - .035 * t), .05 + .11 * t - .3, .62 * math.sin(t) * (1 - .035 * t)) for t in th]
    helix(path, .155, .62, .046, .026, 6.5, e); stage(4.35, None, look=(0, 0, 0))
def blob(p, r, m, parent=None, seed=0):
    """A folded protein: a few soft lumps melted together."""
    rnd = random.Random(seed); mb = bpy.data.metaballs.new('p'); mb.resolution = mb.render_resolution = .035 if r < .3 else .05; mb.threshold = .55; o = link(bpy.data.objects.new(f'p{seed:03d}_', mb), parent); q = Vector((0, 0, 0))
    for k in range(7):
        e = mb.elements.new(); e.co = q * r; e.radius = r * rnd.uniform(.62, .85); d = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized(); q = (q + d * .52); q = q if q.length < .8 else q * .45
    mb.materials.append(m); o.location = p; return o
def skin(r, m, amp, freq, parent=None, loc=(0, 0, 0), seed=0.):
    """A slightly uneven sphere, so the cell looks alive."""
    import bmesh; me = bpy.data.meshes.new('s'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=6, radius=1)
    for v in bm.verts: v.co *= r * (1 + amp * noise.noise(v.co * freq + Vector((seed, seed * 2, 0))))
    bm.to_mesh(me); bm.free()
    for f in me.polygons: f.use_smooth = True
    me.materials.append(m); o = link(bpy.data.objects.new('s', me), parent); o.location = loc; return o
if piece == 'cell':
    SKIN = film('skin', '#86cfae', .055, .78, 2.0, .25, .12); NUC = film('nuc', '#45b087', .13, .80, 1.6, .28, .22)
    skin(1.95, SKIN, .05, 1.1, None, seed=3.); c = Vector((-.42, 0, -.02)); skin(.98, NUC, .05, 1.4, None, c, seed=8.)
    e = empty(c, (math.radians(-6), math.radians(58), 0)); helix([(0, 0, z) for z in np.linspace(-.66, .66, 60)], .235, .82, .062, .032, 6.5, e, phase=.6)
    for k, (x, y, z, r) in enumerate([(.98, -.4, .66, .25), (1.27, -.3, -.12, .27), (.80, -.5, -.86, .24), (.32, -.4, 1.32, .22), (2.12, -.3, .92, .26), (2.42, -.2, .06, .28), (2.08, -.3, -.84, .25)]): blob((x, y, z), r, PROT, None, k + 1)
    v = empty((-2.02, -1.0, .64), (math.radians(8), math.radians(20), math.radians(16)), .36); virus(1.0, False, v, (0, -1, .1), .35, mat('shell2', '#a3b9af', .42, .1, .1))
    stage(5.9, None, look=(.14, 0, 0))
if __import__('os').environ.get('MASK'): S.render.film_transparent = True; S.cycles.use_denoising = False; S.cycles.samples = 12      # quick outline of the piece
S.render.filepath = __import__('os').path.abspath(OUT)
bpy.ops.render.render(write_still=True); print('saved', OUT)
