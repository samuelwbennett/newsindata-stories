"""How gene therapy works and how it has grown: one shot, about 30 seconds, that loops.
   python film.py still 1 5 9 ...    sheet of stills      |  python film.py part <i> <n> <out.mp4>    one share of the frames"""
import sys, os, csv, time, subprocess, datetime as dt
from act1 import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib import font_manager; import glob
for f in glob.glob('/home/claude/work/fonts/pkg/fonts/times*.ttf'): font_manager.fontManager.addfont(f)
plt.rcParams['font.family'] = 'Times New Roman'
FPS = 30; INK, GREEN, GRAY, SOFT = [np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32) for h in ('13241b', '007a55', '5f7268', 'b7c4bd')]
# ---------- data: first approval for each gene ----------
sys.path.insert(0, '/home/claude/work/gene'); import data as GD
seen = {}
for th, g, dis, car, d in sorted(GD.T, key=lambda r: r[4]): seen.setdefault(g, (d, th, dis))
rows = [r for r in csv.DictReader(open('/home/claude/newsindata-stories/data/gene-therapies-by-gene-length.csv')) if r['first_therapy_for_gene'] == 'yes']
EV = [(d.year + (d.timetuple().tm_yday - 1) / (366 if d.year % 4 == 0 else 365), g, dis, d) for g, (d, th, dis) in seen.items()]
assert [(e[1], e[2], e[3].strftime('%Y-%m')) for e in EV] == [(r['gene'], r['disease'], r['approved']) for r in rows] and len(EV) == 15
OMIM = 4758                                                                    # genes behind single-gene disorders and traits, OMIM, Dec. 22, 2026
# ---------- timing (seconds) ----------
A1 = 9.7; LAND = 11.5; GO = 12.2; te = [LAND]
for a, b in zip(EV, EV[1:]): te.append((GO if len(te) == 1 else te[-1]) + float(np.clip(.40 + .36 * (b[0] - a[0]), .42, 1.55)))
YEND = te[-1] + .6; HOLD = YEND + 2.6; CLUS = HOLD + 1.0; WIDE = HOLD + 2.7; REST = WIDE + 2.7; TOTAL = round((REST + 1.7) * FPS) / FPS
# ---------- layout ----------
X0, PXY, YB, ROW = 114, 89.5, 1186, 60.; xd = lambda d: X0 + PXY * (d - 2017); yn = lambda n: YB - ROW * n; DC = 74.; SPR = 1.175; DX, DY, DR = W / 2, 692., 468.
ex, ey = np.array([xd(e[0]) for e in EV]), np.array([yn(i + 1) for i in range(15)])
gi = np.arange(OMIM); ga = gi * np.pi * (3 - 5 ** .5) - 1.1; gr = np.sqrt((gi + .5) / OMIM); GX, GY = gr * np.cos(ga), gr * np.sin(ga); D1 = 1.60 * DR / np.sqrt(OMIM); PICK = 23
from scipy.optimize import linear_sum_assignment
_q = DC / D1 * DR; _c = np.stack([ex - ex.mean(), ey - ey.mean()], 1); _g = np.stack([GX[:15], GY[:15]], 1) * _q; SLOT = linear_sum_assignment(((_c[:, None] * .45 - _g[None]) ** 2).sum(-1))[1]
# ---------- words, drawn once with matplotlib ----------
def words(items):
    out = {}; fig = plt.figure(figsize=(W / 100, H / 100), dpi=100); fig.patch.set_alpha(0)
    for key, x, y, s, px, kw in items:
        t = fig.text(x / W, 1 - y / H, s, fontsize=px * .72, **{**dict(ha='center', va='baseline', color='black'), **kw}); fig.canvas.draw(); a = np.asarray(fig.canvas.buffer_rgba())[..., 3].astype(np.float32) / 255; t.remove()
        ys, xs = np.flatnonzero(a.max(1)), np.flatnonzero(a.max(0)); assert xs[0] > 8 and xs[-1] < W - 8, (key, xs[0], xs[-1]); out[key] = (xs[0], ys[0], a[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1].copy())
    plt.close(fig); return out
