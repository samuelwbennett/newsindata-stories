"""Reddit 4:5 image: men's vs. women's suicide rates, 99 countries (WHO Mortality Database via OWID)."""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Liberation Serif"
GREEN, INK, MUTED, DGRAY, LGREEN, FAINT = "#007a55", "#13241b", "#5f7268", "#8a9690", "#9fcdb9", "#eef1ef"
rows = list(csv.DictReader(open("data/mens-suicide-rate-is-nearly-four-times-womens-in-the-us.csv")))
fig = plt.figure(figsize=(10.8, 13.5), dpi=100, facecolor="white")
fig.text(0.5, 0.965, "Men's Suicide Rates Are Higher Than\nWomen's In All 99 Countries", ha="center", va="top", fontsize=38, fontweight="bold", color=INK, linespacing=1.08)
fig.text(0.5, 0.85, "Suicide deaths per 100,000 people, age-standardized,\nlatest year since 2015. Each dot is a country.", ha="center", va="top", fontsize=21, color=MUTED, linespacing=1.25)
ax = fig.add_axes([0.13, 0.08, 0.82, 0.68])
for k, lab, ls, c in [(1, "Equal rates", (0, (6, 4)), INK), (2, "Men 2× women", (0, (2, 4)), DGRAY), (4, "4×", (0, (2, 4)), DGRAY)]:
    ax.plot([0, 14], [0, 14 * k], ls=ls, color=c, lw=1.8 if k == 1 else 1.4, zorder=1)
ax.text(13.8, 14.6, "Equal rates", ha="right", fontsize=17, fontweight="bold", color=INK)
ax.text(13.8, 28.6, "Men 2× women", ha="right", fontsize=17, fontweight="bold", color=MUTED)
ax.text(8.2, 33.5, "4×", ha="right", fontsize=17, fontweight="bold", color=MUTED)
LAB = {"United States": (0.25, 0, "left"), "South Korea": (-0.25, 0, "right"), "Japan": (0.25, -0.3, "left"), "Uruguay": (0.25, 0, "left"),
       "Guyana": (-0.25, 0, "right"), "Moldova": (0.2, -0.3, "left"), "Mongolia": (0.2, 0, "left")}
for r in rows:
    m, f = float(r["male_rate_per_100k"]), float(r["female_rate_per_100k"])
    us = r["country"] == "United States"
    ax.scatter(f, m, s=230 if us else 95, color=GREEN if us else LGREEN, edgecolor="white" if us else GREEN, linewidth=1.2 if us else 0.8, zorder=4 if us else 3)
    if r["country"] in LAB:
        dx, dy, ha = LAB[r["country"]]
        t = r["country"] + (f"\n{m:.1f} vs. {f:.1f} (3.8×)" if us else "")
        ax.text(f + dx, m + dy, t, ha=ha, va="center", fontsize=21 if us else 18, fontweight="bold", color=GREEN if us else INK, zorder=5, linespacing=1.05)
ax.set_xlim(0, 14); ax.set_ylim(0, 42)
ax.set_xlabel("WOMEN, DEATHS PER 100,000", fontsize=17, fontweight="bold", labelpad=10)
ax.set_ylabel("MEN, DEATHS PER 100,000", fontsize=17, fontweight="bold", labelpad=10)
ax.tick_params(labelsize=17, width=2.5, length=7)
for t in ax.get_xticklabels() + ax.get_yticklabels():
    t.set_fontweight("bold")
ax.grid(color=FAINT, lw=1.2); ax.set_axisbelow(True)
ax.spines[["top", "right"]].set_visible(False); ax.spines[["left", "bottom"]].set_linewidth(2.5)
fig.savefig("suicide/suicide-reddit.png", dpi=100, facecolor="white")
