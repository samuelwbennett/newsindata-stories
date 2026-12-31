"""Charts for the story on how Americans rate 2026.
Glasses: Rasmussen Reports, 1,192 adults, Dec. 21-23, 2026, and 1,234 adults, Dec. 21-23, 2025. "Fair or not sure" is what is left after the four published answers.
Grid: YouGov, share calling the year good or great for the country, December 2024, 2025 and 2026."""
import os, sys, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from matplotlib.patches import Circle, Polygon, FancyBboxPatch
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
Y = {"2025": (6, 14, 19, 38), "2026": (5, 10, 21, 34)}                      # one of the best ever, excellent, good, poor
TOP = {k: sum(v[:3]) for k, v in Y.items()}; assert TOP == {"2025": 39, "2026": 36}
BANDS = (("One of the best ever", "#00573c", "white"), ("Excellent", "#0f8a61", "white"), ("Good", "#7cc6a6", INK), ("Fair or not sure", "#eef2f0", INK), ("Poor", "#cdd6d1", INK))
def glass(p, x, y0, w, h, vals, px, wall, names, seed):
    """a straight-sided glass, so height is exact: y0 is the 0% line, h is 100%"""
    v = list(vals[:3]) + [100 - sum(vals), vals[3]]; b = 0; rng = np.random.default_rng(seed); base = wall * 5
    p.ax.add_patch(Polygon([(x - wall, y0 + base * .1), (x + w + wall, y0 + base * .1), (x + w - w * .012, y0 + base), (x + w * .012, y0 + base)], closed=True, fc="#e3ebe7", ec="#9fb0a7", lw=wall * .55 * 72 / DPI, zorder=3))
    for (n, c, tc), q in zip(BANDS, v):
        ya, yb = y0 - h * (b + q) / 100, y0 - h * b / 100; p.box(x, ya, w, yb - ya, c, z=3); b += q
        if q != v[0] or n != BANDS[0][0]: p.line(x, yb, x + w, yb, "white", wall * .7, 4)
        t = (names.get(n, n) + (" " if "\n" not in names.get(n, n) else "\n") + f"{q}%"); p.text(x + w / 2, (ya + yb) / 2 + px * .03, t, px if q > 5 else px * .92, tc, True, "center", lh=1.08)
    for lo, hi, word in ((vals[0], vals[0] + vals[1], f"Excellent {vals[1]}%"), (vals[0] + vals[1], sum(vals[:3]), f"Good {vals[2]}%")):   # bubbles beside the words, only in the green part
        room = min(.17, (w - p.width(word, px, True)) / 2 / w - .06)
        for side in (0, 1):
            for _ in range(max(2, round((hi - lo) / 2.6))):
                r = rng.uniform(.006, .016) * w; bx = .03 + rng.uniform(0, max(.012, room)); bx = (1 - bx if side else bx) * w; by = y0 - h * rng.uniform(lo, hi) / 100; by = min(max(by, y0 - h * hi / 100 + r * 2 + wall), y0 - h * lo / 100 - r * 2 - wall)
                p.ax.add_patch(Circle((x + bx, by), r, fc="none", ec=(1, 1, 1, .8), lw=max(1, r * .28) * 72 / DPI, zorder=5))
    for xx in (x - wall / 2, x + w + wall / 2): p.line(xx, y0 - h - h * .035, xx, y0 + base * .1, "#9fb0a7", wall, 5)
def bracket(p, x, ya, yb, d, lw):
    p.line(x, ya, x + d, ya, GREEN, lw); p.line(x, yb, x + d, yb, GREEN, lw); p.line(x + d, ya - lw / 2, x + d, yb + lw / 2, GREEN, lw)