B = dict(fontweight='bold'); TX = []
def title(k, a, b): TX.extend([(k + '1', W / 2, 98, a, 61, B), (k + '2', W / 2, 166, b, 61, B)])
title('ta', 'Gene Therapy Adds A Working', 'Copy Of A Broken Gene'); title('tb', 'The FDA Has Approved 15 Genes', 'To Treat Inherited Diseases Since 2017'); title('tc', 'Single-Gene Disorders And Traits', 'Trace To 4,758 Genes')
for k, h, s in (('c1', 'Disease', 'A broken gene can’t make the right protein'), ('c2', 'Gene therapy', 'An emptied virus brings a working copy'), ('c3', 'Disease treated', 'The working copy takes over and makes the protein'), ('c4', '15 have an approved gene therapy', 'Each dot is one gene')): TX.extend([(k + 'h', W / 2, 1222, h, 60, B), (k + 's', W / 2, 1282, s, 45, {})])
for y in range(2017, 2027): TX.extend([(f'x{y}', xd(y + .5), YB + 43, str(y), 33, B), (f'Y{y}', 150, 392, str(y), 134, dict(ha='left', **B))])
for n in (5, 10, 15): TX.append((f'y{n}', X0 - 16, yn(n) + 11, str(n), 33, dict(ha='right', **B)))
for n in range(1, 16): TX.append((f'N{n}', 154, 466, f'{n} gene' + ('s' if n > 1 else ''), 66, dict(ha='left', **B)))
TX.extend([('xl', xd(2022), YB + 92, 'YEAR OF FDA APPROVAL', 29, B), ('yl', 44, (YB + yn(15)) / 2, 'GENES WITH AN APPROVED THERAPY', 29, dict(rotation=90, va='center', **B))])
for i, e in enumerate(EV): r = i < 2; TX.append((f'd{i}', ex[i] + (DC / 2 + 12) * (1 if r else -1), ey[i] + 11, e[2], 35, dict(ha='left' if r else 'right', **B)))
WD = words(TX)
def put(page, key, op, col):
    if op <= .003: return
    x, y, a = WD[key]; h, w = a.shape; a = a[..., None] * float(op); page[y:y + h, x:x + w] = page[y:y + h, x:x + w] * (1 - a) + col * a
def bar(page, x0, y0, x1, y1, col, op=1.):                                     # solid rectangle with soft fractional edges
    if op <= 0 or x1 <= x0 or y1 <= y0: return
    ix, iy = np.arange(int(x0), int(np.ceil(x1))), np.arange(int(y0), int(np.ceil(y1))); a = (np.clip(np.minimum(ix + 1, x1) - np.maximum(ix, x0), 0, 1)[None] * np.clip(np.minimum(iy + 1, y1) - np.maximum(iy, y0), 0, 1)[:, None])[..., None] * op; s = np.s_[iy[0]:iy[-1] + 1, ix[0]:ix[-1] + 1]; page[s] = page[s] * (1 - a) + col * a
def ring(page, x, y, r, w, col, op):
    if op <= .01: return
    x0, x1, y0, y1 = int(x - r - w - 2), int(x + r + w + 3), int(y - r - w - 2), int(y + r + w + 3); x0, y0 = max(0, x0), max(0, y0); v, u = np.mgrid[y0:min(H, y1), x0:min(W, x1)]; a = (np.clip(w / 2 + .5 - np.abs(np.hypot(u + .5 - x, v + .5 - y) - r), 0, 1) * op)[..., None]; s = np.s_[y0:min(H, y1), x0:min(W, x1)]; page[s] = page[s] * (1 - a) + col * a
