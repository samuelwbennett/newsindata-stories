"""Lays out the three 3D pieces as one simple diagram: wide for the page, tall for phones.
Render the pieces first, each twice (an outline and the picture), at gene 1000, virus 1100 and cell 1700 pixels:
    MASK=1 python model.py gene 1000 12 out/gene-m.png && python model.py gene 1000 96 out/gene-f.png
Times New Roman comes from the conda-forge package mscorefonts; point TIMES at its fonts folder."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, cv2, sys, os, glob
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch
for f in glob.glob(os.environ.get("TIMES", "fonts") + "/times*.ttf"): font_manager.fontManager.addfont(f)
plt.rcParams["font.family"] = "Times New Roman"
GREEN, INK, DK, ARROW, DPI = "#007a55", "#13241b", "#2f3b35", "#8fa69b", 300; SUF = sys.argv[1] if len(sys.argv) > 1 else ""
def piece(name, height):
    im = cv2.imread(f"out/{name}-f.png", cv2.IMREAD_UNCHANGED)[..., :3].astype(np.float32) / 65535; a = cv2.imread(f"out/{name}-m.png", cv2.IMREAD_UNCHANGED)[..., 3].astype(np.float32) / 65535
    m = (cv2.GaussianBlur(a, (0, 0), 2.2) > .03).astype(np.uint8); c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = np.zeros_like(m); cv2.drawContours(m, [q for q in c if cv2.contourArea(q) > 200], -1, 1, -1)
    m = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3))).astype(np.float32), (0, 0), 1.6)[..., None]; im = np.clip(im / .9965, 0, 1); im = 1 - (1 - im) * m   # pure white outside the piece
    ys, xs = np.flatnonzero(m[..., 0].max(1) > .02), np.flatnonzero(m[..., 0].max(0) > .02); im = im[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]
    k = height / im.shape[0]; return np.clip(cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC), 0, 1)
def draw(W, H, title, tsize, pieces, labels, arrows, lsize, out, ttop, shadow):
    C = np.ones((H, W, 3), np.float32); box = {}
    for name, h, cx, cy in pieces:                                            # soft ellipse under each piece, then the piece itself
        p = piece(name, h); ph, pw = p.shape[:2]; x, y = round(cx - pw / 2), round(cy - ph / 2); box[name] = (x, y, pw, ph)
        s = np.zeros((H // 4, W // 4), np.float32); cv2.ellipse(s, (round(cx / 4), round(shadow[name] / 4)), (round(pw * .33 / 4), max(3, round(pw * .035 / 4))), 0, 0, 360, 1, -1, cv2.LINE_AA); s = cv2.GaussianBlur(s, (0, 0), pw * .035 / 4 + 3); s = np.clip((s - .015) / .985, 0, 1); C *= 1 - np.clip(cv2.resize(s, (W, H), interpolation=cv2.INTER_LINEAR), 0, 1)[..., None] * np.float32([.155, .125, .165])
        C[y:y + ph, x:x + pw] *= p
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI); ax = fig.add_axes([0, 0, 1, 1]); ax.imshow(np.clip(C[..., ::-1], 0, 1), interpolation="none", aspect="auto"); ax.set_xlim(-.5, W - .5); ax.set_ylim(H - .5, -.5); ax.axis("off")
    t = ax.text(W / 2, ttop, title, ha="center", va="top", fontsize=tsize, fontweight="bold", color=INK, linespacing=1.05)
    for x, y, s in labels:
        for k, q in enumerate(s.split("\n")): ax.text(x, y + k * lsize * DPI / 72 * 1.1, q, ha="center", va="baseline", fontsize=lsize, fontweight="bold", color=INK)
    for a, b, bend in arrows: ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>,head_length=6.5,head_width=3.4", connectionstyle=f"arc3,rad={bend}", color=ARROW, lw=2.4, shrinkA=0, shrinkB=0, mutation_scale=1.15, capstyle="round"))
    fig.savefig(out, dpi=DPI); r = fig.canvas.get_renderer(); b = t.get_window_extent(r); print(out, W, H, "title", round(b.x0), round(b.x1), "| boxes", box, "| labels", [(round(q.x0), round(q.x1), round(H - q.y0)) for q in (z.get_window_extent(r) for z in ax.texts[1:])]); plt.close(fig)
T1, T2 = "A Virus Carries A Working Gene Into The Patient’s Cells", "A Virus Carries A Working Gene\nInto The Patient’s Cells"
OUT = os.environ.get("OUT", "out/")
draw(2400, 1350, T1, 21.5, [("gene", 540, 268, 645), ("virus", 615, 868, 645), ("cell", 775, 1828, 640)], [(268, 1172, "Working copy\nof the gene"), (868, 1172, "Virus emptied\nof its own genes"), (1815, 1172, "Cell makes the\nmissing protein")],
     [((448, 645), (524, 645), 0), ((1210, 645), (1300, 645), 0)], 17, OUT + "how-gene-therapy.png", 72, dict(gene=1030, virus=1042, cell=1058))
draw(2160, 2640, T2, 31, [("gene", 600, 470, 730), ("virus", 760, 1470, 730), ("cell", 960, 1105, 1845)], [(470, 1212, "Working copy\nof the gene"), (1470, 1212, "Virus emptied\nof its own genes"), (1080, 2520, "Cell makes the missing protein")],
     [((735, 730), (960, 730), 0), ((1470, 1345), (1385, 1462), -.16)], 23, OUT + "how-gene-therapy-phone.png", 70, dict(gene=1072, virus=1120, cell=2362))
