"""Shared drawing helpers: matplotlib on a pixel grid, real Times New Roman, no subtitles, greens and grays."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, os, glob
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, Rectangle
for f in glob.glob(os.environ.get("TIMES", "fonts") + "/times*.ttf"): font_manager.fontManager.addfont(f)   # conda-forge package mscorefonts
assert "times" in os.path.basename(font_manager.findfont("Times New Roman", fallback_to_default=False)).lower()
plt.rcParams.update({"font.family": "Times New Roman", "axes.unicode_minus": True})
GREEN, INK, MUTED, DK, GRAY, LINE = "#007a55", "#13241b", "#5f7268", "#2f3b35", "#c5cec9", "#e3e9e6"
DPI = 200
def rgb(h): return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
def mix(a, b, t): return tuple(x + (y - x) * max(0, min(1, t)) for x, y in zip(rgb(a), rgb(b)))
class Page:
    """A canvas measured in pixels from the top left."""
    def __init__(s, W, H):
        s.W, s.H = W, H; s.fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI, facecolor="white"); s.ax = s.fig.add_axes([0, 0, 1, 1]); s.ax.set_xlim(0, W); s.ax.set_ylim(H, 0); s.ax.axis("off"); s.t = []
    def text(s, x, y, w, px, color=INK, bold=False, ha="left", va="center", lh=1.12, italic=False):
        lines = w.split("\n"); n = len(lines); out = []
        for i, q in enumerate(lines):
            yy = y + (i - (n - 1) / 2) * px * lh if va == "center" else y + i * px * lh
            out.append(s.ax.text(x, yy, q, ha=ha, va="center" if va == "center" else "baseline", fontsize=px * 72 / DPI, color=color, fontweight="bold" if bold else "normal", fontstyle="italic" if italic else "normal", zorder=6))
        s.t += out; return out
    def width(s, w, px, bold=False):
        t = s.ax.text(0, 0, w, fontsize=px * 72 / DPI, fontweight="bold" if bold else "normal"); b = t.get_window_extent(s.fig.canvas.get_renderer()).width; t.remove(); return b
    def title(s, w, px, y):                                                       # one sentence, centered, on its own
        for i, q in enumerate(w.split("\n")): s.text(s.W / 2, y + i * px * 1.12, q, px, INK, True, "center", "top")
    def line(s, x0, y0, x1, y1, color="black", lw=5, z=5): s.ax.plot([x0, x1], [y0, y1], color=color, lw=lw * 72 / DPI, zorder=z, solid_capstyle="butt")
    def box(s, x, y, w, h, color, r=0, edge=None, lw=0, z=3):
        s.ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=color, ec=edge or "none", lw=lw * 72 / DPI, zorder=z) if r else Rectangle((x, y), w, h, fc=color, ec=edge or "none", lw=lw * 72 / DPI, zorder=z))
    def save(s, path):
        r = s.fig.canvas.get_renderer(); bad = []
        for t in s.t:
            b = t.get_window_extent(r)
            if b.x0 < 14 or b.x1 > s.W - 14 or b.y0 < 6 or b.y1 > s.H - 6: bad.append((t.get_text()[:30], round(b.x0), round(b.x1), round(s.H - b.y1), round(s.H - b.y0)))
        s.fig.savefig(path, dpi=DPI, facecolor="white"); plt.close(s.fig); print(os.path.basename(path), s.W, "x", s.H, "| outside:", bad or "none")
