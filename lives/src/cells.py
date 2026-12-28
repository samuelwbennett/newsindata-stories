"""Small 3D cells for the charts, drawn with the gene therapy animation's renderer (genes/src/film). Set FILM to a copy of that folder with librast.so built."""
import sys, os; sys.path.insert(0, os.environ.get("FILM", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../genes/src/film")))
import hero, numpy as np, cv2
from hero import *
def tile(solid, skins, green, S, opac):
    keep = dict(hero.FG), dict(hero.FV); hero.FG.update(opac); hero.FV.update(opac)
    im, _ = render(solid, skins, S, S, S / 4.56, S / 2, S / 2, (0, 0, 1e6 if green else -1e9, 1.), 3); hero.FG.update(keep[0]); hero.FV.update(keep[1]); return np.minimum(im, 1)
def child(seed, alive, S=300):
    """One child: a living cell with a green core, or an empty one."""
    r = np.random.RandomState(seed); t = r.uniform(0, 6); G = Mesh(); c = np.array([r.uniform(-.15, .15), 0, r.uniform(-.15, .15)])
    if alive: V, N, F = skin(1.47, c, .040, r.uniform(.8, 3), t); G.add(V, N, F, ID["gene"])
    return tile(G, [(*skin(2.0, (0, 0, 0), .018, r.uniform(.8, 3), t), "skin")], alive, S, dict(skin=(.20, .98, 1.5) if alive else (.075, .78, 1.7)))
def therapy(seed, approved, S=420):
    """One therapy: a cell with a working gene, or one still waiting with a broken gene."""
    r = np.random.RandomState(seed); t = r.uniform(0, 6); G = Mesh(); nc = np.array([r.uniform(-.05, .05), 0, r.uniform(-.05, .05)]); A = rot((0, 1, 0), r.uniform(-.25, .25))
    if approved: w = Mesh(); working(w, 1., 1.75, .6 + r.uniform(0, 6), L1=2.40, R1=.44, P1=1.20, rb1=.165, rr1=.070); G.join(w, A, nc)
    else: b = Mesh(); broken(b, .1, r.uniform(0, 6)); G.join(b, A @ rot(OUT, -np.radians(32)), nc, .86)
    return tile(G, [(*skin(2.0, (0, 0, 0), .018, r.uniform(.8, 3), t), "skin"), (*skin(1.50, nc, .018, r.uniform(.8, 3), t), "nuc")], approved, S, dict(skin=(.17, .98, 1.45), nuc=(.13, .98, 1.5)) if approved else dict(skin=(.09, .85, 1.6), nuc=(.10, .85, 1.5)))
class Layer:
    """A white page of cells that goes under the words."""
    def __init__(s, W, H): s.a = np.ones((H, W, 3), np.float32)
    def put(s, im, x, y, d):                                                    # centered on x, y; d is about the width of the cell
        d = int(round(d * 4.56 / 4.12)); m = cv2.resize(im, (d, d), interpolation=cv2.INTER_AREA); x0, y0 = int(round(x - d / 2)), int(round(y - d / 2)); p = s.a[y0:y0 + d, x0:x0 + d]; p[:] = np.minimum(p, m)
    def onto(s, page): page.ax.imshow((s.a * 255 + .5).clip(0, 255).astype(np.uint8), extent=(0, page.W, page.H, 0), interpolation="none", aspect="auto", zorder=1); page.ax.set_xlim(0, page.W); page.ax.set_ylim(page.H, 0)