# ---------- small moving pictures of the cells and the virus ----------
NG, NV, NT = 48, 90, 30                                                         # gray cells (6 s loop), treated cells (3 s loop), virus turns
def tile(solid, skins, wave, S=256, ppu=None): im, _ = render(solid, skins, S, S, S / 4.7 if ppu is None else ppu, S / 2, S / 2, wave, 3); return (im * 255 + .5).clip(0, 255).astype(np.uint8)
def tiles():
    p = D + '/tiles.npz'
    if os.path.exists(p) and os.path.getmtime(p) > max(os.path.getmtime(D + '/' + f) for f in ('act1.py', 'hero.py', 'rast.c')): z = np.load(p); return z['a']
    import hero; keep = dict(hero.FG), dict(hero.FV); hero.FG.update(skin=(.12, .95, 1.5), nuc=(.16, .95, 1.4)); hero.FV.update(skin=(.06, .95, 1.7), nuc=(.10, .95, 1.7)); L = []          # a little denser, so small cells hold up
    for k in range(NG): t = PER * k / NG; _, G, _, _, sk = scene(t if t < 1.6 else t - PER); L.append(tile(G, sk, (0, 0, -1e9, 1.)))
    for k in range(NV):
        t = 3. * k / NV; G = Mesh(); b = Mesh(); broken(b, .20 * np.sin(2 * np.pi * t / 3), 2 * np.pi * t / 3); G.join(b, R0, NC - UP * .54 + AX * .03, .64); w = Mesh(); working(w, 1., RV, PH0 + SPIN * t, L1=2.0, R1=.34, P1=1.0, rb1=.115, rr1=.05); G.join(w, None, HOME)
        L.append(tile(G, [(*skin(2.0, (0, 0, 0), .022, 1., t, 3.), 'skin'), (*skin(1.32, NC, .020, 2.3, t, 3.), 'nuc')], (0, 0, 1e6, 1.)))
    for k in range(NT): G = Mesh(); v = Mesh(); virus(v); A = euler(-14, 0, 20) @ rot((0, 1, 0), 2 * np.pi / 5 * k / NT); G.join(v, A, (0, 0, 0), 1.75); w = Mesh(); working(w, 0., 1.75, .6); G.join(w, A); L.append(tile(G, [], (0, 0, -1e9, 1.)))
    for m in ('gene', 'knob'): G = Mesh(); balls(G, [(0, 0, 0)], 2.0, ID[m], S5); L.append(tile(G, [], (0, 0, -1e9, 1.)))
    hero.FG.update(keep[0]); hero.FV.update(keep[1]); a = np.stack(L); np.savez(p, a=a); return a
TL = tiles(); MIP = {256: np.ascontiguousarray(TL)}
for S in (128, 64, 32, 16): b = MIP[S * 2].astype(np.float32); MIP[S] = np.ascontiguousarray((b.reshape(len(b), S, 2, S, 2, 3).mean((2, 4)) + .5).astype(np.uint8))
def stamp(page, x, y, d, a, k):
    x, y, d, a = [np.ascontiguousarray(np.broadcast_to(np.asarray(q, np.float32), np.shape(x)).astype(np.float32)) for q in (x, y, d, a)]; k = np.ascontiguousarray(np.broadcast_to(np.asarray(k, np.int32), np.shape(x)).astype(np.int32)); lv = np.select([d <= 16, d <= 32, d <= 64, d <= 128], [16, 32, 64, 128], 256)
    for S in np.unique(lv): m = lv == S; q = [np.ascontiguousarray(v[m]) for v in (x, y, d, a, k)]; lib.splat(W, H, fp(page), int(m.sum()), *[fp(v) for v in q], int(S), fp(MIP[int(S)]))
