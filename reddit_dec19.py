"""Reddit 4:5 images for Dec. 19, 2026 stories (BLS states, YouGov cancer cure, YouGov kids tech, OWID $30 poverty)."""
import json, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams["font.family"] = "Liberation Serif"
GREEN, INK, MUTED, DGRAY, GRAY, FAINT, LGREEN, RUST = "#007a55", "#13241b", "#5f7268", "#8a9690", "#c5cec9", "#eef1ef", "#9fcdb9", "#2f3b35"

def title(fig, t, y=0.965, s=36):
    fig.text(0.5, y, t, ha="center", va="top", fontsize=s, fontweight="bold", color=INK, linespacing=1.1)
def sub(fig, t, y):
    fig.text(0.5, y, t, ha="center", va="top", fontsize=21, color=MUTED, linespacing=1.2)
def style(ax):
    ax.spines[["top", "right"]].set_visible(False); ax.spines[["left", "bottom"]].set_linewidth(2.5)
    ax.tick_params(labelsize=18, width=2.5, length=7)
    for t in ax.get_xticklabels() + ax.get_yticklabels(): t.set_fontweight("bold")
def new():
    return plt.figure(figsize=(10.8, 13.5), dpi=100, facecolor="white")

# ---------- 1. state map, real boundaries (us-atlas Albers, same geometry as the embed)
from matplotlib.path import Path
from matplotlib.patches import PathPatch
import numpy as np
js = open("laus/embed.js").read()
D = json.loads(re.search(r"var D=(\[\[.*?\]\]);", js).group(1).replace("'", '"'))
BY = {d[0]: d for d in D}
G = json.load(open("laus/src/usgeo.json"))
def topath(dstr):
    v, c = [], []
    for cmd, xs in re.findall(r"([MLZ])([^MLZ]*)", dstr):
        if cmd == "Z": v.append((0, 0)); c.append(Path.CLOSEPOLY); continue
        nums = list(map(float, re.findall(r"-?\d+\.?\d*", xs)))
        for k in range(0, len(nums), 2):
            v.append((nums[k], nums[k + 1])); c.append(Path.MOVETO if (cmd == "M" and k == 0) else Path.LINETO)
    return Path(v, c)
