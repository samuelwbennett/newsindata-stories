"""Charts for the most urgent issue story. Data: Quinnipiac University Poll question 22, Dec. 10-14, 2026, registered voters; Marquette Law School Poll, Dec. 2-9, 2026, adults."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
# issue, all voters, Republicans, independents, Democrats (0 means less than half a percent)
ISS = [("Corruption in government", 23, 22, 24, 20), ("Cost of living", 18, 14, 20, 20), ("The economy", 18, 21, 14, 20), ("State of democracy", 10, 11, 9, 12), ("Immigration", 9, 15, 11, 2), ("Health care", 7, 5, 6, 8), ("Artificial intelligence", 4, 3, 6, 4), ("International conflicts", 2, 3, 2, 2), ("Climate change", 2, 0, 2, 5), ("Gun violence", 2, 0, 1, 4)]
def bars(name, W, H, title, tpx, ty, L, R, top, pitch, bh, lab, num, axis, tick):
    p = Page(W, H); p.title(title, tpx, ty); x = lambda v: L + (R - L) * v / 25; bot = top + pitch * len(ISS)
    for v in (5, 10, 15, 20, 25): p.line(x(v), top - pitch * .12, x(v), bot, LINE, 2, 1)
    for i, r in enumerate(ISS):
        y = top + pitch * (i + .5); g = i == 0; p.box(L, y - bh / 2, x(r[1]) - L, bh, GREEN if g else GRAY); p.text(L - lab * .5, y, r[0], lab, GREEN if g else INK, True, "right"); p.text(x(r[1]) + num * .32, y, f"{r[1]}%", num, GREEN if g else INK, True)
    k = max(5, W / 270); p.line(L, top - pitch * .12, L, bot + k / 2, lw=k); p.line(L - k / 2, bot, R, bot, lw=k)
    for v in (0, 5, 10, 15, 20, 25): p.text(x(v), bot + tick * .95, f"{v}%", tick, "black", True, "center")
    p.text((L + R) / 2, bot + tick * 2.25, "PERCENT OF REGISTERED VOTERS", axis, "black", True, "center"); p.save(OUT + name + ".png")
T = "Corruption Topped Voters’ List\nOf The Most Urgent Issues"
bars("urgent-bars", 1240, 1130, T, 58, 80, 424, 1176, 200, 78, 54, 33, 34, 23, 27)
bars("urgent-bars-phone", 1000, 1330, "Corruption Topped\nVoters’ List Of The\nMost Urgent Issues", 78, 96, 446, 900, 330, 86, 60, 36, 40, 29, 33)
bars("urgent-reddit", 2160, 2700, T, 112, 152, 740, 2060, 372, 206, 144, 60, 66, 44, 50)
bars("urgent-lead", 2400, 1350, "Corruption Topped Voters’ List Of The Most Urgent Issues", 84, 116, 700, 2290, 186, 101, 70, 48, 50, 34, 38)
def grid(name, W, H, title, tpx, ty, l, r, top, cw, ch, gap, lab, num, head, axis):
    p = Page(W, H); p.title(title, tpx, ty); x0 = W - r - 3 * cw - 2 * gap
    for j, c in enumerate(("Republicans", "Independents", "Democrats")): p.text(x0 + j * (cw + gap) + cw / 2, top - head * .85, c, head, INK, True, "center")
    for i, q in enumerate(ISS):
        y = top + i * (ch + gap); p.text(l, y + ch / 2, q[0], lab, GREEN if i == 0 else INK, True)
        for j, v in enumerate(q[2:]):
            c = mix("#eef2f0", "#b7c4bd", v / 12) if v < 13 else mix("#93cfb5", "#00704e", (v - 13) / 10); x = x0 + j * (cw + gap); p.box(x, y, cw, ch, c, r=min(cw, ch) * .08); p.text(x + cw / 2, y + ch / 2 + num * .02, str(v) if v else "<1", num, "white" if v >= 18 else INK, True, "center")
        if i < 9: p.line(l, y + ch + gap / 2, x0 - gap * 2, y + ch + gap / 2, LINE, 2, 1)
    p.text(x0 + (3 * cw + 2 * gap) / 2, top + 10 * (ch + gap) + axis * .95, "PERCENT WHO CHOSE EACH ISSUE", axis, "black", True, "center"); p.save(OUT + name + ".png")
G = "Corruption Ranks First Or Ties\nFor First In Both Parties"
grid("urgent-party", 1240, 1330, G, 58, 80, 36, 36, 262, 214, 88, 10, 33, 42, 30, 24)
grid("urgent-party-phone", 1000, 1560, "Corruption Ranks First\nOr Ties For First In\nBoth Parties", 76, 94, 22, 20, 392, 174, 100, 9, 34, 50, 30, 28)
TWO = [("Quinnipiac poll of registered voters", [("Corruption", 23), ("Cost of living", 18), ("The economy", 18)]), ("Marquette poll of all adults", [("Inflation and cost of living", 35), ("Corruption", 15), ("The economy", 12)])]
def two(name, W, H, title, tpx, ty, L, R, top, block, pitch, bh, lab, num, head, axis, tick, wrap=False):
    p = Page(W, H); p.title(title, tpx, ty); x = lambda v: L + (R - L) * v / 40; end = top + block * 2 - (block - pitch * 3) + 0
    for v in (10, 20, 30, 40): p.line(x(v), top - pitch * .1, x(v), end, LINE, 2, 1)
    for b, (h, rows) in enumerate(TWO):
        y0 = top + b * block; p.text(L, y0 - head * .8, h, head, INK, True) if not b else (p.box(L + 4, y0 - head * 1.5, R - L, head * 1.4, "white", z=4), p.text(L + head * .0, y0 - head * .8, h, head, INK, True))
        for i, (n, v) in enumerate(rows):
            y = y0 + pitch * (i + .5); g = n == "Corruption"; p.box(L, y - bh / 2, x(v) - L, bh, GREEN if g else GRAY); p.text(L - lab * .5, y, n.replace(" and ", " and\n") if wrap else n, lab, GREEN if g else INK, True, "right"); p.text(x(v) + num * .32, y, f"{v}%", num, GREEN if g else INK, True)
        p.line(L, y0, L, y0 + pitch * 3 + 2.5)
    p.line(L - 2.5, end, R, end)
    for v in (0, 10, 20, 30, 40): p.text(x(v), end + tick * .95, f"{v}%", tick, "black", True, "center")
    p.text((L + R) / 2, end + tick * 2.25, "PERCENT WHO CHOSE EACH ISSUE", axis, "black", True, "center"); p.save(OUT + name + ".png")
M = "Another Poll Ranked The Cost\nOf Living Ahead Of Corruption"
two("urgent-two", 1240, 1020, M, 58, 80, 452, 1180, 256, 350, 84, 58, 33, 35, 34, 23, 27)
two("urgent-two-phone", 1000, 1200, "Another Poll Ranked\nThe Cost Of Living\nAhead Of Corruption", 76, 94, 372, 950, 404, 366, 92, 62, 37, 40, 35, 28, 32, True)
