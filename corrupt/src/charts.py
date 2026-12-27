"""Charts for the congressional stock trading story. Data: Marquette Law School Poll crosstabs, Dec. 2-9, 2026 (party groups include people who lean toward a party)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
# label, short label for phones, all adults, Republicans, independents, Democrats
ROWS = [("Members of Congress trading\nstocks while in office", "Members of Congress\ntrading stocks", 71, 72, 48, 76),
        ("Pardons for supporters\nof the president", "Pardons for the\npresident’s supporters", 59, 34, 56, 82),
        ("The Trump family making $2 billion\nduring Trump’s second term", "The Trump family\nmaking $2 billion", 56, 25, 53, 85),
        ("Large campaign contributions\nfrom wealthy individuals", "Large campaign\ncontributions", 54, 42, 45, 66),
        ("People receiving benefits\nthey are not entitled to", "People getting benefits\nthey’re not entitled to", 53, 78, 39, 35),
        ("Justice Department investigations\nof political opponents", "Justice Department\ninvestigating opponents", 45, 32, 28, 62),
        ("Tax credits or other incentives\nto help companies grow", "Tax credits or other\ncompany incentives", 30, 22, 30, 36),
        ("An attempt to impeach Defense\nSecretary Pete Hegseth", "An attempt to impeach\nPete Hegseth", 22, 38, 10, 10)]
for r in ROWS: assert r[2] == max(x[2] for x in ROWS[ROWS.index(r):])            # sorted by all adults
COLS = [("Republicans", 412), ("Independents", 128), ("Democrats", 466)]
def shade(v):                                                                      # green when more than half say yes, gray when fewer do
    c = mix("#93cfb5", "#005a3e", (v - 50) / 35) if v > 50 else mix("#eef2f0", "#b1beb7", (v - 10) / 38)
    return c, ("white" if v >= 62 else INK)
def grid(name, W, H, title, tpx, tyy, left, top, cw, ch, gap, lab, num, head, narrow=False, axis=26, foot=True, one=False):
    p = Page(W, H); p.title(title, tpx, tyy); x0 = W - left["r"] - 3 * cw - 2 * gap
    for j, (c, n) in enumerate(COLS):
        x = x0 + j * (cw + gap) + cw / 2; p.text(x, top - gap * .75 - head * 1.78, c, head, INK, True, "center"); p.text(x, top - gap * .75 - head * .74, f"{n} people", head * .84, MUTED, False, "center")
    for i, r in enumerate(ROWS):
        y = top + i * (ch + gap); L = r[1] if narrow else (r[0].replace("\n", " ") if one else r[0]); k = L.count("\n") + 1; lh = 1.1
        h = k * lab * lh + lab * 1.0; y1 = y + ch / 2 - h / 2 + (k * lab * lh) / 2
        p.text(left["l"], y1, L, lab, INK, True, lh=lh); p.text(left["l"], y + ch / 2 + h / 2 - lab * .42, f"{r[2]}% of all adults", lab * .86, MUTED)
        for j, v in enumerate(r[3:]):
            c, t = shade(v); x = x0 + j * (cw + gap); p.box(x, y, cw, ch, c, r=min(cw, ch) * .07); p.text(x + cw / 2, y + ch / 2 + num * .02, str(v), num, t, True, "center")
        if i < 7: p.line(left["l"], y + ch + gap / 2, x0 - gap * 2, y + ch + gap / 2, LINE, 2, 1)
    p.box(x0 - gap * .75, top - gap * .75, 3 * cw + 3.5 * gap, ch + 1.5 * gap, "none", r=min(cw, ch) * .1, edge=INK, lw=max(4, gap * .42), z=7)
    yb = top + 8 * (ch + gap); xc = x0 + (3 * cw + 2 * gap) / 2; p.text(xc, yb + axis * .95, "PERCENT WHO CALL IT CORRUPTION", axis, "black", True, "center"); p.text(xc, yb + axis * 2.15, "green marks more than half", axis * 1.06, DK, False, "center")
    p.save(OUT + name + ".png")
T = "Both Parties Call Stock Trading\nIn Congress Corruption"
grid("corrupt-grid", 1240, 1490, T, 58, 80, dict(l=36, r=36), 282, 172, 130, 10, 30, 52, 27, axis=23)
grid("corrupt-grid-phone", 1000, 1690, "Both Parties Call Stock\nTrading In Congress\nCorruption", 74, 92, dict(l=24, r=24), 392, 168, 138, 10, 36, 60, 30, narrow=True, axis=27)
grid("corrupt-reddit", 2160, 2700, T, 112, 152, dict(l=70, r=64), 500, 312, 240, 18, 54, 100, 50, axis=43)
grid("corrupt-lead", 2400, 1350, "Both Parties Call Stock Trading In Congress Corruption", 88, 112, dict(l=80, r=80), 268, 262, 106, 12, 40, 60, 40, axis=32, one=True)
AGE = [("18 to 29", 54, 180), ("30 to 44", 64, 278), ("45 to 59", 74, 231), ("60 and older", 83, 317)]
def age(name, W, H, title, tpx, ty, L, top, bot, bw, lab, num, axis):
    p = Page(W, H); p.title(title, tpx, ty); y = lambda v: bot - (bot - top) * v / 100; R = W - 40; step = (R - L) / 4
    for v in (25, 50, 75, 100): p.line(L, y(v), R, y(v), LINE, 2, 1)
    for v in (0, 25, 50, 75, 100): p.text(L - lab * .45, y(v), f"{v}%", lab * .92, "black", True, "right")
    for i, (a, v, n) in enumerate(AGE):
        x = L + step * (i + .5); p.box(x - bw / 2, y(v), bw, bot - y(v), GREEN if i == 3 else GRAY); p.text(x, y(v) - num * .62, f"{v}%", num, GREEN if i == 3 else INK, True, "center"); p.text(x, bot + lab * .95, a, lab, "black", True, "center")
    p.line(L, top - 6, L, bot + 2.5, lw=5); p.line(L - 2.5, bot, R, bot, lw=5); p.text((L + R) / 2, bot + lab * 2.35, "PERCENT WHO CALL CONGRESSIONAL STOCK TRADING CORRUPTION, BY AGE", axis, "black", True, "center"); p.save(OUT + name + ".png")
A = "Older Americans Are Likelier To Call\nStock Trading In Congress Corrupt"
age("corrupt-age", 1240, 960, A, 54, 72, 118, 236, 806, 176, 33, 46, 22)
p2 = "Older Americans Are Likelier\nTo Call Stock Trading In\nCongress Corrupt"
def phone_age():
    W, H, L, top, bot, lab, num, bw = 1000, 1120, 124, 344, 922, 40, 56, 160
    p = Page(W, H); p.title(p2, 70, 86); y = lambda v: bot - (bot - top) * v / 100; R = W - 24; step = (R - L) / 4
    for v in (25, 50, 75, 100): p.line(L, y(v), R, y(v), LINE, 2, 1)
    for v in (0, 25, 50, 75, 100): p.text(L - 16, y(v), f"{v}%", 36, "black", True, "right")
    for i, (a, v, n) in enumerate(AGE):
        x = L + step * (i + .5); p.box(x - bw / 2, y(v), bw, bot - y(v), GREEN if i == 3 else GRAY); p.text(x, y(v) - num * .62, f"{v}%", num, GREEN if i == 3 else INK, True, "center"); p.text(x, bot + 38, a.replace(" and older", "+"), lab, "black", True, "center")
    p.line(L, top - 6, L, bot + 3, lw=6); p.line(L - 3, bot, R, bot, lw=6); p.text((L + R) / 2 - 30, bot + 126, "PERCENT WHO CALL CONGRESSIONAL\nSTOCK TRADING CORRUPTION, BY AGE", 30, "black", True, "center"); p.save(OUT + "corrupt-age-phone.png")
phone_age()