def mix(a, b, t):
    a = [int(a[k:k + 2], 16) for k in (1, 3, 5)]; b = [int(b[k:k + 2], 16) for k in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
NEU = "#e7e4dd"
def fill(d):
    c = round(d[3] - d[2], 1)
    if not d[4]: return NEU
    if c < 0: return mix("#cde6da", "#00513a", min(1, (-c - 0.2) / 1.3))
    return mix("#b3bbb6", "#2a332e", min(1, (c - 0.4) / 0.5))
def sg(c): return ("+" if c > 0 else "−" if c < 0 else "") + f"{abs(c):.1f}"
fig = new()
title(fig, "Unemployment Fell In 24 States And D.C.\nOver The Past Year And Rose In 7")
sub(fig, "Change in the unemployment rate, November 2025 to November 2026,\npercentage points. U.S. rate: 4.0%, down 0.5 point", 0.855)
ax = fig.add_axes([0.01, 0.19, 0.98, 0.62]); ax.set_xlim(-5, 1075); ax.set_ylim(615, 0); ax.set_aspect("equal"); ax.axis("off")
SMALL = ["VT", "NH", "MA", "RI", "CT", "NJ", "DE", "MD", "DC"]
NUDGE = {"FL": (14, 8), "LA": (-10, 0), "MI": (12, 22), "CA": (-8, 8), "ID": (0, 14), "KY": (4, 2), "NY": (6, 4), "VA": (6, 4), "WV": (-2, 4), "MN": (-6, 8), "OK": (10, 0), "TX": (6, 0), "HI": (44, 4)}
for a, dstr, cen in G["f"]:
    ax.add_patch(PathPatch(topath(dstr), facecolor=fill(BY[a]), edgecolor="white", lw=0.9, joinstyle="round"))
ax.add_patch(PathPatch(topath(G["nation"]), facecolor="none", edgecolor="#9aa39e", lw=0.7))
for a, dstr, cen in G["f"]:
    d = BY[a]; c = round(d[3] - d[2], 1); dk = d[4] and abs(c) >= 0.6
    if a in SMALL or a in ("WV",): continue
    n = NUDGE.get(a, (0, 0)); x, y = cen[0] + n[0], cen[1] + n[1]
    ax.text(x, y + 4, sg(c), ha="center", va="center", fontsize=15, fontweight="bold", color="white" if dk else INK)
CEN = {a: cen for a, _, cen in G["f"]}
sm = SMALL + ["WV"]
for i, a in enumerate(sorted(sm, key=lambda k: CEN[k][1])):
    d = BY[a]; c = round(d[3] - d[2], 1); y = 130 + i * 38; x0 = 990
    ax.plot([CEN[a][0], x0 - 10], [CEN[a][1], y], color="#9aa39e", lw=0.8)
    ax.scatter([CEN[a][0]], [CEN[a][1]], s=6, color=INK, zorder=5)
    ax.text(x0 - 4, y, a, va="center", fontsize=15, fontweight="bold", color=MUTED, clip_on=False)
    ax.text(x0 + 40, y, sg(c), va="center", fontsize=16, fontweight="bold", color=(RUST if c > 0 else GREEN) if d[4] else INK, clip_on=False)
# legend
import matplotlib.colors as mc
lx = fig.add_axes([0.13, 0.215, 0.22, 0.022]); lx.imshow(np.linspace(0, 1, 200)[None, :], aspect="auto", cmap=mc.LinearSegmentedColormap.from_list("g", ["#00513a", "#cde6da"])); lx.axis("off")
fig.text(0.12, 0.226, "Fell 1.5", ha="right", va="center", fontsize=19, fontweight="bold", color=INK); fig.text(0.36, 0.226, "0.2", va="center", fontsize=19, fontweight="bold", color=INK)
fig.patches.append(Rectangle((0.43, 0.215), 0.022, 0.022, color=NEU, transform=fig.transFigure, figure=fig, ec="#cfcac0"))
fig.text(0.46, 0.226, "Little changed*", va="center", fontsize=19, fontweight="bold", color=INK)
rx = fig.add_axes([0.80, 0.215, 0.12, 0.022]); rx.imshow(np.linspace(0, 1, 200)[None, :], aspect="auto", cmap=mc.LinearSegmentedColormap.from_list("r", ["#b3bbb6", "#2a332e"])); rx.axis("off")
fig.text(0.79, 0.226, "Rose 0.4", ha="right", va="center", fontsize=19, fontweight="bold", color=INK); fig.text(0.93, 0.226, "0.9", va="center", fontsize=19, fontweight="bold", color=INK)
fig.text(0.5, 0.16, "*Change not statistically significant. November 2026 rates are preliminary.", ha="center", fontsize=18, color=MUTED)
fig.savefig("laus/laus-reddit.png", dpi=100, facecolor="white"); plt.close(fig)

# ---------- 2. cancer cure
fig = new()
title(fig, "47% Of Americans Think A Cure For Cancer\nIs Likely In Their Lifetime")
sub(fig, "Share of U.S. adults who say a cancer cure is very or somewhat likely\nto be found in their lifetime", 0.855)
ax = fig.add_axes([0.10, 0.50, 0.84, 0.27])
xs = [0, 1, 2]; vs = [55, 36, 47]; labs = ["June 2019*", "March 2021", "Dec. 2026"]
ax.bar(0, 55, 0.55, color="#cfe6dc", hatch="//", edgecolor=GREEN, lw=0)
ax.bar(1, 36, 0.55, color=LGREEN); ax.bar(2, 47, 0.55, color=GREEN)
for x, v in zip(xs, vs): ax.text(x, v + 2, f"{v}%", ha="center", fontsize=30, fontweight="bold", color=GREEN if x == 2 else INK)
ax.set_xticks(xs); ax.set_xticklabels(labs); ax.set_ylim(0, 64); ax.set_yticks([]); ax.spines["left"].set_visible(False); style(ax); ax.spines["left"].set_visible(False)
for t in ax.get_xticklabels(): t.set_fontsize(21)
fig.text(0.5, 0.405, "By age, Dec. 2026", ha="center", fontsize=25, fontweight="bold", color=INK)
ax2 = fig.add_axes([0.25, 0.14, 0.70, 0.23])
R = [("All adults", 47, 40, 13), ("Under 50", 53, 31, 16), ("50 and older", 41, 50, 9)]
for i, r in enumerate(R):
    y = 2 - i; acc = 0
    for v, c, tc in [(r[1], GREEN, "white"), (r[2], DGRAY, "white"), (r[3], GRAY, INK)]:
        ax2.barh(y, v - 0.6, left=acc, height=0.62, color=c)
        ax2.text(acc + v / 2, y, f"{v}%", ha="center", va="center", fontsize=21, fontweight="bold", color=tc); acc += v
    ax2.text(-2, y, r[0], ha="right", va="center", fontsize=21, fontweight="bold", color=INK)
ax2.set_xlim(0, 100); ax2.set_ylim(-0.5, 2.5); ax2.axis("off")
for i, (c, t) in enumerate([(GREEN, "Likely"), (DGRAY, "Unlikely"), (GRAY, "Not sure")]):
    x0 = 0.30 + i * 0.2
    fig.patches.append(Rectangle((x0, 0.093), 0.025, 0.02, color=c, transform=fig.transFigure, figure=fig))
    fig.text(x0 + 0.035, 0.103, t, va="center", fontsize=20, fontweight="bold", color=INK)
fig.text(0.5, 0.05, "*2019 question used slightly different wording and ran the day\nafter Joe Biden, then a candidate, promised to cure cancer.", ha="center", fontsize=17, color=MUTED, linespacing=1.2)
fig.savefig("cure/cure-reddit.png", dpi=100, facecolor="white"); plt.close(fig)

# ---------- 3. kids tech dumbbell
I = [("Smartphone",33,18),("Earbuds or headphones",31,27),("Tablet",31,23),("Home gaming console",29,20),("Handheld gaming device",26,19),("Laptop or desktop",26,18),("Robot toy",21,16),("Smartwatch or fitness tracker",19,15),("VR or mixed-reality headset",19,8),("Digital or instant camera",18,14),("3D printer",17,11),("Smart speaker",17,13),("Coding or robotics kit",15,16),("E-reader",13,12),("Drone",12,9)]
fig = new()
title(fig, "Kids Asked For VR Headsets More Than\nTwice As Often As Parents Plan To Give Them")
sub(fig, "Share of U.S. parents whose child asked for each item this holiday season,\nand share who plan to give it", 0.855)
ax = fig.add_axes([0.40, 0.07, 0.55, 0.67])
for i, (n, a, g) in enumerate(I):
    y = len(I) - 1 - i; vr = n.startswith("VR")
    ax.plot([a, g], [y, y], color=GREEN if vr else GRAY, lw=5 if vr else 3.5, zorder=1)
    ax.scatter(a, y, s=230, color=GRAY, edgecolor=DGRAY, lw=1.5, zorder=2); ax.scatter(g, y, s=250, color=GREEN, zorder=3)
    ax.text(-1.2, y, n, ha="right", va="center", fontsize=20, fontweight="bold" if vr else "normal", color=INK, clip_on=False)
    ax.text(max(a, g) + 1.3, y, f"{a}% / {g}%", va="center", fontsize=17, fontweight="bold", color=GREEN if vr else INK)
ax.set_xlim(0, 42); ax.set_ylim(-0.7, len(I) - 0.3)
ax.set_xticks([0, 10, 20, 30, 40]); ax.set_xticklabels(["0%", "10%", "20%", "30%", "40%"]); ax.set_yticks([])
ax.grid(axis="x", color=FAINT, lw=1.2); ax.set_axisbelow(True); style(ax)
fig.text(0.20, 0.772, "\u25CF", fontsize=30, color=GRAY, va="center"); fig.text(0.235, 0.772, "Child asked for it", fontsize=21, fontweight="bold", va="center", color=MUTED)
fig.text(0.53, 0.772, "\u25CF", fontsize=30, color=GREEN, va="center"); fig.text(0.565, 0.772, "Parent plans to give it", fontsize=21, fontweight="bold", va="center", color=GREEN)
fig.savefig("kidtech/kidtech-reddit.png", dpi=100, facecolor="white"); plt.close(fig)

# ---------- 4. poverty lines
d = json.load(open("/home/claude/work/data/pov.json"))
yrs = d["years"]
fig = new()
title(fig, "80% Of The World Lives On Less Than\n$30 A Day, Down From 87% In 1990")
sub(fig, "Share of world population living on less than each amount per day,\n1990–2026, in 2021 dollars adjusted for prices", 0.855)
ax = fig.add_axes([0.11, 0.08, 0.66, 0.72])
for k, c, lw, lab in [("p30", GREEN, 5, "$30 a day"), ("p10", "#5aa888", 4, "$10 a day"), ("p3", DGRAY, 4, "$3 a day\n(extreme poverty)")]:
    s = d[k]; ax.plot(yrs, s, color=c, lw=lw, solid_joinstyle="round")
    ax.scatter([2026], [s[-1]], s=140, color=c, zorder=4); ax.scatter([1990], [s[0]], s=110, color=c, zorder=4)
    ax.text(2026.8, s[-1] + (1 if k != "p3" else 2), f"{round(s[-1])}%", va="center", fontsize=26, fontweight="bold", color=c, clip_on=False)
    ax.text(2026.8, s[-1] - (5 if k != "p3" else 4.5), "under " + lab, va="top", fontsize=18, color=c, clip_on=False, linespacing=1.1)
    ax.text(1990.6, s[0] + 2.6, f"{round(s[0])}%", fontsize=22, fontweight="bold", color=c)
ax.set_xlim(1989, 2026.5); ax.set_ylim(0, 100)
ax.set_xticks([1990, 2000, 2010, 2020, 2026]); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_yticklabels(["0", "25", "50", "75", "100%"])
ax.grid(axis="y", color=FAINT, lw=1.2); style(ax)
fig.savefig("pov30/pov30-reddit.png", dpi=100, facecolor="white"); plt.close(fig)
print("done")
