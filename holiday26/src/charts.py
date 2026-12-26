"""Charts for the holiday spending story. Run from the repo root: python3 holiday26/src/charts.py
Data: Mastercard SpendingPulse (Dec. 22, 2026), BLS consumer price index (November 2026). Values are in data/<slug>.csv."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
import os
plt.rcParams.update({"font.family": "Liberation Serif", "axes.unicode_minus": True})
GREEN, INK, MUTED, DK, GRAY, FAINT = "#007a55", "#13241b", "#5f7268", "#2f3b35", "#c5cec9", "#eef1ef"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def save(fig, name, dpi):
    p = os.path.join(OUT, name); fig.savefig(p, dpi=dpi, facecolor="white"); plt.close(fig)
    im = Image.open(p).convert("RGB"); q = im.quantize(128, dither=Image.Dither.NONE); q.save(p, optimize=True); print(name, im.size, os.path.getsize(p) // 1024, "KB")

GROWTH = [("Electronics and software", 18.4), ("Online, all categories", 13.7), ("Restaurants", 6.0), ("All retail, excluding\ngas and autos", 5.7),
          ("Clothing", 3.0), ("In stores, all categories", 2.9), ("Jewelry", 1.0)]

PHONE = ["Electronics\nand software", "Online, all\ncategories", "Restaurants", "All retail, no\ngas or autos", "Clothing", "In stores, all\ncategories", "Jewelry"]

def growth(name, w, h, dpi, k, left, top, bottom, title, sub, right=.955, xmax=22.6, labels=None):
    fig = plt.figure(figsize=(w, h)); ax = fig.add_axes([left, bottom, right - left, top - bottom])
    n = len(GROWTH)
    for i, (lab, v) in enumerate(GROWTH):
        y = n - 1 - i; hi = i == 0; allr = lab.startswith("All retail"); c = GREEN if hi else (DK if allr else GRAY)
        ax.barh(y, v, .68, color=c, zorder=3)
        ax.text(-.32, y, labels[i] if labels else lab, ha="right", va="center", fontsize=13.5 * k, fontweight="bold", color=INK, linespacing=1.02)
        ax.text(v + .28, y, f"{v:g}%" if v % 1 else f"{v:.0f}%", ha="left", va="center", fontsize=(17 if hi else 14.5) * k, fontweight="bold", color=GREEN if hi else INK, zorder=6, bbox=dict(facecolor="white", edgecolor="none", pad=1.6 * k))
    ax.plot([5.7, 5.7], [-.5, n - .5], color=DK, lw=1.3 * k, ls=(0, (4, 3)), zorder=2)
    ax.plot([0, 0], [-.55, n - .45], color="black", lw=2.2 * k, zorder=5); ax.set_xlim(0, xmax); ax.set_ylim(-.6, n - .4); ax.axis("off")
    y0 = 1 - .26 * k / h
    for j, t in enumerate(title): fig.text(.5, y0 - j * .305 * k / h, t, ha="center", va="top", fontsize=19.5 * k, fontweight="bold", color=INK)
    y1 = y0 - len(title) * .305 * k / h - .07 * k / h
    for j, t in enumerate(sub): fig.text(.5, y1 - j * .2 * k / h, t, ha="center", va="top", fontsize=12.2 * k, color=MUTED)
    save(fig, name, dpi)

T, S = ["Holiday Spending Growth By Category"], ["Change in U.S. sales from a year earlier, Nov. 1 to Dec. 20, 2026", "Not adjusted for inflation. Dashed line: all retail"]
growth("holiday26-growth.png", 6.2, 5.9, 200, 1, .375, .80, .02, T, S)
growth("holiday26-reddit.png", 7.2, 9.0, 300, 1.3, .418, .825, .025, T, S, .965, 23.6)
growth("holiday26-lead.png", 12, 6.75, 200, 1.62, .315, .765, .035, T, ["Change in U.S. sales from a year earlier, Nov. 1 to Dec. 20, 2026, not adjusted for inflation"], .955, 21.6)

growth("holiday26-growth-phone.png", 6.2, 8.5, 160, 1.42, .365, .728, .012, ["Holiday Spending", "Growth By Category"], ["Change in U.S. sales from a year earlier", "Nov. 1 to Dec. 20, 2026, not adjusted for inflation", "Dashed line: all retail"], .965, 25.5, PHONE)

PRICES = [("All retail*", 5.7, 3.7), ("Restaurants", 6.0, 3.9), ("Clothing", 3.0, 3.8), ("Jewelry", 1.0, 12.5)]
def prices(name, w, h, dpi, k, left, bottom, top, title, sub, foot, lab1="All retail*"):
    fig = plt.figure(figsize=(w, h)); ax = fig.add_axes([left, bottom, .95 - left, top - bottom]); n = len(PRICES)
    for i, (lab, s, p) in enumerate(PRICES):
        y = (n - 1 - i) * 2.55
        for off, v, c, word in ((.46, s, GREEN, "Spending"), (-.46, p, GRAY, "Prices")):
            ax.barh(y + off, v, .84, color=c, zorder=3)
            ax.text(v + .2, y + off, f"{v:g}%" if v % 1 else f"{v:.0f}%", ha="left", va="center", fontsize=14.5 * k, fontweight="bold", color=GREEN if c == GREEN else INK)
            if i == 0: ax.text(.18, y + off, word, ha="left", va="center", fontsize=12.6 * k, fontweight="bold", color="white" if c == GREEN else INK, zorder=6)
        ax.text(-.22, y, lab, ha="right", va="center", fontsize=14.5 * k, fontweight="bold", color=INK)
    ax.plot([0, 0], [-1.05, (n - 1) * 2.55 + 1.05], color="black", lw=2.2 * k, zorder=5); ax.set_xlim(0, 14.4 if k == 1 else 15.6); ax.set_ylim(-1.15, (n - 1) * 2.55 + 1.15); ax.axis("off")
    y0 = 1 - .24 * k / h
    for j, t in enumerate(title): fig.text(.5, y0 - j * .305 * k / h, t, ha="center", va="top", fontsize=19.5 * k, fontweight="bold", color=INK)
    y1 = y0 - len(title) * .305 * k / h - .07 * k / h
    for j, t in enumerate(sub): fig.text(.5, y1 - j * .2 * k / h, t, ha="center", va="top", fontsize=12.2 * k, color=MUTED)
    for j, t in enumerate(foot): fig.text(.5, bottom - .1 / h - j * .185 * k / h, t, ha="center", va="top", fontsize=11 * k, color=MUTED)
    save(fig, name, dpi)
TP = ["Jewelry And Clothing Prices", "Rose Faster Than Spending"]
prices("holiday26-prices.png", 6.2, 5.75, 200, 1, .215, .105, .77, TP, ["Change from a year earlier. Spending is Nov. 1 to Dec. 20. Prices are for November"], ["*Spending excludes gas and autos. Prices are for everything consumers buy."])
prices("holiday26-prices-phone.png", 6.2, 8.1, 160, 1.42, .3, .108, .702, ["Jewelry And Clothing", "Prices Rose Faster", "Than Spending"], ["Change from a year earlier", "Spending: Nov. 1 to Dec. 20. Prices: November"], ["*Spending excludes gas and autos.", "Prices are for everything consumers buy."])
