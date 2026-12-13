"""Reddit 4:5 (1080x1350) images for the Dec. 13, 2026 stories, in house style."""
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge, Rectangle

plt.rcParams["font.family"] = "Liberation Serif"
GREEN, INK, MUTED, DGRAY, LGREEN, FAINT = "#007a55", "#13241b", "#5f7268", "#8a9690", "#9fcdb9", "#eef1ef"
W, H, DPI = 1080, 1350, 100


def canvas(title, sub, title_lines=2):
    fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI, facecolor="white")
    fig.text(0.5, 0.965, title, ha="center", va="top", fontsize=38, fontweight="bold", color=INK, linespacing=1.08)
    fig.text(0.5, 0.965 - 0.045 * title_lines - 0.018, sub, ha="center", va="top", fontsize=22, color=MUTED, linespacing=1.25)
    return fig


def save(fig, path):
    fig.savefig(path, dpi=DPI, facecolor="white")
    plt.close(fig)


# 1. Stay-at-home moms: slope chart
def sahm(path):
    fig = canvas("Lower-Income Moms Now Stay Home\nAt Four Times The Upper-Income Rate",
                 "Share of partnered U.S. mothers who stay at home with their kids")
    ax = fig.add_axes([0.08, 0.08, 0.84, 0.72])
    x0, x1 = 0.30, 0.70
    series = [("Lower income", 35, 43, GREEN, 6), ("All partnered moms", 24, 22, DGRAY, 3.5), ("Upper income", 19, 10, INK, 6)]
    for v in range(0, 51, 10):
        ax.plot([x0, x1], [v, v], color=FAINT, lw=1.2, zorder=0)
    for x, lab in [(x0, "1990"), (x1, "2026")]:
        ax.plot([x, x], [0, 48], color="black", lw=2.5, zorder=1)
        ax.text(x, -2.2, lab, ha="center", va="top", fontsize=26, fontweight="bold")
    for name, a, b, c, lw in series:
        ax.plot([x0, x1], [a, b], color=c, lw=lw, solid_capstyle="round", zorder=3)
        ax.scatter([x0, x1], [a, b], s=170, color=c, zorder=4)
        dy = 0.6 if name == "All partnered moms" else 0
        ax.text(x0 - 0.025, a + dy, f"{a}%", ha="right", va="center", fontsize=28, fontweight="bold", color=c)
        ax.text(x1 + 0.025, b + dy, f"{b}%", ha="left", va="center", fontsize=28, fontweight="bold", color=c)
        ax.text(x1 + 0.025, b + dy - 2.6, name, ha="left", va="center", fontsize=20, color=c)
        ax.text(x0 - 0.025, a + dy - 2.6, name, ha="right", va="center", fontsize=20, color=c)
    ax.set_xlim(0, 1); ax.set_ylim(0, 50); ax.axis("off")
    save(fig, path)


# 2. Latter-day Saints: sorted bars
def lds(path):
    A = [("Latter-day Saint", 3.1), ("Muslim", 2.6), ("Historically Black Protestant", 2.3), ("Evangelical Protestant", 2.2),
         ("Catholic", 2.2), ("Mainline Protestant", 1.9), ("Nothing in particular", 1.8), ("Jewish", 1.7),
         ("Buddhist", 1.6), ("Hindu", 1.5), ("Atheist", 1.2), ("Agnostic", 1.2)]
    fig = canvas("Latter-day Saints Average 3.1 Children,\nMore Than Twice Atheists' 1.2",
                 "Average number of children ever born to U.S. adults 30 and older,\nby religious group")
    ax = fig.add_axes([0.40, 0.06, 0.52, 0.70])
    n = len(A)
    for i, (g, v) in enumerate(A):
        y = n - 1 - i
        hi, lo = g == "Latter-day Saint", v <= 1.2
        c = GREEN if hi else INK if lo else LGREEN
        ax.barh(y, v, height=0.68, color=c)
        ax.text(v + 0.05, y, f"{v:.1f}", va="center", fontsize=22, fontweight="bold", color=GREEN if hi else INK)
        ax.text(-0.08, y, g, ha="right", va="center", fontsize=21, fontweight="bold" if hi or lo else "normal", color=INK)
    ax.axvline(2.0, color=DGRAY, lw=2, ls=(0, (4, 3)))
    ax.text(2.0, n - 0.35, "U.S. average: 2.0", ha="center", va="bottom", fontsize=18, fontweight="bold", color=MUTED)
    ax.set_xlim(0, 3.5); ax.set_ylim(-0.6, n + 0.2)
    ax.spines[["top", "right", "bottom"]].set_visible(False)
    ax.spines["left"].set_linewidth(2.5)
    ax.set_yticks([]); ax.set_xticks([])
    save(fig, path)


