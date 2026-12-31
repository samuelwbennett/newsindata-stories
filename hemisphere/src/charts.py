"""Charts for the story on the Western Hemisphere. Data: YouGov daily questions of U.S. adults: dominant power, 2,177 adults, Dec. 29, 2026; attacks on Cuba, 3,891 adults, Dec. 28, 2026.
The globe is Natural Earth 1:50m, seen from straight above 90 degrees west."""
import os, sys, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from matplotlib.patches import Wedge, Circle, PathPatch
from matplotlib.path import Path
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"; NE = os.environ.get("NE50", "ne_50m_admin_0_countries.geojson")
YES, UNS, NO = GREEN, "#d3dbd6", "#4c5b53"
ALL = (46, 30, 24)                                                                                      # yes, not sure, no
PARTY = (("Republicans", 75, 21, 4), ("Independents", 34, 36, 30), ("Democrats", 29, 32, 39)); assert all(sum(r[1:]) in (99, 100, 101) for r in PARTY)
CUBA = (("All adults", 46, 26), ("Republicans", 75, 54), ("Independents", 34, 18), ("Democrats", 29, 4))   # wants dominance, approves of the attacks (strongly plus somewhat)
def globe(p, cx, cy, R, lon0=-88, lat0=14):
    import json
    from shapely.geometry import shape, Polygon, Point
    from shapely.ops import transform
    import pyproj
    crs = pyproj.CRS.from_proj4(f"+proj=ortho +lat_0={lat0} +lon_0={lon0} +ellps=WGS84"); aeqd = pyproj.CRS.from_proj4(f"+proj=aeqd +lat_0={lat0} +lon_0={lon0} +ellps=WGS84"); A = pyproj.Transformer.from_crs(4326, aeqd, always_xy=True); O = pyproj.Transformer.from_crs(4326, crs, always_xy=True); E = 6378137.0
    p.ax.add_patch(Circle((cx, cy), R, fc="#f4f8f6", ec="none", zorder=2)); back = pyproj.Transformer.from_crs(aeqd, 4326, always_xy=True); HEM = Point(0, 0).buffer(E * np.pi / 2 * .985, 256)
    def ring(c): x, y = np.asarray(c).T[:2]; lo, la = back.transform(x, y); X, Y = O.transform(lo, la); return np.column_stack([cx + X / E * R, cy - Y / E * R])
    for lon in range(-180, 180, 15): graticule(p, [(lon, q) for q in np.arange(-89, 89.5, 1)], O, cx, cy, R, E)
    for lat in range(-75, 90, 15): graticule(p, [(q, lat) for q in np.arange(-180, 180.5, 1)], O, cx, cy, R, E)
    for f in json.load(open(NE))["features"]:
        g = shape(f["geometry"]); us = f["properties"]["ADMIN"] == "United States of America"; V, C = [], []
        for q in getattr(g, "geoms", [g]):
            q = Polygon(q.segmentize(1.).exterior.coords); x, y = A.transform(*np.asarray(q.exterior.coords).T[:2]); ok = np.isfinite(x) & np.isfinite(y)
            if ok.sum() < 4 or np.hypot(x, y).min() > E * np.pi / 2: continue
            h = Polygon(np.column_stack([x[ok], y[ok]])).buffer(0).intersection(HEM)
            for u in getattr(h, "geoms", [h]):
                if u.geom_type != "Polygon" or u.is_empty or np.hypot(*np.asarray(u.exterior.coords).T).max() > E * 2.2: continue
                r = ring(u.exterior.coords); V += r.tolist(); C += [Path.MOVETO] + [Path.LINETO] * (len(r) - 2) + [Path.CLOSEPOLY]
        if V: p.ax.add_patch(PathPatch(Path(V, C), fc="#9fcdb8" if us else "#d9e6df", ec="white", lw=R * .0026 * 72 / DPI, zorder=3))
    p.ax.add_patch(Circle((cx, cy), R, fc="none", ec="#c3d1ca", lw=R * .006 * 72 / DPI, zorder=4))
def graticule(p, pts, O, cx, cy, R, E):
    X, Y = O.transform(*np.asarray(pts, float).T); ok = np.isfinite(X); X = np.where(ok, X, np.nan); Y = np.where(ok, Y, np.nan); p.ax.plot(cx + X / E * R, cy - Y / E * R, color="#e3ece7", lw=R * .0028 * 72 / DPI, zorder=2.5)
def ring_chart(p, cx, cy, R, w, num, lab, wide=False):
    a = 0
    for v, c, n in zip(ALL, (YES, UNS, NO), ("Yes", "Not sure", "No")):
        t0, t1 = -90 + a * 3.6, -90 + (a + v) * 3.6; p.ax.add_patch(Wedge((cx, cy), R + w, t0 + .55, t1 - .55, width=w, fc=c, ec="none", zorder=4)); m = np.radians((t0 + t1) / 2); a += v
        d = R + w + num * .55; x, y = cx + d * np.cos(m), cy + d * np.sin(m); ha = "left" if np.cos(m) > .25 else "right" if np.cos(m) < -.25 else "center"; y += num * .5 if np.sin(m) > .5 else -num * .1 if np.sin(m) < -.5 else 0
        p.text(x, y - lab * .55, f"{v}%", num, GREEN if n == "Yes" else INK, True, ha); p.text(x, y + num * .5 + lab * .1, n, lab, GREEN if n == "Yes" else INK, True, ha)