BEAD = NG + NV + NT
gray = lambda t, o=0: ((np.round(t * NG / PER) + o) % NG).astype(int) if isinstance(o, np.ndarray) else int((round(t * NG / PER) + o) % NG)
green = lambda t, o=0: NG + int((round(t * 30) + o) % NV); vir = lambda t: NG + NV + int(round(t * 26) % NT)
back = lambda u: 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2                       # grows, overshoots slightly, settles
fade = lambda t, a, b, w=.45: float(seg(t, a, a + w) * (1 - seg(t, b - w, b)))
def titles(page, t):
    for k, a, b in (('ta', -9, A1 + .55), ('tb', A1 + .62, HOLD + .5), ('tc', HOLD + .60, TOTAL - .80), ('ta', TOTAL - .62, 99)): o = fade(t, a, b, .38); put(page, k + '1', o, INK); put(page, k + '2', o, INK)
def captions(page, t):
    for k, a, b, c in (('c1', .1, 2.55, GRAY), ('c2', 2.5, 7.1, GREEN), ('c3', 7.05, A1 + .45, GREEN), ('c4', WIDE - .35, REST + .30, GREEN)): o = fade(t, a, b, .4); put(page, k + 'h', o, c); put(page, k + 's', o, INK)
def grid(page, t):
    on = float(seg(t, LAND - .75, LAND - .1) * (1 - seg(t, HOLD, HOLD + .5))); col = np.array([.89, .92, .90], np.float32); X1 = xd(2027)
    if on <= 0: return
    for k in (5, 10, 15): o = float(seg(t, te[k - 1] - .55, te[k - 1] - .25)); x, y, a = WD[f'd{k - 1}']; l, r = x - 14, ex[k - 1] + DC / 2 + 5; bar(page, X0, yn(k) - 1, l, yn(k) + 1, col, on); bar(page, l, yn(k) - 1, r, yn(k) + 1, col, on * (1 - o)); bar(page, r, yn(k) - 1, X1, yn(k) + 1, col, on)
def chart(page, t):
    on = float(seg(t, LAND - .75, LAND - .1) * (1 - seg(t, HOLD, HOLD + .5)))
    if on <= 0: return
    n = int(np.searchsorted(te, t, 'right')); K = np.r_[te[0], GO, te[1:], YEND]; V = np.r_[EV[0][0], EV[0][0], [e[0] for e in EV[1:]], 2026.99]; now = float(np.interp(t, K, V)); yr = int(now); X1 = xd(2027)
    for k in (5, 10, 15): put(page, f'y{k}', on, INK)
    bar(page, X0 - 3, YB - 3, X1, YB + 3, SOFT, on); bar(page, X0 - 3, YB - 3, xd(now), YB + 3, INK * 0, on); bar(page, X0 - 3, yn(15) - 38, X0 + 3, YB + 3, INK * 0, on)
    for y in range(2017, 2027): f = float(np.clip((now - y) / .12, 0, 1)); put(page, f'x{y}', on, SOFT * (1 - f) + INK * f)
    put(page, 'xl', on, INK); put(page, 'yl', on, INK); put(page, f'Y{yr}', on, INK); put(page, f'N{max(1, n)}', on, GREEN)
    for i in range(15): o = seg(t, te[i] - .42, te[i] - .12) if i else seg(t, LAND - .35, LAND); f = float(seg(t, te[i] - .02, te[i] + .22)) if i else 1.; put(page, f'd{i}', on * float(o), GRAY * (1 - f) + INK * f)
