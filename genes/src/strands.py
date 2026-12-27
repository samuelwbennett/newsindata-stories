"""Renders every strand to scale, seen straight from above so no length is distorted.
1 unit = 1,000 letters = one full twist; 1 rung = 100 letters. Usage, in a Python with bpy: python strands.py 96 64 out/strands.png, then python compose.py"""
import sys; PPU, SPP0, OUTF = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; sys.argv = ["model.py", "none", "64", "8"]
exec(open('model.py').read().split("if piece == 'gene':")[0])
from data import T, CDS, SENT
ROW, XR = 1.095, (0, 9.4); n = len(T); HT = n * ROW + .1
GREY, GREYP = mat('grey', '#7f948a', .34, 0, .3), mat('greyp', '#cfd9d4', .4)
R, RB, RR, Z = .285, .068, .031, .385
def strand(x0, x1, y, m, p, rungs):
    k = max(2, int((x1 - x0) * 40)); path = [(x0 + (x1 - x0) * i / k, y, Z) for i in range(k + 1)]
    helix(path, R, 1.0, RB, RR, 0, None, phase=.35 + 2 * math.pi * (x0 % 1), groove=.42, m1=m, m2=m)
    for x in (min(max(q, x0), x1) for q in rungs):                         # one rung for every 100 letters
        a, b = (Vector((x, y + R * math.cos(q), Z + R * math.sin(q))) for q in (2 * math.pi * (x + g) + .35 + math.pi / 4 for g in (0, .42))); tube([a, b], RR, p)
seen = set()
for i, (drug, g, *_rest) in enumerate(T):
    y = -(i + .5) * ROW; new = g not in seen; seen.add(g); m, p = (GENE, PALE) if new else (GREY, GREYP); full, sent = CDS[g] / 1000, SENT[g] / 1000
    marks = [(k + .5) / 10 for k in range(round(sent * 10))]; cut = 2.4
    if g == 'OTOF': strand(RB, cut - .115, y, m, p, [q for q in marks if q < cut]); strand(cut + .115, full - RB, y, m, p, [q for q in marks if q > cut])
    else: strand(RB, sent - RB, y, m, p, marks)
    print('rungs', g, len(marks))
S.render.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.samples = SPP0; c.use_adaptive_sampling = True; c.adaptive_threshold = .015; c.use_denoising = True; c.max_bounces = 6; c.transparent_max_bounces = 16; c.diffuse_bounces = 3
S.render.film_transparent = True; S.view_settings.view_transform = 'Standard'; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'
W = XR[1] - XR[0]; S.render.resolution_x, S.render.resolution_y = round(W * PPU), round(HT * PPU)
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.95, 1, .97, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .80
cx, cy = (XR[0] + XR[1]) / 2, -HT / 2 + .05
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 2.0; sun.angle = math.radians(30); so = link(bpy.data.objects.new('sun', sun)); so.rotation_euler = (Vector((0, 0, 0)) - Vector((-.6, .85, 1.9))).to_track_quat('-Z', 'Y').to_euler()
cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = max(W, HT); co = link(bpy.data.objects.new('c', cam)); co.location = (cx, cy, 20); S.camera = co
S.render.filepath = __import__('os').path.abspath(OUTF); bpy.ops.render.render(write_still=True); print("saved", OUTF, S.render.resolution_x, S.render.resolution_y)