def bars(p, x0, x1, y, bh, pitch, lab, num, key=True, names=None):
    W = x1 - x0
    if key:
        for t, x, ha, c in (("Yes", x0, "left", GREEN), ("No", x1, "right", INK)): p.text(x, y - bh * .5 - lab * .75, t, lab, c, True, ha)
        p.text(x0 + W * .60, y - bh * .5 - lab * .75, "Not sure", lab, INK, True, "center") if False else None
    for i, r in enumerate(PARTY):
        yy = y + i * pitch; x = x0; tot = sum(r[1:]); p.text(x0 - lab * .55, yy, r[0], lab, INK, True, "right")
        for v, c, tc in zip(r[1:], (YES, UNS, NO), ("white", INK, "white")):
            w = W * v / tot; p.box(x, yy - bh / 2, w - W * .004, bh, c); (p.text(x + w / 2 - W * .002, yy + num * .02, f"{v}%", num, tc, True, "center") if v > 9 else p.text(x + w + num * .25, yy + num * .02, f"{v}%", num, INK, True)); x += w
def key_row(p, cx, y, px):
    items = (("Yes", YES), ("Not sure", UNS), ("No", NO)); ws = [px * 1.05 + p.width(t, px, True) for t, _ in items]; gap = px * 1.6; x = cx - (sum(ws) + gap * 2) / 2
    for (t, c), w in zip(items, ws): p.box(x, y - px * .36, px * .72, px * .72, c); p.text(x + px * 1.02, y, t, px, INK, True); x += w + gap
def reddit():
    p = Page(2160, 2700); p.title("Americans Say 46% To 24% That The U.S.\nShould Be The Dominant Power In\nThe Western Hemisphere", 100, 134); globe(p, 1080, 1150, 520); ring_chart(p, 1080, 1150, 560, 96, 150, 62)
    key_row(p, 1080, 2052, 54); bars(p, 560, 1960, 2190, 124, 170, 60, 62, False); p.save(OUT + "hemisphere-reddit.png")
def desk():
    p = Page(1240, 1500); p.title("Americans Say 46% To 24% That The U.S.\nShould Be The Dominant Power In\nThe Western Hemisphere", 55, 74); globe(p, 620, 632, 282); ring_chart(p, 620, 632, 304, 52, 82, 35); key_row(p, 620, 1122, 31); bars(p, 316, 1140, 1204, 74, 98, 34, 35, False); p.save(OUT + "hemisphere-globe.png")
def phone():
    p = Page(1000, 1560); p.title("Americans Say 46% To 24%\nThat The U.S. Should Be\nThe Dominant Power In The\nWestern Hemisphere", 74, 92); globe(p, 484, 700, 218); ring_chart(p, 484, 700, 236, 44, 74, 40); key_row(p, 500, 1150, 38); bars(p, 288, 916, 1250, 82, 106, 38, 38, False); p.save(OUT + "hemisphere-globe-phone.png")
def lead():
    p = Page(2400, 1350); p.title("Americans Say 46% To 24% That The U.S. Should Be\nThe Dominant Power In The Western Hemisphere", 82, 126); globe(p, 620, 800, 330); ring_chart(p, 620, 800, 356, 62, 96, 46); key_row(p, 1860, 520, 48); bars(p, 1650, 2260, 680, 118, 168, 48, 50, False); p.save(OUT + "hemisphere-lead.png")
def grid(name, W, H, title, tpx, ty, x0, top, cw, ch, gap, lab, num, head, axis):
    p = Page(W, H); p.title(title, tpx, ty)
    for j, y in enumerate(("Want the U.S.\nto be dominant", "Approve of the\nattacks on Cuba")): p.text(x0 + j * (cw + gap) + cw / 2, top - head * 1.35, y, head, INK, True, "center", lh=1.06)
    for i, r in enumerate(CUBA):
        y = top + i * (ch + gap); p.text(x0 - lab * .6, y + ch / 2, r[0], lab, INK, True, "right")
        for j, v in enumerate(r[1:]):
            c = mix("#edf3f0", "#00704e", (v / 75) ** .9); x = x0 + j * (cw + gap); p.box(x, y, cw, ch, c, r=ch * .06); p.text(x + cw / 2, y + ch / 2 + num * .02, f"{v}%", num, "white" if v >= 50 else INK, True, "center")
    p.text(x0 + (2 * cw + gap) / 2, top + 4 * (ch + gap) + axis * .95, "PERCENT OF U.S. ADULTS", axis, "black", True, "center"); p.save(OUT + name + ".png")
def cuba():
    grid("hemisphere-cuba", 1240, 1090, "Fewer Americans Approve Of The Attacks\nOn Cuba Than Want A Dominant U.S.", 58, 78, 330, 300, 420, 164, 12, 38, 70, 36, 26)
    grid("hemisphere-cuba-phone", 1000, 1280, "Fewer Americans Approve\nOf The Attacks On Cuba\nThan Want A Dominant U.S.", 74, 92, 290, 440, 338, 170, 12, 40, 72, 40, 30)
    grid("hemisphere-cuba-wide", 2400, 1350, "Fewer Americans Approve Of The Attacks On Cuba\nThan Want A Dominant U.S.", 80, 118, 700, 420, 720, 190, 16, 58, 100, 52, 38)
if __name__ == "__main__": [f() for f in (reddit, desk, phone, lead, cuba)]
