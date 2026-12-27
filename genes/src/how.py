"""Lays out the three 3D pieces as one simple diagram: wide for the page, tall for phones.
Render the pieces first, each twice (an outline and the picture), at sick 1300, virus 1100 and cell 1700 pixels:
    MASK=1 python model.py sick 1300 12 out/sick-m.png && python model.py sick 1300 96 out/sick-f.png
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
def draw(W, H, title, tsize, pieces, labels, arrows, hsize, csize, out, ttop, shadow, tag=None):
    C = np.ones((H, W, 3), np.float32); box = {}
    for name, h, cx, cy in pieces:                                            # soft ellipse under each piece, then the piece itself
        p = piece(name, h); ph, pw = p.shape[:2]; x, y = round(cx - pw / 2), round(cy - ph / 2); box[name] = (x, y, pw, ph)
        s = np.zeros((H // 4, W // 4), np.float32); cv2.ellipse(s, (round(cx / 4), round(shadow[name] / 4)), (round(pw * .33 / 4), max(3, round(pw * .035 / 4))), 0, 0, 360, 1, -1, cv2.LINE_AA); s = cv2.GaussianBlur(s, (0, 0), pw * .035 / 4 + 3); s = np.clip((s - .015) / .985, 0, 1); C *= 1 - np.clip(cv2.resize(s, (W, H), interpolation=cv2.INTER_LINEAR), 0, 1)[..., None] * np.float32([.155, .125, .165])
        C[y:y + ph, x:x + pw] *= p
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI); ax = fig.add_axes([0, 0, 1, 1]); ax.imshow(np.clip(C[..., ::-1], 0, 1), interpolation="none", aspect="auto"); ax.set_xlim(-.5, W - .5); ax.set_ylim(H - .5, -.5); ax.axis("off"); px = DPI / 72
    t = ax.text(W / 2, ttop, title, ha="center", va="top", fontsize=tsize, fontweight="bold", color=INK, linespacing=1.05)
    for x, y, head, col, lines in labels:                                     # one bold word or two, then a plain line on fixed baselines
        ax.text(x, y, head, ha="center", va="baseline", fontsize=hsize, fontweight="bold", color=col)
        for k, q in enumerate(lines): ax.text(x, y + csize * px * 1.32 + k * csize * px * 1.14, q, ha="center", va="baseline", fontsize=csize, color=INK)
    for a, b, bend in arrows: ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>,head_length=6.5,head_width=3.4", connectionstyle=f"arc3,rad={bend}", color=ARROW, lw=2.4, shrinkA=0, shrinkB=0, mutation_scale=1.15, capstyle="round"))
    if tag: ax.text(*tag[:3], ha="center", va="baseline", fontsize=tag[3], color=GREEN, fontstyle="italic")
    fig.savefig(out, dpi=DPI); r = fig.canvas.get_renderer(); e = [(z.get_text()[:26], round(q.x0), round(q.x1), round(H - q.y0)) for z in ax.texts for q in [z.get_window_extent(r)]]; print(out, W, H, "| boxes", box, "| text", e); plt.close(fig)
OUT = os.environ.get("OUT", "out/"); GRAY = "#5f7268"
A, B, D = ("Disease", GRAY), ("Gene therapy", GREEN), ("Disease treated", GREEN)
draw(2400, 1350, "Gene Therapy Adds A Working Copy Of A Broken Gene", 21.8, [("sick", 560, 366, 620), ("virus", 500, 1040, 620), ("cell", 700, 1866, 612)],
     [(366, 1078, *A, ["A broken gene can’t", "make the right protein"]), (1040, 1078, *B, ["An emptied virus", "brings a working copy"]), (1826, 1078, *D, ["The working copy takes over", "and makes the protein"])],
     [((672, 620), (752, 620), 0), ((1326, 620), (1398, 620), 0)], 19, 15.2, OUT + "how-gene-therapy.png", 74, dict(sick=948, virus=930, cell=1000))
draw(2160, 2700, "Gene Therapy Adds A Working\nCopy Of A Broken Gene", 32, [("sick", 700, 530, 740), ("virus", 640, 1560, 740), ("cell", 940, 1115, 1905)],
     [(530, 1195, *A, ["A broken gene can’t", "make the right protein"]), (1560, 1195, *B, ["An emptied virus", "brings a working copy"]), (1080, 2520, *D, ["The working copy takes over and makes the protein"])],
     [((935, 740), (1150, 740), 0), ((1560, 1462), (1478, 1572), -.16)], 26, 20.5, OUT + "how-gene-therapy-phone.png", 70, dict(sick=1105, virus=1095, cell=2405))
