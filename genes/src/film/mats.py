"""Blender renders each material once on a ball, under the same lights as the diagram, and exports the virus shell and protein shapes."""
import sys; sys.argv = ['mats.py', 'x', '320', '160']
exec(open('/home/claude/work/genefilm/parts.py').read())
import numpy as np, time
def solid(name, col, rough, glow, spec=.5):
    m = mat(name, col, rough, 0, 0, spec); b = m.node_tree.nodes['Principled BSDF'].inputs; b['Emission Color'].default_value = lin(col); b['Emission Strength'].default_value = glow; return m
M = dict(gene=GENE, pale=PALE, shell=SHELL, shellin=SHELLIN, knob=KNOB, protein=PROT, greyb=GREYB, greyr=GREYR,
         skinG=solid('a', '#a3b3ab', .32, .05), nucG=solid('b', '#84958d', .32, .06), skinV=solid('c', '#86cfae', .25, .12), nucV=solid('d', '#45b087', .28, .20))
# shapes first
dg = lambda: bpy.context.evaluated_depsgraph_get(); out = {}
def grab(o):
    ev = o.evaluated_get(dg()); me = bpy.data.meshes.new_from_object(ev); me.calc_loop_triangles(); V = np.array([v.co for v in me.vertices], np.float32); L = np.array([l.vertex_index for l in me.loops]); CN = np.array([c.vector for c in me.corner_normals], np.float32)
    T = np.array([t.loops for t in me.loop_triangles]); return V[L[T]].reshape(-1, 3), CN[T].reshape(-1, 3)
o = virus(1., True, None, (0, -1, .1), .35); bpy.context.view_layer.update(); out['shellP'], out['shellN'] = grab(o)
v, f = ico(1.); q = v[0].normalized().rotation_difference(Vector((0, -1, .1)).normalized()); q = Quaternion(Vector((0, -1, .1)).normalized(), .35) @ q; out['corners'] = np.array([q @ p for p in v], np.float32)[1:]
for k in range(1, 7):
    b = blob((0, 0, 0), .26, PROT, None, k + 20); bpy.context.view_layer.update(); out[f'blob{k}P'], out[f'blob{k}N'] = grab(b); bpy.data.objects.remove(b)
print({k: a.shape for k, a in out.items()}); np.savez('shapes.npz', **out)
for ob in list(S.collection.objects): bpy.data.objects.remove(ob)
b = ball((0, 0, 0), 1, GENE, None, 160); stage(4.5, None); S.camera.data.lens = 110 * 4.5 / 2.16; S.render.image_settings.color_mode = 'RGB'; S.render.use_persistent_data = True
for n, m in M.items():
    a = time.time(); b.data.materials[0] = m; S.render.filepath = f'/home/claude/work/genefilm/cap-{n}.png'; bpy.ops.render.render(write_still=True); print('CAP', n, round(time.time() - a, 1), flush=True)
