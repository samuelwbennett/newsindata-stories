"""Part 1: how it works. Everything is a function of time in seconds."""
from hero import *
W, H = 1080, 1350; CY, PPU = 662, 186; TOP, BOT = 196, 1140                   # the 3D picture sits between the title and the caption
NC = np.array([-.12, 0, .02]); R0 = euler(-6, 58, 0); RV = .56; HOME = NC + UP * .40
def keys(t, K):                                                              # smooth path through (time, values...) with no overshoot
    K = np.asarray(K, float); T = K[:, 0]; t = float(np.clip(t, T[0], T[-1])); i = int(min(len(T) - 2, max(0, np.searchsorted(T, t, 'right') - 1))); d = np.diff(K[:, 1:], axis=0) / np.diff(T)[:, None]; n = len(T); m = np.zeros((n, K.shape[1] - 1))
    for k in range(1, n - 1): a, b = d[k - 1], d[k]; ok = a * b > 0; h0, h1 = T[k] - T[k - 1], T[k + 1] - T[k]; w1, w2 = 2 * h1 + h0, h1 + 2 * h0; m[k] = np.where(ok, (w1 + w2) / (w1 / np.where(ok, a, 1) + w2 / np.where(ok, b, 1)), 0)
    h = T[i + 1] - T[i]; u = (t - T[i]) / h; a, b = K[i, 1:], K[i + 1, 1:]; return (2 * u ** 3 - 3 * u ** 2 + 1) * a + (u ** 3 - 2 * u ** 2 + u) * h * m[i] + (-2 * u ** 3 + 3 * u ** 2) * b + (u ** 3 - u ** 2) * h * m[i + 1]
CAM = [(0, 1.0, 0, 0), (1.5, 1.0, 0, 0), (3.0, .88, -.50, .26), (4.5, .94, -.40, .18), (6.0, 1.21, -.06, .02), (7.2, 1.21, -.06, .02), (8.8, .92, .34, -.02), (40, .92, .34, -.02)]
VIR = [(1.7, -5.4, -4.2, 3.3), (2.8, -2.05, -3.5, 1.86), (3.6, -1.78, -2.9, 1.60), (4.5, -1.10, -1.6, 1.02), (5.5, *(HOME + [0, -.12, 0])), (40, *(HOME + [0, -.12, 0]))]
PRO = [(1.50, -.4, .78, 7.45), (1.66, -.3, -.12, 7.7), (1.22, -.5, -1.12, 7.95), (2.42, -.3, .92, 7.6), (2.74, -.2, -.10, 7.85), (2.26, -.3, -1.18, 8.15)]
PER = 6.; PH0 = .6; SPIN = 2 * np.pi / 3.0                                     # the working gene turns once every three seconds
def spin(t): u = max(0., t - 6.3); return SPIN * u * u / (u + .7) if u > 0 else 0.
def scene(t, spin0=0.):
    """Returns the solid parts with and without the virus shell, the skins, and how far the shell has faded."""
    cam = keys(t, CAM); vp = keys(t, VIR); sh = seg(t, 5.65, 6.5); un = seg(t, 5.75, 7.1); mv = seg(t, 4.3, 5.7); G = Mesh()
    b = Mesh(); broken(b, .20 * np.sin(2 * np.pi * t / PER), 2 * np.pi * t / PER); G.join(b, R0, lerp(NC, NC - UP * .54 + AX * .03, mv), lerp(.90, .64, mv)); V = None
    if t > 1.7:
        k = 1 - seg(t, 2.1, 5.3); A = euler(-16 * k, 0, 34 * k) @ rot((0, 1, 0), -1.5 * k); ph = PH0 + spin(t); rv = RV * (1 + .30 * (1 - seg(t, 3.2, 5.0)))
        w = Mesh(); working(w, un, rv, ph); G.join(w, lerp(A, np.eye(3), 1.) if un > 0 else A, vp + (HOME - vp) * un)
        if sh < 1: V = Mesh(); v = Mesh(); virus(v, 1 - sh); V.join(v, A, vp, rv * (1 + .30 * sh))
    for j, (x, y, z, s) in enumerate(PRO):
        q = np.clip((t - s) / 1.7, 0, 1); 
        if q <= 0: continue
        e = 1 - (1 - q) ** 3; p0 = NC + nrm(np.array([x, 0, z]) - NC) * 1.12; p = lerp(p0, np.array([x, y, z]), e) + .045 * np.array([np.sin(t * 1.3 + j), 0, np.cos(t * 1.1 + 2 * j)]); P, N = SH[f'blob{j+1}P'], SH[f'blob{j+1}N']; A = euler(20 * np.sin(t * .7 + j), 0, 35 * np.sin(t * .5 + j)); G.add((P * min(1, q * 3.2)) @ A.T + p, N @ A.T, np.arange(len(P)).reshape(-1, 3), ID['protein'])
    # the skins give a little where the virus goes through
    d1, d2 = [], []; r = np.linalg.norm(vp); hit = np.exp(-((r - 2.05) / .42) ** 2) * (t > 3); d1 = [(vp, .16 * hit, .34)] if hit > .01 else None; rn = np.linalg.norm(vp - NC); hn = np.exp(-((rn - 1.35) / .30) ** 2) * (t > 3); d2 = [(vp - NC, .13 * hn, .40)] if hn > .01 else None
    skins = [(*skin(2.0, (0, 0, 0), .022, 1., t, PER, d1), 'skin'), (*skin(1.32, NC, .020, 2.3, t, PER, d2), 'nuc')]; return cam, G, V, sh, skins
def picture(t, zoom=None, cx=None, cy=None, w=W, h=BOT - TOP, y0=TOP, ss=2, ppu=PPU):
    cam, G, V, sh, skins = scene(t); z = cam[0] if zoom is None else zoom; cx = W / 2 - cam[1] * ppu * z if cx is None else cx; cy = CY + cam[2] * ppu * z if cy is None else cy; wv = seg(t, 7.05, 8.6); nx, ny = cx + NC[0] * ppu * z, cy - NC[2] * ppu * z; wave = (nx, ny - y0, (wv * 2.75 - .25) * ppu * z, .55 * ppu * z) if wv > 0 else (0, 0, -1e9, 1.)
    if V is not None: F = Mesh(); F.join(G); F.join(V); a, _ = render(F, skins, w, h, ppu * z, cx, cy - y0, wave, ss); 
    if V is None or sh > 0: b, _ = render(G, skins, w, h, ppu * z, cx, cy - y0, wave, ss)
    im = b if V is None else a if sh == 0 else a * (1 - sh) + b * sh
    return im, (cx, cy, z)
if __name__ == '__main__':
    import sys, time; ts = [float(x) for x in sys.argv[1:]]; a = time.time(); R = [cv2.resize(picture(t)[0], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for t in ts]; print('sec per frame', (time.time() - a) / len(ts)); n = 4
    while len(R) % n: R.append(np.ones_like(R[0]))
    cv2.imwrite('/tmp/act1.png', (np.vstack([np.hstack(R[i:i + n]) for i in range(0, len(R), n)])[..., ::-1] * 255).clip(0, 255).astype(np.uint8))
