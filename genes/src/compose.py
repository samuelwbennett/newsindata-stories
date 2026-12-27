"""Puts the rendered strands on a matplotlib chart: 7.2 x 9 in at 300 dpi (2160 x 2700, 4:5 for Reddit)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, cv2, sys
from matplotlib.patheffects import withStroke
from data import T, CDS, SENT
plt.rcParams["font.family"] = "Liberation Serif"
GREEN, INK, MUTED, DK, LINE, GHOST = "#007a55", "#13241b", "#5f7268", "#2f3b35", "#e3e9e6", "#a3b4ac"
ROW, PPU, DPI, WP, HP = 1.095, 96, 300, 2160, 2700; n = len(T); HT = n * ROW + .1; NAMES, LEFT, BOT = 282, 912, 150
fig = plt.figure(figsize=(WP / DPI, HP / DPI), dpi=DPI, facecolor="white"); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, WP); ax.set_ylim(0, HP); ax.axis("off")
X = lambda v: LEFT + v * PPU                                                # thousands of letters to pixels
TOP = BOT + HT * PPU; Y = lambda i: TOP - (.05 + (i + .5) * ROW) * PPU       # centre of each row
pt = lambda px: px * 72 / DPI; halo = lambda w: [withStroke(linewidth=w, foreground="white")]
RIGHT = X(11.2)
for v in range(2, 12, 2): ax.plot([X(v)] * 2, [BOT, TOP], color=LINE, lw=.9, zorder=0)
ax.plot([X(4.7)] * 2, [BOT, TOP + 6], color=DK, lw=1.25, ls=(0, (4, 3)), zorder=1)

# the rendered strands, with a tight soft shadow made from their own outline
im = cv2.imread("out/strands.png", cv2.IMREAD_UNCHANGED); h, w = im.shape[:2]; a = im[..., 3]
pad = 40; al = cv2.copyMakeBorder(a, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=0)
def shade(dx, dy, blur, k): return cv2.GaussianBlur(cv2.warpAffine(al, np.float32([[1, 0, dx], [0, 1, dy]]), (al.shape[1], al.shape[0])), (0, 0), blur).astype(np.float32) / 255 * k
sh = 1 - (1 - shade(5, 9, 8, .30)) * (1 - shade(2, 4, 3, .16)); sh[:, :pad] = 0
S = np.zeros((*al.shape, 4), np.float32); S[..., 0:3] = (.075, .14, .105); S[..., 3] = sh
y0 = TOP - .05 * PPU + .05 * PPU
ax.imshow(S, extent=(X(0) - pad, X(0) + w + pad, TOP - h - pad, TOP + pad), zorder=2, interpolation="none", aspect="auto")
ax.imshow(cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA), extent=(X(0), X(0) + w, TOP - h, TOP), zorder=4, interpolation="none", aspect="auto")

# parts left out of a gene: the same helix as an empty outline
R, RB, RR = .285, .068, .031
def outline(x0, x1, y, marks):
    ph = lambda x, g: 2 * np.pi * (x + g) + .35 + np.pi / 4; xs = np.linspace(x0, x1, max(8, int((x1 - x0) * 400))); wd = 2 * RB * PPU - 3
    for up in (False, True):
        for g in (0, .42):
            zz = np.sin(ph(xs, g)); m = (zz >= -.02) if up else (zz <= .02); k = np.flatnonzero(np.diff(np.r_[False, m, False].astype(int)))
            for s, e in zip(k[::2], k[1::2]):
                if e - s < 4: continue
                px, py, z = X(xs[s:e]), y + R * np.cos(ph(xs[s:e], g)) * PPU, 3.4 if up else 3
                ax.plot(px, py, color=GHOST, lw=pt(wd + 5), zorder=z, solid_capstyle="round"); ax.plot(px, py, color="white", lw=pt(wd), zorder=z + .01, solid_capstyle="round")
        if not up:
            for x in marks:
                if x0 - .03 <= x <= x1 + .03: ax.plot([X(x)] * 2, [y + R * np.cos(ph(x, g)) * PPU for g in (0, .42)], color=GHOST, lw=pt(2.6), zorder=3.2, solid_capstyle="butt")
seen, last = [], None
for i, (drug, g, dis, vec, t) in enumerate(T):
    y = Y(i); new = g not in seen; seen += [g] * new; c = GREEN if new else "#6d8278"
    if t.year != last:
        ax.text(40, y, str(t.year), ha="left", va="center", fontsize=14, fontweight="bold", color=INK)
        if last: ax.plot([40, RIGHT + 44], [y + ROW * PPU / 2] * 2, color=LINE, lw=1, zorder=0)
        last = t.year
    if new: ax.text(258, y, str(len(seen)), ha="right", va="center", fontsize=15.5, fontweight="bold", color=GREEN)
    ax.text(NAMES, y + 21, dis, ha="left", va="center", fontsize=10.8, fontweight="bold", color=INK); ax.text(NAMES, y - 25, f"{g} · {drug}", ha="left", va="center", fontsize=9.8, color=MUTED)
    note = {"COL7A1": "needs a larger virus", "OTOF": "split between two viruses", "F8": "part left out so it fits"}.get(g); e = X(CDS[g] / 1000) + 20
    ax.text(e, y + (20 if note else 0), f"{CDS[g]:,}", ha="left", va="center", fontsize=12, fontweight="bold", color=c, zorder=7, path_effects=halo(3.4))
    if note: ax.text(e, y - 24, note, ha="left", va="center", fontsize=10, color=DK, zorder=7, path_effects=halo(3))
    if SENT[g] < CDS[g]:                                                    # empty outline with a clean gap for its label
        a, b, marks = SENT[g] / 1000 + .1, CDS[g] / 1000 - RB, [(k + .5) / 10 for k in range(round(SENT[g] / 100), round(CDS[g] / 100))]
        if g == "DMD":
            w = ax.text(X((a + b) / 2), y, "left out so it fits", ha="center", va="center", fontsize=11, color=DK, zorder=8).get_window_extent(fig.canvas.get_renderer())
            outline(a, (w.x0 - 20 - LEFT) / PPU, y, marks); outline((w.x1 + 20 - LEFT) / PPU, b, y, marks)
        else: outline(a, b, y, marks)
ax.plot([X(0) - 5] * 2, [BOT, TOP], color="black", lw=2.4, zorder=6, solid_capstyle="projecting"); ax.plot([X(0) - 5, RIGHT], [BOT] * 2, color="black", lw=2.4, zorder=6, solid_capstyle="projecting")
for v in range(0, 12, 2): ax.text(X(v), BOT - 16, f"{v * 1000:,}", ha="center", va="top", fontsize=11, fontweight="bold", color="black")
ax.text((X(0) + RIGHT) / 2, BOT - 74, "LETTERS OF DNA THAT CODE FOR THE PROTEIN", ha="center", va="top", fontsize=10, fontweight="bold", color="black")
ax.text(X(4.7), TOP + 14, "the most-used virus holds about 4,700", ha="center", va="bottom", fontsize=10.6, color=DK, style="italic")
ax.text(258, TOP + 10, "genes\nso far", ha="right", va="bottom", fontsize=10, color=GREEN, fontweight="bold", linespacing=.95)
t1 = ax.text(1080, 2664, "The FDA Has Approved Working Copies\nOf 15 Genes, Up From One In 2017", ha="center", va="top", fontsize=25, fontweight="bold", color=INK, linespacing=1.02)
ax.text(1080, 2424, "All 19 therapies that supply a gene for an inherited disease, drawn to scale", ha="center", va="top", fontsize=13, color=MUTED)
ax.text(1080, 2362, "Each rung is 100 letters of DNA, and one full twist is 1,000", ha="center", va="top", fontsize=13, color=MUTED)
rr = fig.canvas.get_renderer(); la = ax.text(0, 2290, "Green: first therapy for a gene", ha="left", va="top", fontsize=12.4, color=GREEN, fontweight="bold"); lb = ax.text(0, 2290, "Gray: later therapy for the same gene", ha="left", va="top", fontsize=12.4, color="#6d8278", fontweight="bold")
wa, wb = la.get_window_extent(rr).width, lb.get_window_extent(rr).width; x0 = 1080 - (wa + 52 + wb) / 2; la.set_x(x0); lb.set_x(x0 + wa + 52)
out = sys.argv[1] if len(sys.argv) > 1 else "out/genes.png"; fig.savefig(out, dpi=DPI, facecolor="white")
r = fig.canvas.get_renderer(); off = [(round(b.x0), round(b.x1), x.get_text()[:34]) for x in ax.texts for b in [x.get_window_extent(r)] if b.x0 < 24 or b.x1 > WP - 24]; over = [(round(b.x1), x.get_text()) for x in ax.texts for b in [x.get_window_extent(r)] if abs(x.get_position()[0] - NAMES) < 1 and b.x1 > X(0) - 14]
print("saved", out, "TOP", round(TOP), "too near an edge:", off, "names reaching the axis:", over)
