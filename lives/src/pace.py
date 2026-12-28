"""Every approved gene therapy for an inherited disease by year, then the candidates for 2027 and 2028.   TIMES=<fonts> FILM=<animation folder> python3 pace.py [out folder]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../corrupt/src"))
from kit import *; from cells import *; from data import A, C, N, YEARS
OUT_ = sys.argv[1] if len(sys.argv) > 1 else ".."
OK, WAIT = [therapy(300 + i, 1) for i in range(20)], [therapy(400 + i, 0) for i in range(12)]
NAMES = {2017: "Inherited blindness", 2019: "Spinal muscular atrophy", 2022: "Beta thalassemia\nAdrenoleukodystrophy\nHemophilia B", 2023: "Blistering skin disease\nDuchenne muscular dystrophy\nHemophilia A · Sickle cell (two)", 2024: "Metachromatic leukodystrophy\nHemophilia B\nAADC deficiency",
         2025: "Blistering skin disease\nSpinal muscular atrophy\nWiskott-Aldrich syndrome", 2026: "LAD-I immune deficiency\nInherited deafness · Sanfilippo\nGlycogen storage disease", "2027": "Hereditary angioedema\nHuntington’s · Fabry · Duchenne\nRetinitis pigmentosa (two)", "2027 or\n2028": "Sickle cell · Rett syndrome\nX-linked blindness (two)\nOTC enzyme deficiency · Stargardt"}
R = [(y, N[y], 1) for y in YEARS] + [("2027", 6, 0), ("2027 or\n2028", 6, 0)]
def chart(name, W, H, tpx, title, ty, y0, row, zero, xl, x0, pitch, cell, ypx, npx, cpx, keyy, kpx, sep, seppx, five, names=True):
    P = Page(W, H); L = Layer(W, H); P.title(title, tpx, ty); y = y0; i = j = 0
    for first, a, b, w in ((True, 2017, 2021, "approved in the\nfirst five years"), (False, 2024, 2026, "approved in the\nnext five")):      # the two halves of the decade
        n = sum(N[q] for q in YEARS if (q < 2022) == first); top = y0 + sum(row if N[q] else zero for q in YEARS if q < a); m = top + sum(row if N[q] else zero for q in range(a, b + 1)) / 2; fx, big, sm = five
        P.text(fx, m - sm * 1.15, str(n), big, GREEN, True, "center", "center"); P.text(fx, m + big * .52, w, sm, GREEN, True, "center", "center", 1.08)
    for lab, n, done in R:
        h = row if n else zero
        if lab == "2027": P.line(x0 - pitch * .5, y + sep * .26, W - xl * .55, y + sep * .26, "#b9c5bf", max(2, W / 620)); P.text(x0 - pitch * .5, y + sep * .70, "not approved yet", seppx, MUTED, True, "left", "center"); y += sep
        m = y + h / 2; two = "\n" in str(lab); P.text(x0 - pitch * .62, m, str(lab), (ypx if n else ypx * .72) * (.66 if two else 1), (INK if done else MUTED) if n else MUTED, True, "right", "center", 1.02)
        if n == 0: P.text(x0 - pitch * .42, m, "none", npx * 1.02, MUTED, False, "left", "center")
        for k in range(n): L.put(OK[i] if done else WAIT[j], x0 + k * pitch, m, cell); i += done; j += not done
        if n and names: P.text(x0 + n * pitch - pitch * .5 + pitch * .16, m, NAMES[lab], npx, INK if done else MUTED, False, "left", "center", 1.13)
        y += h
    assert i == 20 and j == 12; P.text(W / 2, keyy, "EACH CELL IS ONE THERAPY", kpx, INK, True, "center", "top"); L.onto(P); P.save(f"{OUT_}/{name}"); return y
T = "18 Of 20 Gene Therapies For\nInherited Diseases Arrived Since 2022"
if __name__ == "__main__":
    print(len(T.replace("\n", " ")), chart("lives-pace-reddit.png", 2160, 2700, 118, T, 150, 352, 207, 92, 60, 390, 190, 180, 90, 44, 0, 2652, 48, 92, 50, (1790, 190, 58)))
    print(chart("lives-pace.png", 1240, 1560, 68, T, 88, 206, 119, 54, 36, 222, 109, 103, 52, 26.5, 0, 1530, 28, 54, 30, (1030, 110, 34)))
    print(chart("lives-pace-phone.png", 1000, 1620, 55, T, 72, 172, 125, 62, 30, 236, 126, 118, 60, 34, 0, 1590, 33, 66, 38, (790, 112, 40), False))
