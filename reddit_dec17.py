"""Reddit 4:5 images for Dec. 17, 2026 stories (Gallup mental health; Pew religion among Democrats)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Liberation Serif"
GREEN, INK, MUTED, DGRAY, FAINT = "#007a55", "#13241b", "#5f7268", "#8a9690", "#eef1ef"
MH = [43,43,43,51,42,45,45,45,43,45,46,48,47,45,43,44,45,43,43,34,34,31,33,31,29,31]
PH = [29,34,32,32,28,28,31,32,30,30,32,32,31,29,29,31,29,28,28,29,27,26,24,24,25,25]
yrs = list(range(2001, 2027))

def title(fig, t):
    fig.text(0.5, 0.965, t, ha="center", va="top", fontsize=36, fontweight="bold", color=INK, linespacing=1.1)

def style(ax):
    ax.spines[["top", "right"]].set_visible(False); ax.spines[["left", "bottom"]].set_linewidth(2.5)
    ax.tick_params(labelsize=18, width=2.5, length=7)
    for t in ax.get_xticklabels() + ax.get_yticklabels(): t.set_fontweight("bold")

fig = plt.figure(figsize=(10.8, 13.5), dpi=100, facecolor="white")
title(fig, "Fewer Americans Rate Their Mental\nHealth Excellent Since 2020")
ax = fig.add_axes([0.10, 0.08, 0.66, 0.74])
ax.axvspan(2019.5, 2026.5, color="#f2f5f3", zorder=0)
ax.text(2020, 54.2, "Since 2020", fontsize=19, fontweight="bold", color=MUTED)
ax.plot(yrs, MH, color=GREEN, lw=5, solid_joinstyle="round", zorder=3)
ax.plot(yrs, PH, color=DGRAY, lw=3.5, solid_joinstyle="round", zorder=2)
for s, c, lab in [(MH, GREEN, "mental"), (PH, DGRAY, "physical")]:
    ax.scatter([2026], [s[-1]], s=140, color=c, zorder=4)
    ax.text(2026.6, s[-1], f"{s[-1]}% {lab}", va="center", fontsize=24, fontweight="bold", color=c, clip_on=False)
ax.scatter([2019], [43], s=140, color=GREEN, zorder=4)
ax.text(2018.6, 40.6, "43% in 2019", ha="right", fontsize=23, fontweight="bold", color=GREEN)
ax.text(2001.3, 36.5, "Share of U.S. adults rating\ntheir own health excellent", fontsize=20, color=MUTED, linespacing=1.2)
ax.set_xlim(2000.5, 2026.5); ax.set_ylim(15, 56)
ax.set_xticks([2001, 2005, 2010, 2015, 2019, 2026]); ax.set_yticks([20, 30, 40, 50]); ax.set_yticklabels(["20", "30", "40", "50%"])
ax.grid(axis="y", color=FAINT, lw=1.2); style(ax)
fig.savefig("mhgallup/mhgallup-reddit.png", dpi=100, facecolor="white"); plt.close(fig)

M = ["Religiously\naffiliated", "Religion is\nvery important", "Pray daily", "Attend services\nmonthly or more"]
G = [("Republicans", [79,53,54,41], "#b5443b"), ("Black Democrats", [79,66,69,41], "#0d5f40"), ("Hispanic Democrats", [69,39,43,30], "#56a683"),
     ("All Democrats", [62,35,39,26], "#2b5c8a"), ("White Democrats", [54,23,27,18], "#9fb8cf")]
fig = plt.figure(figsize=(10.8, 13.5), dpi=100, facecolor="white")
title(fig, "Black Democrats Match Or Exceed\nRepublicans On Every Measure Of Religion")
ax = fig.add_axes([0.27, 0.08, 0.66, 0.68])
for j, m in enumerate(M):
    y = len(M) - 1 - j
    vs = [g[1][j] for g in G]
    ax.plot([min(vs), max(vs)], [y, y], color="#c5cec9", lw=5, zorder=1)
    for g in reversed(G):
        ax.scatter(g[1][j], y, s=520, color=g[2], edgecolor="white", linewidth=1.8, zorder=3)
    ax.text(-4, y, m, ha="right", va="center", fontsize=22, fontweight="bold", color=INK, linespacing=1.05)
    ax.text(G[1][1][j], y + 0.3, f"{G[1][1][j]}%", ha="center", fontsize=19, fontweight="bold", color="#0d5f40")
    if G[0][1][j] != G[1][1][j]:
        ax.text(G[0][1][j], y + 0.3, f"{G[0][1][j]}%", ha="center", fontsize=19, fontweight="bold", color="#b5443b")
    ax.text(G[4][1][j], y + 0.3, f"{G[4][1][j]}%", ha="center", fontsize=19, fontweight="bold", color="#6f8aa3")
for i, g in enumerate(G):
    x0 = 0.06 + (i % 3) * 0.31; y0 = 0.835 - (i // 3) * 0.035
    fig.text(x0 - 0.012, y0, "\u25CF", va="center", ha="left", fontsize=30, color=g[2])
    fig.text(x0 + 0.02, y0, g[0], va="center", fontsize=20, fontweight="bold", color=INK)
ax.set_xlim(0, 100); ax.set_ylim(-0.6, len(M) - 0.3)
ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"]); ax.set_yticks([])
ax.grid(axis="x", color=FAINT, lw=1.2); ax.set_axisbelow(True)
ax.spines[["top", "right", "left"]].set_visible(False); ax.spines["bottom"].set_linewidth(2.5)
ax.tick_params(labelsize=18, width=2.5, length=7)
for t in ax.get_xticklabels(): t.set_fontweight("bold")
fig.savefig("relleft/relleft-reddit.png", dpi=100, facecolor="white"); plt.close(fig)
