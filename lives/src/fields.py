"""Survival with and without gene therapy, one cell for each child in 100.   TIMES=<folder of times*.ttf> FILM=<animation folder> python3 fields.py [out folder]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../corrupt/src"))
from kit import *; from cells import *
OUT_ = sys.argv[1] if len(sys.argv) > 1 else ".."
D = [("Spinal Muscular Atrophy Type 1", "alive without permanent ventilation at 14 months", 6 / 23, 20 / 22), ("Metachromatic Leukodystrophy", "alive at age 6 with the earliest form", .58, 1.0)]
AL, DE = [child(100 + i, 1) for i in range(25)], [child(200 + i, 0) for i in range(25)]
def field(L, x, y, pitch, share, seed):                                         # x, y = top left; filled from the bottom row up
    n = round(share * 100); r = np.random.RandomState(seed)
    for i in range(100): L.put((AL if i < n else DE)[r.randint(25)], x + (i % 10 + .5) * pitch, y + (9 - i // 10 + .5) * pitch, pitch * .955)
    return n
def tall(name, W, H, tpx, title, ty, y0, step, pitch, gap, n1, n2, big, small, key, keyy):
    P = Page(W, H); L = Layer(W, H); P.title(title, tpx, ty)
    for k, (dis, when, a, b) in enumerate(D):
        y = y0 + k * step; P.text(W / 2, y, dis, n1, INK, True, "center", "top"); P.text(W / 2, y + n2 * 1.24, when, n2, DK, False, "center", "top"); fy = y + n2 * 2.0
        for j, (s, w) in enumerate(((a, "untreated"), (b, "with gene therapy"))):
            cx = W / 2 + (-1 if j == 0 else 1) * (pitch * 5 + gap / 2); n = field(L, cx - pitch * 5, fy, pitch, s, 10 * k + j); c = GREEN if j else MUTED
            by = fy + pitch * 10 + big * .92; P.text(cx, by, f"{n} of 100", big, c, True, "center", "top"); P.text(cx, by + small * 1.12, w, small, c, True, "center", "top")
    P.text(W / 2, keyy, key, small * .74, INK, True, "center", "top"); L.onto(P); P.save(f"{OUT_}/{name}")
def wide(name, W, H, tpx, title, ty, y0, pitch, inner, outer, n1, n2, big, small, key, keyy):
    P = Page(W, H); L = Layer(W, H); P.title(title, tpx, ty); fw = pitch * 10; tot = 4 * fw + 2 * inner + outer; x = (W - tot) / 2
    for k, (dis, when, a, b) in enumerate(D):
        x1 = x + k * (2 * fw + inner + outer); mid = x1 + fw + inner / 2; P.text(mid, y0, dis, n1, INK, True, "center", "top"); P.text(mid, y0 + n1 * .30 + n2 * .95, when, n2, DK, False, "center", "top"); fy = y0 + n1 * .30 + n2 * 1.65
        for j, (s, w) in enumerate(((a, "untreated"), (b, "with gene therapy"))):
            xx = x1 + j * (fw + inner); n = field(L, xx, fy, pitch, s, 10 * k + j); c = GREEN if j else MUTED; cx = xx + fw / 2; by = fy + fw + big * .92
            P.text(cx, by, f"{n} of 100", big, c, True, "center", "top"); P.text(cx, by + small * 1.12, w, small, c, True, "center", "top")
    P.text(W / 2, keyy, key, small * .76, INK, True, "center", "top"); L.onto(P); P.save(f"{OUT_}/{name}")
KEY = "EACH CELL IS ONE CHILD IN 100"
T2, T1 = "Gene Therapy Raised Survival\nIn Two Fatal Childhood Diseases", "Gene Therapy Raised Survival In Two Fatal Childhood Diseases"
if __name__ == "__main__":
    tall("lives-reddit.png", 2160, 2700, 130, T2, 158, 456, 1118, 66, 250, 84, 63, 132, 68, KEY, 2650)
    tall("lives-fields.png", 1240, 1560, 75, T2, 92, 264, 645, 38, 144, 49, 36.5, 76, 39.5, KEY, 1532)
    tall("lives-fields-phone.png", 1000, 1500, 62, T2, 76, 222, 630, 37, 100, 47, 40, 74, 42, KEY, 1472)
    wide("lives-lead.png", 2400, 1350, 108, T2, 128, 392, 51, 46, 150, 66, 50, 108, 56, KEY, 1290)
