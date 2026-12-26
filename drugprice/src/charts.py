"""Charts for the drug price story. Run from the repo root: python3 drugprice/src/charts.py
Prices are U.S. list prices (wholesale acquisition cost) for one complete treatment, as of Dec. 26, 2026. Sources are in data/<slug>.csv."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as md
from datetime import date
from PIL import Image
import os
plt.rcParams.update({"font.family": "Liberation Serif", "axes.unicode_minus": True})
GREEN, INK, MUTED, DK, GRAY, LG = "#007a55", "#13241b", "#5f7268", "#2f3b35", "#c5cec9", "#dcece5"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def save(fig, name, dpi):
    p = os.path.join(OUT, name); fig.savefig(p, dpi=dpi, facecolor="white"); plt.close(fig)
    im = Image.open(p).convert("RGB"); q = im.quantize(128, dither=Image.Dither.NONE); q.save(p, optimize=True); print(name, im.size, os.path.getsize(p) // 1024, "KB")

DRUGS = [("Lenmeldy", "metachromatic leukodystrophy", 4.25, 2024), ("Fayuvi", "Sanfilippo syndrome type A", 3.95, 2026), ("Kebilidi", "AADC deficiency", 3.95, 2024),
         ("Kresladi", "severe LAD-I, an immune disorder", 3.9, 2026), ("Hemgenix", "hemophilia B", 3.5, 2022), ("Waskyra", "Wiskott-Aldrich syndrome", 3.25, 2025),
         ("Elevidys", "Duchenne muscular dystrophy", 3.2, 2023), ("Zevaskyn", "a blistering skin disease", 3.15, 2025), ("Lyfgenia", "sickle cell disease", 3.1, 2023), ("Skysona", "a childhood brain disease", 3.0, 2022)]

def head(fig, h, k, title, sub):
    y0 = 1 - .26 * k / h
    for j, t in enumerate(title): fig.text(.5, y0 - j * .305 * k / h, t, ha="center", va="top", fontsize=19.5 * k, fontweight="bold", color=INK)
    y1 = y0 - len(title) * .305 * k / h - .07 * k / h
    for j, t in enumerate(sub): fig.text(.5, y1 - j * .2 * k / h, t, ha="center", va="top", fontsize=12.2 * k, color=MUTED)

PHONE = ["metachromatic\nleukodystrophy", "Sanfilippo\nsyndrome type A", "AADC deficiency", "severe LAD-I, an\nimmune disorder", "hemophilia B", "Wiskott-Aldrich\nsyndrome", "Duchenne\nmuscular dystrophy", "a blistering\nskin disease", "sickle cell disease", "a childhood\nbrain disease"]

def ten(name, w, h, dpi, k, left, top, bottom, sub, right=.96, gap=.2, phone=False, xmax=5.2, title=("Ten Drugs That Cost $3 Million Or More",)):
    fig = plt.figure(figsize=(w, h)); ax = fig.add_axes([left, bottom, right - left, top - bottom]); n = len(DRUGS)
    for i, (d, what, v, yr) in enumerate(DRUGS):
        y = n - 1 - i; hi = i == 0
        ax.barh(y, v, .74, color=GREEN if hi else GRAY, zorder=3)
        two = phone and "\n" in PHONE[i]; up = .3 if two else gap
        ax.text(-.07, y + up, d, ha="right", va="center", fontsize=14 * k, fontweight="bold", color=GREEN if hi else INK)
        ax.text(-.07, y - (.13 if two else gap + .03), PHONE[i] if phone else what, ha="right", va="center", fontsize=10.6 * k, color=MUTED, linespacing=.98)
        ax.text(.07, y, str(yr), ha="left", va="center", fontsize=11.4 * k, color="white" if hi else DK, zorder=6)
        ax.text(v + .06, y, f"${v:.2f}M" if round(v * 100) % 10 else f"${v:.1f}M", ha="left", va="center", fontsize=14.5 * k, fontweight="bold", color=GREEN if hi else INK)
    ax.plot([0, 0], [-.55, n - .45], color="black", lw=2.2 * k, zorder=5); ax.set_xlim(0, xmax); ax.set_ylim(-.6, n - .4); ax.axis("off")
    head(fig, h, k, title, sub); save(fig, name, dpi)

S = ["U.S. list price of one treatment, with the year each was approved", "All ten are gene therapies given one time"]
ten("drugprice-ten.png", 6.2, 7.1, 200, 1, .385, .845, .012, S)
ten("drugprice-reddit.png", 7.2, 9.0, 300, 1.17, .39, .85, .012, S)
ten("drugprice-lead.png", 12, 6.75, 200, 1.34, .29, .80, .015, ["U.S. list price of one treatment, with the year each was approved. All ten are gene therapies given one time"], gap=.21)

ten("drugprice-ten-phone.png", 6.2, 11.1, 160, 1.42, .4, .792, .008, ["U.S. list price of one treatment,", "with the year each was approved", "All ten are gene therapies given one time"], .97, .19, True, 5.75, ("Ten Drugs That Cost", "$3 Million Or More"))

REC = [("Zolgensma", "$2.1M", 2.125, date(2019, 5, 24)), ("Zynteglo", "$2.8M", 2.8, date(2022, 8, 17)), ("Skysona", "$3.0M", 3.0, date(2022, 9, 16)), ("Hemgenix", "$3.5M", 3.5, date(2022, 11, 22)), ("Lenmeldy", "$4.25M", 4.25, date(2024, 3, 18))]
def record(name, w, h, dpi, k, box, title, sub, years):
    fig = plt.figure(figsize=(w, h)); ax = fig.add_axes(box); end = date(2026, 12, 26); ph = k > 1
    X, Y = [], []
    for i, (d, lab, v, t) in enumerate(REC):
        t2 = REC[i + 1][3] if i + 1 < len(REC) else end; X += [t, t2]; Y += [v, v]
    ax.fill_between(X, Y, color=LG, lw=0, zorder=1); ax.plot(X, Y, color=GREEN, lw=3.6 * k, solid_joinstyle="miter", zorder=4)
    b = dict(fontweight="bold", color=INK)
    ax.text(date(2019, 6, 20), 1.98 if ph else 2.2, "Zolgensma, $2.1M", ha="left", va="top" if ph else "bottom", fontsize=(13 if ph else 14) * k, **b)
    for (d, lab, v, t), dy in zip(REC[1:4], (-.2, .1, 0) if ph else (-.15, .1, 0)): ax.text(date.fromordinal(t.toordinal() - 45), v + dy, f"{d}, {lab}", ha="right", fontsize=12.6 * k, va="center", **b)
    ax.text(date(2026, 12, 26) if ph else date(2024, 4, 15), 4.35 if ph else 4.33, "Lenmeldy, $4.25M", ha="right" if ph else "left", fontsize=(14 if ph else 15) * k, fontweight="bold", color=GREEN, va="bottom")
    ax.set_ylim(0, 4.95); ax.set_xlim(date(2019, 1, 1), date(2027, 1, 20)); ax.xaxis.set_major_locator(md.YearLocator(years)); ax.xaxis.set_major_formatter(md.DateFormatter("%Y"))
    if ph: ax.set_xticks([date(y, 1, 1) for y in (2019, 2021, 2023, 2025, 2027)])
    ax.set_yticks([0, 1, 2, 3, 4]); ax.set_yticklabels(["$0", "$1M", "$2M", "$3M", "$4M"])
    for l in ax.get_xticklabels() + ax.get_yticklabels(): l.set_fontsize(12.6 * k); l.set_fontweight("bold"); l.set_color("black")
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"): ax.spines[sp].set_linewidth(2.2 * k)
    ax.tick_params(width=2 * k, length=5 * k); ax.grid(axis="y", color="#e6ece9", zorder=0); ax.set_axisbelow(True)
    head(fig, h, k, title, sub); save(fig, name, dpi)
record("drugprice-record.png", 6.2, 5.4, 200, 1, [.105, .085, .85, .69], ["The Record Price For A Drug Has", "Doubled Since 2019"], ["Highest U.S. list price for one treatment, by the date each drug was approved"], 1)
record("drugprice-record-phone.png", 6.2, 7.5, 160, 1.42, [.15, .08, .8, .612], ["The Record Price", "For A Drug Has", "Doubled Since 2019"], ["Highest U.S. list price for one treatment,", "by the date each drug was approved"], 2)