def cells(page, t):
    """The 15 cells in the chart, then the pull-back to every gene."""
    u = seg(t, HOLD + .15, CLUS + .35); z = seg(t, CLUS - .1, WIDE); dv = seg(t, REST, TOTAL - .02); D0 = 2 * 2.0 * PPU
    lg = lambda a, b, q: a * (b / a) ** q; d = lg(DC, D1, z); 
    if dv > 0: d = lg(D1, D0, dv)
    k = d / D1 * DR; cx, cy = DX, DY
    if dv > 0: px, py = DX + GX[PICK] * DR, DY + GY[PICK] * DR; q = (1 - D1 / d) / (1 - D1 / D0); fx, fy = lerp(px, W / 2, q), lerp(py, CY, q); cx, cy = fx - GX[PICK] * k, fy - GY[PICK] * k
    fx, fy = cx + GX * k, cy + GY * k; x15, y15 = lerp(ex, fx[SLOT], u), lerp(ey, fy[SLOT], u)
    if z > 0:
        m = np.arange(15, OMIM); m = m[(fx[m] > -d) & (fx[m] < W + d) & (fy[m] > -d) & (fy[m] < H + d)]; a = float(seg(t, CLUS - .1, CLUS + .5)); al = np.full(len(m), a)
        if dv > 0: al[m != PICK] *= 1 - float(seg(d, D0 * .42, D0 * .9)); al[m == PICK] *= 1 - float(seg(d, 150, 230))
        stamp(page, fx[m], fy[m], d * SPR, al, gray(t if dv > 0 else 0., (m * 7) % NG))
    if t < TOTAL:
        for i in range(15):
            if i == 0: g, s, a = 1., 1., float(seg(t, LAND - .42, LAND - .12))
            else: q = np.clip((t - te[i] + .48) / .34, 0, 1); s = back(q) if q > 0 else 0; a = 1.; g = float(seg(t, te[i] - .05, te[i] + .28)); s *= 1 + .16 * np.exp(-((t - te[i] - .10) / .09) ** 2)
            if s <= 0: continue
            if dv > 0: a *= 1 - float(seg(d, D0 * .42, D0 * .9))
            if g < 1: stamp(page, [x15[i]], [y15[i]], d * SPR * s, a * (1 - g), gray(t, i * 5))
            sm = float(1 - seg(np.log(d), np.log(17), np.log(42)))              # tiny cells become solid green beads
            if g > 0 and sm < 1: stamp(page, [x15[i]], [y15[i]], d * SPR * s, a * g * (1 - sm), green(t, i * 17))
            if sm > 0: stamp(page, [x15[i]], [y15[i]], d * SPR * 1.12, a * sm, BEAD)
            if 0 < i: q = (t - te[i]) / .55; ring(page, ex[i], ey[i], DC * (.5 + .42 * (1 - (1 - np.clip(q, 0, 1)) ** 2)), 3.2, GREEN, .55 * (1 - q) if 0 < q < 1 else 0)
        for i in range(1, 15):                                                 # a virus arrives with each new gene; the deafness gene is split between two
            rx = min(250., W - 40 - ex[i]); far = (-120., -270.) if i == 1 else (rx, 290. - .42 * rx)
            for j, off in enumerate((far, (rx - 95, 300.)) if EV[i][1] == 'OTOF' else (far,)):
                q = (t - te[i] + .62) / .62
                if 0 < q < 1: e = q ** 1.35; b = 4 * e * (1 - e); stamp(page, [ex[i] + off[0] * (1 - e) + (14 if i > 1 else -14) * b], [ey[i] + off[1] * (1 - e) - 10 * b], 92 - 40 * e, float(min(1, q * 5)), vir(t + i * .13 + j * .3))
    if z > .55 and dv < .2: r = 4.6 * d; ring(page, cx, cy, r, 3.0, GREEN, float(seg(t, WIDE - .3, WIDE + .2) * (1 - seg(dv, 0, .12))))
