"""Reddit 4:5 images for Dec. 19, 2026 stories (BLS states, YouGov cancer cure, YouGov kids tech, OWID $30 poverty)."""
import json, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams["font.family"] = "Liberation Serif"
GREEN, INK, MUTED, DGRAY, GRAY, FAINT, LGREEN, RUST = "#007a55", "#13241b", "#5f7268", "#8a9690", "#c5cec9", "#eef1ef", "#9fcdb9", "#b5522b"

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

# ---------- 1. state tile map
js = open("laus/embed.js").read()
D = json.loads(re.search(r"var D=(\[\[.*?\]\]);", js).group(1).replace("'", '"'))
POS = {k: v for k, v in re.findall(r"(\w\w):\[(\d+,\d+)\]", re.search(r"var POS=\{(.*?)\};", js).group(1))}
def col(d):
    c = round(d[3] - d[2], 1)
    if not d[4]: return "#e4e8e6"
    if c > 0: return RUST if c >= 0.7 else "#d98a66"
    return GREEN if c <= -0.9 else "#3d9a77" if c <= -0.5 else "#8cc4ad"
fig = new()
title(fig, "Unemployment Fell In 24 States And D.C.\nOver The Past Year And Rose In 7")
sub(fig, "Change in the unemployment rate, November 2025 to November 2026,\npercentage points. U.S. rate: 4.0%, down 0.5 point", 0.855)
ax = fig.add_axes([0.03, 0.20, 0.94, 0.58]); ax.set_xlim(0, 12); ax.set_ylim(8, 0); ax.axis("off"); ax.set_aspect("equal")
for d in D:
    x, y = map(int, POS[d[0]].split(","))
    c = round(d[3] - d[2], 1); f = col(d); dark = d[4] and abs(c) >= 0.5
    ax.add_patch(Rectangle((x + 0.04, y + 0.04), 0.92, 0.92, color=f, lw=0))
    tc = "white" if dark else INK
    ax.text(x + 0.5, y + 0.38, d[0], ha="center", va="center", fontsize=19, fontweight="bold", color=tc)
    ax.text(x + 0.5, y + 0.72, ("+" if c > 0 else "−" if c < 0 else "") + f"{abs(c):.1f}", ha="center", va="center", fontsize=17, fontweight="bold", color=tc)
L = [(GREEN, "Fell 0.9+ pts"), ("#3d9a77", "Fell 0.5–0.8"), ("#8cc4ad", "Fell 0.2–0.4"), ("#e4e8e6", "Little changed*"), ("#d98a66", "Rose 0.4–0.6"), (RUST, "Rose 0.7+")]
for i, (c, t) in enumerate(L):
    x0 = 0.08 + (i % 3) * 0.31; y0 = 0.165 - (i // 3) * 0.04
    fig.patches.append(Rectangle((x0, y0 - 0.012), 0.025, 0.02, color=c, transform=fig.transFigure, figure=fig, ec="#999", lw=0.5))
    fig.text(x0 + 0.035, y0, t, va="center", fontsize=21, fontweight="bold", color=INK)
fig.text(0.5, 0.075, "*Change not statistically significant. November 2026 rates are preliminary.", ha="center", fontsize=18, color=MUTED)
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
