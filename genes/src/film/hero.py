"""The 3D scene: a cell, its broken gene, the virus that brings a working copy, and the protein that copy makes."""
import numpy as np, ctypes as ct, cv2, os
from geo import *
D = os.path.dirname(os.path.abspath(__file__)); lib = ct.CDLL(D + '/librast.so'); fp = lambda a: a.ctypes.data_as(ct.c_void_p)
NAMES = ['gene', 'pale', 'shell', 'shellin', 'knob', 'protein', 'greyb', 'greyr', 'skinG', 'nucG', 'skinV', 'nucV']; ID = {n: i for i, n in enumerate(NAMES)}
def cap(n):                                                                   # a ball of the material, filled out past its edge so lookups never hit the background
    im = cv2.imread(f'{D}/cap-{n}.png', cv2.IMREAD_UNCHANGED)[..., 2::-1].astype(np.float32) / 65535; h = im.shape[0]; c = h / 2; R = h / 2.16; y, x = np.mgrid[:h, :h] + .5; dx, dy = (x - c) / R, (y - c) / R; r = np.hypot(dx, dy); k = np.minimum(1, .985 / np.maximum(r, 1e-6))
    o = cv2.remap(im, (c + dx * k * R - .5).astype(np.float32), (c + dy * k * R - .5).astype(np.float32), cv2.INTER_LINEAR); m = int(R); o = o[h // 2 - m:h // 2 + m, h // 2 - m:h // 2 + m]; o = cv2.resize(o, (256, 256), interpolation=cv2.INTER_AREA); return np.where(o <= .04045, o / 12.92, ((o + .055) / 1.055) ** 2.4)
CAPS = np.ascontiguousarray(np.stack([cap(n) * (.74 if n == 'shellin' else 1) for n in NAMES]).astype(np.float32)); C = 256
SH = np.load(D + '/shapes.npz'); S5 = ico_sphere(5)
AX, UP, OUT = np.array([np.sin(np.radians(58)), 0, np.cos(np.radians(58))]), np.array([-np.cos(np.radians(58)), 0, np.sin(np.radians(58))]), np.array([0, -1., 0])
ease = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)); lerp = lambda a, b, u: a + (b - a) * u; seg = lambda t, a, b: ease((t - a) / (b - a))

def dna(m, X, E1, E2, R, turns, phase, rb, rr, per, mb, mr, groove=.42):
    """Two strands and their rungs around the path X (evenly spaced points) with cross directions E1, E2."""
    n = len(X); u = np.linspace(0, 1, n) - .5
    for ph in (0, groove): a = 2 * np.pi * (turns * u + ph) + phase; d = E1 * np.cos(a)[:, None] + E2 * np.sin(a)[:, None]; tube(m, X + d * R, d, rb, mb)
    J = int(turns * per / 2) + 1; s = np.arange(-J, J + 1) / (per * turns); s = s[np.abs(s) < .492]; f = np.clip((.5 - np.abs(s)) * turns * per / .55, 0, 1); at = lambda A: np.stack([np.interp(s + .5, u + .5, A[:, k]) for k in range(3)], -1); XX, e1, e2 = at(X), at(E1), at(E2)
    p = [XX + (e1 * np.cos(2 * np.pi * (turns * s + ph) + phase)[:, None] + e2 * np.sin(2 * np.pi * (turns * s + ph) + phase)[:, None]) * R for ph in (0, groove)]; rods(m, p[0], p[1], rr * f, mr)
def working(m, u, rv, phase, L1=1.80, R1=.285, P1=.95, rb1=.076, rr1=.040):
    """The working gene. u=0: coiled up inside the virus (radius rv). u=1: a straight strand."""
    g = lambda a, b: a * (b / a) ** u; th = 8.0 * (1 - u) ** 1.15; L = g(3.35 * rv, L1); R = g(.125 * rv, R1); turns = g(3.35 / .50, L1 / P1); n = int(40 + 30 * turns); v = np.linspace(-.5, .5, n)
    if th > 1e-3: x, y = L / th * np.sin(th * v), L / th * (1 - np.cos(th * v)); tx, ty = np.cos(th * v), np.sin(th * v)
    else: x, y, tx, ty = L * v, 0 * v, 1 + 0 * v, 0 * v
    q = (1 - .22 * (v + .5) * (1 - u)); x, y = x * q, (y - y.mean()) * q; x = x - x.mean(); z = (v * .62 + .05) * rv * (1 - u); X = x[:, None] * AX + y[:, None] * UP + z[:, None] * OUT; E1 = -ty[:, None] * AX + tx[:, None] * UP; E2 = np.tile(OUT, (n, 1)); dna(m, X, E1, E2, R, turns, phase, g(.040 * rv, rb1), g(.022 * rv, rr1), 6.5, ID['gene'], ID['pale'])
