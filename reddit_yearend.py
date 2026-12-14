"""Reddit 4:5 image for the year-end NBC poll story."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Liberation Serif"
GREEN, INK, MUTED, GRAY, FAINT = "#007a55", "#13241b", "#5f7268", "#c5cec9", "#eef1ef"
M = [("Say the country is on\nthe wrong track", 64, 74), ("Say their finances are\nworse than a year ago", 35, 42),
     ("Say their finances are\nbetter than a year ago", 24, 17), ("Say the year was good\nfor their family", 59, 54),
     ("Expect next year to be\nbetter (asked in 2026)", None, 71)]
fig = plt.figure(figsize=(10.8, 13.5), dpi=100, facecolor="white")
fig.text(0.5, 0.965, "Americans Turned Gloomier In 2026;\n71% Still Expect A Better 2027", ha="center", va="top", fontsize=38, fontweight="bold", color=INK, linespacing=1.08)
fig.text(0.5, 0.85, "Share of U.S. adults in year-end polls, 2025 vs. 2026", ha="center", va="top", fontsize=22, color=MUTED)
ax = fig.add_axes([0.40, 0.06, 0.54, 0.72])
n = len(M)
for i, (lab, a, b) in enumerate(M):
    y = n - 1 - i
    ax.plot([0, 100], [y, y], color=FAINT, lw=1.5, zorder=0)
    ax.text(-4, y, lab, ha="right", va="center", fontsize=21, fontweight="bold", color=INK, linespacing=1.1)
    if a is not None:
        ax.plot([a, b], [y, y], color=GREEN, lw=6, alpha=0.5, solid_capstyle="round", zorder=1)
        ax.scatter([a], [y], s=420, color=GRAY, zorder=2)
        up = b > a
        ax.text(a + (-3.5 if up else 3.5), y, f"{a}%", ha="right" if up else "left", va="center", fontsize=21, fontweight="bold", color=MUTED)
        ax.text(b + (3.5 if up else -3.5), y, f"{b}%", ha="left" if up else "right", va="center", fontsize=25, fontweight="bold", color=GREEN)
    else:
        ax.text(b - 3.5, y, f"{b}%", ha="right", va="center", fontsize=25, fontweight="bold", color=GREEN)
    ax.scatter([b], [y], s=420, color=GREEN, zorder=3)
ax.axhline(0.5, color=MUTED, lw=1, ls=(0, (3, 3)))
ax.scatter([4], [n - 0.25], s=260, color=GRAY); ax.text(8, n - 0.25, "2025 poll", va="center", fontsize=20, fontweight="bold", color=MUTED)
ax.scatter([40], [n - 0.25], s=260, color=GREEN); ax.text(44, n - 0.25, "2026 poll", va="center", fontsize=20, fontweight="bold", color=GREEN)
for v in (0, 25, 50, 75, 100):
    ax.text(v, -0.75, f"{v}%", ha="center", va="top", fontsize=18, fontweight="bold")
ax.set_xlim(0, 100); ax.set_ylim(-0.6, n + 0.1)
ax.spines[["top", "right", "left"]].set_visible(False); ax.spines["bottom"].set_linewidth(2.5)
ax.set_yticks([]); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels([]); ax.tick_params(width=2.5, length=7)
fig.savefig("yearend/yearend-reddit.png", dpi=100, facecolor="white")
