"""Shapes for the animation: strands, rungs, balls and the living skins, built in numpy."""
import numpy as np
def nrm(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def ico_sphere(sub):
    g = (1 + 5 ** .5) / 2; V = [tuple(nrm(np.array(p, float))) for p in [(-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1)]]
    F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    for _ in range(sub):
        mid = {}; G = []
        def m(a, b):
            k = (min(a, b), max(a, b))
            if k not in mid: V.append(tuple(nrm(np.array(V[a]) + np.array(V[b])))); mid[k] = len(V) - 1
            return mid[k]
        for a, b, c in F: x, y, z = m(a, b), m(b, c), m(c, a); G += [(a, x, z), (b, y, x), (c, z, y), (x, y, z)]
        F = G
    return np.array(V, np.float32), np.array(F, np.int32)
S2, S3 = ico_sphere(2), ico_sphere(3)
class Mesh:
    """Triangles collected from many small parts, each with a material number."""
    def __init__(s): s.P, s.N, s.T, s.M, s.n = [], [], [], [], 0
    def add(s, P, N, T, mat): s.P.append(np.asarray(P, np.float32)); s.N.append(np.asarray(N, np.float32)); s.T.append(np.asarray(T, np.int32) + s.n); s.M.append(np.full(len(T), mat, np.uint8) if np.isscalar(mat) else mat); s.n += len(P); return s
    def join(s, o, A=None, t=(0, 0, 0), k=1.):                                # add another mesh, turned by A, scaled by k, moved by t
        if o.n == 0: return s
        P, N, T, M = o.arrays(); A = np.eye(3) if A is None else A; return s.add((P * k) @ A.T + np.asarray(t), N @ A.T, T, M)
    def arrays(s): return np.concatenate(s.P), np.concatenate(s.N), np.concatenate(s.T), np.concatenate(s.M)
def tube(m, pts, ref, r, mat, sides=16, caps=True):
    """A round tube along pts. ref gives, for each point, any direction roughly across the tube."""
    pts = np.asarray(pts, float); r = np.broadcast_to(np.asarray(r, float), (len(pts),)); t = nrm(np.gradient(pts, axis=0)); b = nrm(np.cross(t, ref)); n = np.cross(b, t); a = np.linspace(0, 2 * np.pi, sides, endpoint=False); d = n[:, None] * np.cos(a)[None, :, None] + b[:, None] * np.sin(a)[None, :, None]
    k = len(pts); P = pts[:, None] + d * r[:, None, None]; i = np.arange(k - 1)[:, None] * sides; j = np.arange(sides)[None]; j2 = (j + 1) % sides; q = np.stack([i + j, i + j2, i + sides + j2, i + sides + j], -1).reshape(-1, 4); m.add(P.reshape(-1, 3), d.reshape(-1, 3), np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]]), mat)
    if caps: balls(m, pts[[0, -1]], r[[0, -1]], mat)
def rods(m, A, B, r, mat, sides=10):
    A, B = np.asarray(A, float), np.asarray(B, float); r = np.broadcast_to(np.asarray(r, float), (len(A),))
    if len(A) == 0: return
    t = nrm(B - A); h = np.where(np.abs(t[:, [1]]) < .9, [[0, 1., 0]], [[1., 0, 0]]); b = nrm(np.cross(t, h)); n = np.cross(b, t); a = np.linspace(0, 2 * np.pi, sides, endpoint=False); d = n[:, None] * np.cos(a)[None, :, None] + b[:, None] * np.sin(a)[None, :, None]; R = r[:, None, None]
    P = np.concatenate([A[:, None] + d * R, B[:, None] + d * R], 1); N = np.concatenate([d, d], 1); c = np.concatenate([A[:, None] + d * R, B[:, None] + d * R], 1); j = np.arange(sides); j2 = (j + 1) % sides; q = np.concatenate([np.stack([j, j2, sides + j2], -1), np.stack([j, sides + j2, sides + j], -1)])
    k = len(A); T = (q[None] + np.arange(k)[:, None, None] * 2 * sides).reshape(-1, 3); m.add(P.reshape(-1, 3), N.reshape(-1, 3), T, mat)
    fan = np.stack([np.zeros(sides - 2, int), np.arange(1, sides - 1), np.arange(2, sides)], -1)                      # flat ends
    for e, sg in ((0, -1), (1, 1)): T2 = (fan[None] + np.arange(k)[:, None, None] * sides).reshape(-1, 3); m.add(c[:, e * sides:(e + 1) * sides].reshape(-1, 3), np.repeat(t * sg, sides, 0), T2, mat)
def balls(m, C, r, mat, S=S2):
    C = np.asarray(C, float); r = np.broadcast_to(np.asarray(r, float), (len(C),)); V, F = S; m.add((C[:, None] + V[None] * r[:, None, None]).reshape(-1, 3), np.tile(V, (len(C), 1)), (F[None] + np.arange(len(C))[:, None, None] * len(V)).reshape(-1, 3), mat)
def rot(ax, a):
    ax = nrm(np.asarray(ax, float)); c, s = np.cos(a), np.sin(a); x, y, z = ax; return np.array([[c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s], [y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s], [z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)]])
def euler(x, y, z): return rot((0, 0, 1), np.radians(z)) @ rot((0, 1, 0), np.radians(y)) @ rot((1, 0, 0), np.radians(x))