def broken(m, sway=0., drift=0., L=2.15, R=.36, pitch=1.12, rb=.092, rr=.046, per=6.5, phase=.6, gap=.46, bend=14, drop=.12, bits=7, seed=4):
    """The same gene, burst in the middle (same recipe as the diagram)."""
    import random; rnd = random.Random(seed); G = Mesh(); mb, mr = ID['greyb'], ID['greyr']
    for side in (-1, 1):
        h = Mesh(); at = lambda z, ph: (lambda k: np.stack([R * (1 + .95 * k * k) * np.cos(2 * np.pi * (z / pitch + ph) + phase), R * (1 + .95 * k * k) * np.sin(2 * np.pi * (z / pitch + ph) + phase), z], -1))(np.maximum(0, 1 - (np.abs(z) - gap / 2) / (.42 * pitch)))
        for ph in (0, .42): end = gap / 2 + (.10 * pitch if (ph > 0) == (side > 0) else 0); z = side * np.linspace(end, L / 2, 91); p = at(z, ph); tube(h, p, p * [1, 1, 0], rb, mb)
        z = np.arange(gap / 2 + .10 * pitch, L / 2 - .03 * pitch, pitch / per); a, b = at(side * z, 0), at(side * z, .42); k = np.where(np.arange(len(z)) == 0, .38, 1)[:, None]; rods(h, a, a + (b - a) * k, rr, mr); G.join(h, euler(0, bend * side, 0), (drop * side * R * 2, 0, side * gap * .12))
    for k in range(bits):
        c = np.array((rnd.uniform(-1, 1) * R * 1.5, rnd.uniform(-.7, .3) * R, rnd.uniform(-.5, .5) * gap * 1.15)); d = nrm(np.array((rnd.gauss(0, 1), rnd.gauss(0, .5), rnd.gauss(0, 1)))) * rnd.uniform(.10, .2) * pitch * .5; c = c + .035 * np.sin(drift + np.array([k * 1.7, k * 2.9, k * 4.1])); d = rot((0, 1, 0), .22 * np.sin(drift + k * 2.3)) @ d; rods(G, [c - d], [c + d], rb * .8 if k % 3 == 0 else rr, mb if k % 3 == 0 else mr)
    m.join(G, rot((0, 0, 1), sway))
_shell = None
def virus(m, spikes=1., shell=True):
    """The emptied virus, radius 1, open toward the camera."""
    global _shell
    if _shell is None: P, N = SH['shellP'], SH['shellN']; inn = (P * N).sum(1) < .0; f = inn.reshape(-1, 3).all(1); _shell = P, N, np.arange(len(P)).reshape(-1, 3), np.where(f, ID['shellin'], ID['shell']).astype(np.uint8)
    if shell: m.add(*_shell)
    n = nrm(SH['corners']); rods(m, n * .93, n * (.93 + .27 * spikes), .05, ID['knob'], 14); balls(m, n * (.95 + .29 * spikes), .105, ID['knob'], S3)
_rs = np.random.RandomState(3); FK = nrm(_rs.normal(size=(9, 3))) * _rs.uniform(1.7, 3.6, (9, 1)); PK = _rs.uniform(0, 6.28, 9); AK = np.array([1, .9, .8, .7, .6, .5, .45, .4, .35]); AK /= np.sqrt((AK ** 2).sum() / 2); WK = np.array([1, -1, 1, 2, -1, 1, -2, 2, -1])
def skin(r, c, amp, seed, t, period=6., dent=None):
    """A slightly uneven ball that keeps moving, so the cell looks alive. dent = (direction, depth, width)."""
    V, F = S5; w = 2 * np.pi * t / period; n = (AK * np.sin(V @ FK.T + PK * seed + WK * w)).sum(1); q = r * (1 + amp * n)
    if dent is not None:
        for dr, dp, wd in dent: ang = np.arccos(np.clip(V @ nrm(np.asarray(dr, float)), -1, 1)); q = q - dp * np.exp(-(ang / wd) ** 2)
    P = V * q[:, None]; a, b, d = P[F[:, 0]], P[F[:, 1]], P[F[:, 2]]; fn = np.cross(b - a, d - a); N = np.stack([np.bincount(F.ravel(), np.repeat(fn[:, k], 3), len(V)) for k in range(3)], -1); return (P + c).astype(np.float32), nrm(N).astype(np.float32), F