# 3. GDP per person: ratio scale with trend
def gdp(path, datafile):
    yrs, vals = [], []
    for line in open(datafile).read().split("\n")[1:]:
        if line.strip():
            a, b = line.split(",")
            yrs.append(int(a)); vals.append(float(b))
    yrs, vals = np.array(yrs), np.array(vals)
    b, a = np.polyfit(yrs, np.log(vals), 1)
    fig = canvas("U.S. Income Per Person Has Grown\nAbout 1.7% A Year Since 1870",
                 "GDP per person, adjusted for inflation (2011 dollars),\non a ratio scale where each step up is a doubling")
    ax = fig.add_axes([0.14, 0.08, 0.80, 0.66])
    ax.set_yscale("log")
    ax.plot(yrs, np.exp(a + b * yrs), color=DGRAY, lw=2.5, ls=(0, (6, 4)))
    ax.plot(yrs, vals, color=GREEN, lw=4)
    ax.scatter([1870, 2022], [vals[0], vals[-1]], s=120, color=GREEN, zorder=5)
    ax.text(1873, vals[0] * 0.86, f"${vals[0]:,.0f} in 1870", fontsize=22, fontweight="bold", color=GREEN, va="top")
    ax.text(2020, vals[-1] * 1.12, f"${vals[-1]:,.0f} in 2022", fontsize=22, fontweight="bold", color=GREEN, ha="right")
    ax.text(1933, vals[63] * 0.86, "1933: 33% below 1929", fontsize=19, color=INK, ha="center", va="top")
    ax.text(2021, 3500, "Dashed line: 1.7% a year trend", fontsize=19, fontweight="bold", color=DGRAY, ha="right")
    ticks = [4000, 8000, 16000, 32000, 64000]
    ax.set_yticks(ticks); ax.set_yticklabels([f"${t // 1000}k" for t in ticks])
    ax.minorticks_off()
    ax.set_ylim(3000, 75000); ax.set_xlim(1868, 2024)
    ax.set_xticks([1870, 1900, 1925, 1950, 1975, 2000, 2022])
    ax.tick_params(labelsize=19, width=2.5, length=7)
    for t in ax.get_xticklabels() + ax.get_yticklabels():
        t.set_fontweight("bold")
    ax.grid(axis="y", color=FAINT, lw=1.2)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_linewidth(2.5)
    save(fig, path)


# 4. Mental health workers: one dot per worker per 100,000 people
def mh(path):
    G = [("High income", 67, INK), ("Upper-middle income", 19, DGRAY), ("Lower-middle income", 2.4, DGRAY), ("Low income", 1.1, GREEN)]
    fig = canvas("Rich Countries Have 60 Times As Many\nMental Health Workers Per Person",
                 "Mental health workers per 100,000 people, by World Bank\nincome group. Each dot is one worker.")
    ax = fig.add_axes([0.06, 0.05, 0.88, 0.70])
    per, sp, r = 12, 1.0, 0.42
    y = 0
    for name, v, c in G:
        ax.text(0, y, f"{name}: {v:g} per 100,000", fontsize=25, fontweight="bold", color=c, va="center")
        y -= 1.05
        n = math.ceil(v)
        for i in range(n):
            cx, cy = 0.45 + (i % per) * sp, y - (i // per) * sp
            frac = min(1, v - i)
            if frac >= 1:
                ax.add_patch(Circle((cx, cy), r, color=c))
            else:
                ax.add_patch(Circle((cx, cy), r, fill=False, ec=c, lw=2))
                ax.add_patch(Rectangle((cx - r, cy - r), 2 * r * frac, 2 * r, color=c, clip_path=Circle((cx, cy), r, transform=ax.transData)))
        y -= math.ceil(n / per) * sp + 0.75
    ax.text(0, y + 0.1, "Partial dots show fractions.",
            fontsize=15, color=MUTED, va="center")
    ax.set_xlim(-0.2, 12.3); ax.set_ylim(y - 0.4, 0.6)
    ax.set_aspect("equal"); ax.axis("off")
    save(fig, path)


if __name__ == "__main__":
    sahm("sahm/sahm-reddit.png")
    lds("ldskids/ldskids-reddit.png")
    gdp("gdp150/gdp150-reddit.png", "data/us-income-per-person-has-grown-about-17-a-year-for-150-years.csv")
    mh("mhworkers/mhworkers-reddit.png")