_y = np.arange(H) + .5; _s = lambda q: (np.clip(q, 0, 1) ** 2 * (3 - 2 * np.clip(q, 0, 1)))[:, None, None].astype(np.float32); VT, VB = _s((232 - _y) / 100), _s((_y - 1164) / 34)
def frame(t):
    page = np.ones((H, W, 3), np.float32); t = t % TOTAL
    if t < LAND:
        u = seg(t, A1, LAND); z1 = DC / (4.0 * PPU); cam = keys(t, CAM); z0 = cam[0]; z = z0 * (z1 / z0) ** u; x0, y0 = W / 2 - cam[1] * PPU * z0, CY + cam[2] * PPU * z0; q = (1 - z / z0) / (1 - z1 / z0); cx, cy = lerp(x0, ex[0], q), lerp(y0, ey[0], q); a = 1 - float(seg(t, LAND - .42, LAND - .12))
        if a > 0:
            r = 4.7 * PPU * z; ax, bx, ay, by = (0, W, TOP, BOT) if u <= 0 else (int(max(0, cx - r)), int(min(W, cx + r)), int(max(0 if u > .25 else TOP, cy - r)), int(min(H, cy + r))); im, _ = picture(t, z, cx - ax, cy, bx - ax, by - ay, ay); page[ay:by, ax:bx] = 1 - (1 - im) * a
    grid(page, t)
    if t > LAND - .5: cells(page, t)
    if t > CLUS - .2: v = np.maximum(VT * float(.94 * seg(t, CLUS - .2, CLUS + .3)), VB * .94 * float(seg(t, WIDE - .60, WIDE - .30) * (1 - seg(t, REST + .05, REST + .35)))); page += (1 - page) * v
    dv = seg(t, REST, TOTAL - .02)
    if dv > 0:
        D0 = 4.0 * PPU; d = D1 * (D0 / D1) ** dv; a = float(seg(d, 150, 230))
        if a > 0:
            q = (1 - D1 / d) / (1 - D1 / D0); cx, cy = lerp(DX + GX[PICK] * DR, W / 2, q), lerp(DY + GY[PICK] * DR, CY, q); r = 1.35 * d / 2; ax, bx, ay, by = int(max(0, cx - r)), int(min(W, cx + r)), int(max(0, cy - r)), int(min(H, cy + r)); im, _ = picture(t - TOTAL, d / D0, cx - ax, cy, bx - ax, by - ay, ay); page[ay:by, ax:bx] *= 1 - (1 - im) * a
    chart(page, t); titles(page, t); captions(page, t); return page
rng = np.random.RandomState(1); DITH = ((rng.rand(8, H, W, 1) + rng.rand(8, H, W, 1) - 1) * .55).astype(np.float32)          # a trace of noise hides steps in the soft shading
def to8(p, i=0): return (p * 255 + .5 + DITH[i % 8] * (p.min(-1, keepdims=True) < .985)).clip(0, 255).astype(np.uint8)             # pure white stays pure white
if __name__ == '__main__':
    if sys.argv[1] == 'info': print('events', [round(x, 2) for x in te]); print(dict(LAND=LAND, GO=GO, YEND=YEND, HOLD=HOLD, CLUS=CLUS, WIDE=WIDE, REST=REST, TOTAL=TOTAL, frames=round(TOTAL * FPS), D1=D1))
    if sys.argv[1] == 'still':
        out, sc = sys.argv[2], float(sys.argv[3]); R = []
        for s in sys.argv[4:]: a = time.time(); p = frame(float(s)); print(s, round(time.time() - a, 2), end=' | '); R.append(cv2.resize(p, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA) if sc < 1 else p)
        n = min(len(R), 5 if sc < .4 else 4)
        while len(R) % n: R.append(np.ones_like(R[0]))
        g = np.full((R[0].shape[0], 6, 3), .6, np.float32); cv2.imwrite(out, (np.vstack([np.hstack(sum([[r, g] for r in R[i:i + n]], [])) for i in range(0, len(R), n)])[..., ::-1] * 255).clip(0, 255).astype(np.uint8)); print()
    if sys.argv[1] == 'part':
        i, n, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; N = round(TOTAL * FPS); a, b = N * i // n, N * (i + 1) // n
        p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264rgb', '-preset', 'ultrafast', '-qp', '0', '-pix_fmt', 'rgb24', out], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(to8(frame(f / FPS), f).tobytes()); (f - a) % 60 == 0 and print(f'{i}: {f - a}/{b - a}', flush=True)
        p.stdin.close(); p.wait(); print(f'{i}: done', flush=True)