def glasses(name, W, H, title, tpx, ty, y0, h, xs, w, px, big, small, axis, tick, year, wall, names, ax):
    p = Page(W, H); p.title(title, tpx, ty); k = max(5, W / 270)
    for v in (0, 25, 50, 75, 100): y = y0 - h * v / 100; p.text(ax - tick * .45, y, f"{v}%", tick, "black", True, "right"); p.line(ax - tick * .28, y, ax, y, lw=k * .7)
    p.line(ax, y0 - h, ax, y0 + k / 2, lw=k)
    for i, (yr, x) in enumerate(zip(Y, xs)):
        glass(p, x, y0, w, h, Y[yr], px, wall, names, 7 + i); p.text(x + w / 2, y0 + wall * 5 + year * .85, yr, year, INK, True, "center")
        f = y0 - h * TOP[yr] / 100; bx = x + w + wall + small * .35; bracket(p, bx, f, y0, small * .4, k * .8); p.text(bx + small * .75, (f + y0) / 2 - big * .42, f"{TOP[yr]}%", big, GREEN, True); p.text(bx + small * .75, (f + y0) / 2 + big * .42, "good or\nbetter", small, GREEN, True, lh=1.05)
    p.save(OUT + name + ".png")
T = "Only 36% Of Americans Rate 2026 A Good Year Or Better"
ALL = {"Fair or not sure": "Fair or not sure"}
def run():
    glasses("rateyear-glasses", 1240, 1270, "Only 36% Of Americans Rate 2026\nA Good Year Or Better", 66, 84, 1130, 890, (150, 684), 334, 29, 68, 29, 23, 27, 44, 7, {"One of the best ever": "One of the best ever"}, 124)
    glasses("rateyear-glasses-phone", 1000, 1500, "Only 36% Of Americans\nRate 2026 A Good Year\nOr Better", 80, 96, 1350, 990, (122, 566), 236, 31, 64, 33, 27, 30, 50, 7, {"One of the best ever": "Best ever", "Fair or not sure": "Fair or\nnot sure"}, 106)
    glasses("rateyear-reddit", 2160, 2700, "Only 36% Of Americans Rate 2026\nA Good Year Or Better", 118, 148, 2440, 1960, (280, 1234), 586, 52, 122, 54, 42, 48, 78, 12, {}, 228)
    glasses("rateyear-lead", 2400, 1350, T, 84, 124, 1190, 950, (560, 1420), 540, 36, 104, 44, 34, 40, 58, 9, {}, 500)
G = (("All adults", 16, 24, 16), ("Republicans", 10, 49, 30), ("Democrats", 27, 6, 5))
def grid(name, W, H, title, tpx, ty, x0, top, cw, ch, gap, lab, num, head, axis):
    p = Page(W, H); p.title(title, tpx, ty)
    for j, y in enumerate(("2024", "2025", "2026")): p.text(x0 + j * (cw + gap) + cw / 2, top - head * .85, y, head, INK, True, "center")
    for i, r in enumerate(G):
        y = top + i * (ch + gap); p.text(x0 - lab * .6, y + ch / 2, r[0], lab, INK, True, "right")
        for j, v in enumerate(r[1:]):
            c = mix("#edf3f0", "#00704e", (v / 50) ** .85); x = x0 + j * (cw + gap); p.box(x, y, cw, ch, c, r=ch * .06); p.text(x + cw / 2, y + ch / 2 + num * .02, f"{v}%", num, "white" if v >= 40 else INK, True, "center")
    p.text(x0 + (3 * cw + 2 * gap) / 2, top + 3 * (ch + gap) + axis * .95, "PERCENT CALLING THE YEAR GOOD OR GREAT", axis, "black", True, "center"); p.text(x0 + (3 * cw + 2 * gap) / 2, top + 3 * (ch + gap) + axis * 2.15, "FOR THE COUNTRY", axis, "black", True, "center"); p.save(OUT + name + ".png")
def run2():
    t = "The Share Calling It A Good Year\nFor The Country Fell Back To 16%"
    grid("rateyear-country", 1240, 960, t, 62, 80, 330, 262, 276, 180, 12, 38, 72, 40, 26)
    grid("rateyear-country-phone", 1000, 1090, "The Share Calling It\nA Good Year For The\nCountry Fell Back To 16%", 76, 94, 286, 398, 220, 176, 12, 40, 70, 44, 29)
    grid("rateyear-country-wide", 2400, 1350, "The Share Calling It A Good Year For The Country Fell Back To 16%", 76, 124, 640, 268, 520, 268, 18, 62, 118, 60, 40)
if __name__ == "__main__": run(); run2()