E = np.radians(9); VIEW = np.array([[1, 0, 0], [0, np.sin(E), np.cos(E)], [0, -np.cos(E), np.sin(E)]]); DIST = 14.5       # camera slightly above, as in the diagram
def project(P, N, ppu, cx, cy):
    q = P @ VIEW.T; d = -q[:, 2]; f = DIST / (DIST + d); return np.ascontiguousarray(np.stack([cx + q[:, 0] * f * ppu, cy - q[:, 1] * f * ppu, d], -1).astype(np.float32)), np.ascontiguousarray((N @ VIEW.T).astype(np.float32))
FG = dict(skin=(.055, .74, 2.0), nuc=(.10, .74, 1.6)); FV = dict(skin=(.055, .78, 2.0), nuc=(.11, .78, 1.6))
def render(solid, skins, W, H, ppu, cx, cy, wave=(0, 0, -1e9, 1.), ss=2, ao=(.42, 20, 1.15)):
    """solid: a Mesh. skins: list of (P, N, F, 'skin' or 'nuc'), outer first. wave: (x, y, radius, softness) in output pixels."""
    w, h = W * ss, H * ss; Z = np.full((h, w), 1e9, np.float32); NB = np.zeros((h, w, 3), np.float32); MB = np.zeros((h, w), np.uint8); A = np.ones((h, w), np.float32)
    if solid is not None and solid.n:
        P, N, T, M = solid.arrays(); P, N = project(P, N, ppu * ss, cx * ss, cy * ss); T = np.ascontiguousarray(T); lib.raster(w, h, len(T), fp(T), fp(P), fp(N), fp(np.ascontiguousarray(M)), 0, fp(Z), fp(NB), fp(MB))
        if ao: lib.ssao(w, h, fp(Z), fp(NB), ct.c_float(ppu * ss), ct.c_float(ao[0]), ao[1], ct.c_float(ao[2]), fp(A))
    zs, ns, ca, cb, fa, fb = [], [], [], [], [], []
    for mode in (2, 1):
        for P, N, F, kind in (skins if mode == 2 else skins[::-1]):
            p, n = project(P, N, ppu * ss, cx * ss, cy * ss); z = np.full((h, w), -1e9 if mode == 2 else 1e9, np.float32); b = np.zeros((h, w, 3), np.float32); F = np.ascontiguousarray(F); lib.raster(w, h, len(F), fp(F), fp(p), fp(n), None, mode, fp(z), fp(b), None); zs.append(z); ns.append(b); ca.append(ID[kind + 'G']); cb.append(ID[kind + 'V']); fa += FG[kind]; fb += FV[kind]
    L = len(zs); out = np.empty((h, w, 3), np.float32); ZP, NP = (ct.c_void_p * max(1, L))(*[z.ctypes.data for z in zs]), (ct.c_void_p * max(1, L))(*[n.ctypes.data for n in ns]); ii = lambda a: np.array(a or [0], np.int32); ff = lambda a: np.array(a or [0], np.float32)
    q = [ii(ca), ii(cb), ff(fa), ff(fb), np.array([.10, .20, .16], np.float32)]; lib.shade(w, h, fp(Z), fp(NB), fp(MB), fp(A), fp(CAPS), C, L, ZP, NP, fp(q[0]), fp(q[1]), fp(q[2]), fp(q[3]), ct.c_float(wave[0] * ss), ct.c_float(wave[1] * ss), ct.c_float(wave[2] * ss), ct.c_float(wave[3] * ss), fp(q[4]), fp(out))
    res = np.empty((H, W, 3), np.float32); lib.down(w, h, ss, fp(out), fp(res)); return res, Z
