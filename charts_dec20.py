"""Matplotlib charts for Dec. 20, 2026 stories, phone-first (1080 px wide at 150 dpi).
Inflation-adjusted openings, MMR two-dose knowledge, CFP first-round home teams."""
import json, shutil, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
plt.rcParams["font.family"] = "Liberation Serif"
plt.rcParams["hatch.linewidth"] = 1.2
GREEN, INK, MUTED, DGRAY, GRAY, FAINT, LGREEN, RUST, LRUST = "#007a55", "#13241b", "#5f7268", "#8a9690", "#c5cec9", "#eef1ef", "#9fcdb9", "#2f3b35", "#9aa39e"
DPI = 150; W = 7.2  # 1080 px

def fig_(h):
    return plt.figure(figsize=(W, h), dpi=DPI, facecolor="white")
def head(fig, t, s):
    H = fig.get_figheight(); nl = t.count("\n") + 1
    fig.text(0.5, 1 - 0.28 / H, t, ha="center", va="top", fontsize=21, fontweight="bold", color=INK, linespacing=1.08)
    y = 0.28 + nl * 0.34 + 0.12
    fig.text(0.5, 1 - y / H, s, ha="center", va="top", fontsize=13, color=MUTED, linespacing=1.25)
    return y + (s.count("\n") + 1) * 0.24 + 0.1
def ax_at(fig, x0, top_in, w, h_in):
    H = fig.get_figheight()
    return fig.add_axes([x0, 1 - (top_in + h_in) / H, w, h_in / H])
def ticks(ax, s=12):
    ax.spines[["top", "right"]].set_visible(False); ax.spines[["left", "bottom"]].set_linewidth(2)
    ax.tick_params(labelsize=s, width=2, length=5)
    for t in ax.get_xticklabels() + ax.get_yticklabels(): t.set_fontweight("bold")
def key(fig, y_in, items, x0=0.06, gap=0.05):
    H = fig.get_figheight(); x = x0
    for c, t, hatch in items:
        if hatch: fig.patches.append(Rectangle((x, 1 - (y_in + 0.07) / H), 0.03, 0.14 / H, facecolor="white", hatch=hatch, edgecolor=c, lw=0, transform=fig.transFigure, figure=fig))
        else: fig.patches.append(Rectangle((x, 1 - (y_in + 0.07) / H), 0.03, 0.14 / H, color=c, transform=fig.transFigure, figure=fig))
        fig.text(x + 0.04, 1 - y_in / H, t, va="center", fontsize=12.5, fontweight="bold", color=INK)
        x += 0.04 + len(t) * 0.0128 + gap
def note(fig, t, yb=0.18):
    fig.text(0.5, yb / fig.get_figheight(), t, ha="center", va="bottom", fontsize=10.5, color=MUTED, linespacing=1.3)
def pair(ax, x, y, main, sub, mc=INK, sc=MUTED, ms=12.5, ss=10.5, italic=False, box=False):
    fig = ax.figure; t = ax.text(x, y, main, va="center", fontsize=ms, fontweight="bold", color=mc, zorder=6, bbox=dict(fc="white", ec="none", pad=1.5) if box else None)
    if not sub: return
    r = fig.canvas.get_renderer(); bb = t.get_window_extent(renderer=r)
    x1 = ax.transData.inverted().transform((bb.x1 + 7, bb.y0))[0]
    ax.text(x1, y, sub, va="center", fontsize=ss, color=sc, style="italic" if italic else "normal", zorder=6, bbox=dict(fc="white", ec="none", pad=1.5) if box else None)
def save(fig, path):
    fig.savefig(path, dpi=DPI, facecolor="white"); plt.close(fig)

# ================= 1. Box office
BO = json.load(open("/home/claude/work/dec20/bo.json"))[:10]
def bo_main(path):
    rows = [dict(t=b["title"], y=b["date"][:4], g=b["gross"], a=b["adj"]) for b in BO]
    rows.insert(1, dict(t="Avengers: Doomsday", y="", g=377, a=388, proj=True))
    fig = fig_(9)
    y = head(fig, "After Inflation, “Avengers: Endgame”\nStill Has The Biggest Opening", "Biggest U.S. and Canada opening weekends\nin November 2026 dollars")
    key(fig, y + 0.05, [(GREEN, "Gross at the time", None), (LGREEN, "Added by inflation", "////")], x0=0.05)
    top = y + 0.3; n = len(rows)
    ax = ax_at(fig, 0.05, top, 0.86, 9 - top - 1.0); ax.set_xlim(0, 530); ax.set_ylim(-0.45, n - 0.2)
    for i, r in enumerate(rows):
        yy = n - 1 - i
        if r.get("proj"):
            ax.barh(yy, r["g"], 0.42, color=RUST, zorder=2); ax.barh(yy, r["a"] - r["g"], 0.42, left=r["g"], color=LRUST, zorder=2)
            val, c, vc = "$377–388M", RUST, RUST
            pair(ax, 4, yy + 0.43, r["t"], "this weekend, projected", mc=RUST, sc=RUST, italic=True)
        else:
            ax.barh(yy, r["g"], 0.42, color=GREEN, zorder=2)
            ax.barh(yy, r["a"] - r["g"], 0.42, left=r["g"], color="white", hatch="////", edgecolor=LGREEN, lw=0, zorder=2)
            val, c, vc = f"${r['a']:.0f}M", INK, (GREEN if i == 0 else INK)
            pair(ax, 4, yy + 0.43, r["t"], r["y"])
        ax.text(r["a"] + 5, yy, val, va="center", fontsize=12.5, fontweight="bold", color=vc)
    ax.set_xlim(0, 530); ax.set_ylim(-0.45, n - 0.2); ax.set_yticks([])
    ax.set_xticks([0, 100, 200, 300, 400, 500]); ax.set_xticklabels(["0", "100", "200", "300", "400", "$500M"])
    ax.grid(axis="x", color=FAINT, lw=1, zorder=0); ax.set_axisbelow(True); ticks(ax)
    note(fig, "Adjusted with the consumer price index for each film’s opening month.\n“Doomsday” range: Boxoffice Pro and The Numbers, Dec. 19. Final figures due Monday.")
    save(fig, path)

def bo_raw(path):
    R = [("Avengers:\nDoomsday", 377, 388, "Dec. 2026"), ("Spider-Man:\nBrand New Day", 360.1, None, "July 2026"), ("Avengers:\nEndgame", 357.1, None, "Apr. 2019"), ("Spider-Man:\nNo Way Home", 260.1, None, "Dec. 2021"), ("Avengers:\nInfinity War", 257.7, None, "Apr. 2018")]
    fig = fig_(6.6)
    y = head(fig, "Without Inflation, “Doomsday”\nIs On Track For A Record", "Opening weekend gross at the time, millions")
    ax = ax_at(fig, 0.11, y + 0.25, 0.86, 6.6 - y - 1.05)
    for i, (n, g, hi, d) in enumerate(R):
        if hi:
            ax.bar(i, g, 0.66, color=RUST); ax.bar(i, hi - g, 0.66, bottom=g, color=LRUST)
            ax.text(i, hi + 8, "$377–388M", ha="center", fontsize=12, fontweight="bold", color=RUST)
        else:
            ax.bar(i, g, 0.66, color=GREEN if i == 1 else LGREEN)
            ax.text(i, g + 8, f"${g:.1f}M", ha="center", fontsize=12, fontweight="bold", color=INK)
        ax.text(i, -14, n, ha="center", va="top", fontsize=11, fontweight="bold", color=INK, linespacing=1.05)
        ax.text(i, -62, d, ha="center", va="top", fontsize=10, color=MUTED)
    ax.axhline(360.1, color=INK, lw=1.2, ls=(0, (4, 3)), zorder=0)
    ax.text(4.45, 400, "Record:\n$360.1M", ha="right", fontsize=11, fontweight="bold", color=INK, linespacing=1.05)
    ax.set_ylim(0, 470); ax.set_xlim(-0.5, 4.5); ax.set_xticks([]); ax.set_yticks([0, 100, 200, 300, 400])
    ax.grid(axis="y", color=FAINT, lw=1); ax.set_axisbelow(True); ticks(ax, 11)
    save(fig, path)

def bo_friday(path):
    R = [("Avengers: Doomsday", 75, 105, "Dec. 2026", RUST, LRUST), ("Spider-Man: Brand New Day", 72, 97.8, "July 2026", GREEN, LGREEN), ("Avengers: Endgame", 60, 97.5, "April 2019", GREEN, LGREEN)]
    fig = fig_(5.4)
    y = head(fig, "“Doomsday” Had The Biggest\nOpening Day Ever", "Opening-day gross in millions; the darker part of each bar\nis Thursday previews. Not adjusted for inflation")
    ax = ax_at(fig, 0.05, y + 0.1, 0.88, 5.4 - y - 0.65); ax.set_xlim(0, 215); ax.set_ylim(-0.4, 2.7)
    for i, (n, p, rest, d, c1, c2) in enumerate(R):
        yy = 2 - i
        ax.barh(yy, p, 0.46, color=c1); ax.barh(yy, rest, 0.46, left=p, color=c2)
        ax.text(p / 2, yy, f"${p:.0f}M", ha="center", va="center", fontsize=11.5, fontweight="bold", color="white")
        ax.text(p + rest + 4, yy, f"${p + rest:.1f}M".replace(".0M", "M"), va="center", fontsize=12.5, fontweight="bold", color=c1)
        pair(ax, 2, yy + 0.43, n, d)
    ax.set_xlim(0, 215); ax.set_ylim(-0.4, 2.7); ax.set_yticks([]); ax.set_xticks([0, 50, 100, 150, 200]); ax.set_xticklabels(["0", "50", "100", "150", "$200M"])
    ax.grid(axis="x", color=FAINT, lw=1); ax.set_axisbelow(True); ticks(ax, 11)
    save(fig, path)

# ================= 2. MMR
MC = [(GREEN, "white"), (DGRAY, "white"), ("#6e7b74", "white"), (GRAY, INK)]
def stack(ax, rows, cols):
    for i, r in enumerate(rows):
        yy = len(rows) - 1 - i; acc = 0
        for k, v in enumerate(r[1:]):
            ax.barh(yy, v - 0.4, 0.62, left=acc, color=cols[k][0])
            if v >= 6: ax.text(acc + v / 2, yy, f"{v}%", ha="center", va="center", fontsize=14, fontweight="bold", color=cols[k][1])
            acc += v
        ax.text(0.5, yy + 0.5, r[0], va="center", fontsize=12.5, fontweight="bold", color=INK)
    ax.set_xlim(0, 100); ax.set_ylim(-0.45, len(rows) - 0.05); ax.axis("off")
DOSE_KEY = [(GREEN, "Two (correct)", None), (DGRAY, "One", None), ("#6e7b74", "Every year", None), (GRAY, "Not sure", None)]
YRS = [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026]; CASES = [381, 1274, 13, 49, 121, 59, 285, 2289, 9210]
def cases_ax(ax, big=True):
    for xx, v in zip(YRS, CASES):
        ax.bar(xx, v, 0.72, color=GREEN if xx == 2026 else (LGREEN if xx == 2025 else GRAY))
        ax.text(xx, v + 170, f"{v:,}", ha="center", fontsize=12 if v >= 2000 else 10, fontweight="bold", color=GREEN if xx == 2026 else INK)
    ax.set_xticks(YRS); ax.set_xticklabels(["2018", "’19", "’20", "’21", "’22", "’23", "’24", "’25", "2026"]); ax.set_ylim(0, 10300)
    ax.set_yticks([0, 2500, 5000, 7500, 10000] if big else [0, 5000, 10000]); ax.set_yticklabels(["0", "2,500", "5,000", "7,500", "10,000"] if big else ["0", "5,000", "10,000"])
    ax.grid(axis="y", color=FAINT, lw=1); ax.set_axisbelow(True); ticks(ax, 11)
def ms_doses(path):
    fig = fig_(4.55)
    y = head(fig, "Fewer Than Half Know Kids Need\nTwo Doses Of The MMR Vaccine", "How many MMR doses do children need for full protection?\nShare of U.S. adults")
    stack(ax_at(fig, 0.05, y + 0.15, 0.9, 1.75), [("November 2026", 46, 7, 2, 44), ("August 2025", 42, 8, 1, 48)], MC)
    key(fig, y + 2.15, DOSE_KEY, x0=0.05, gap=0.035)
    note(fig, "Nov. 4–16, 2026, 1,851 adults, margin of error ±3.2 points.", 0.15)
    save(fig, path)
def ms_cases(path):
    fig = fig_(6.4)
    y = head(fig, "U.S. Measles Cases This Year Are\nFour Times Last Year’s Total", "Confirmed U.S. measles cases; 2026 through Dec. 17")
    cases_ax(ax_at(fig, 0.13, y + 0.2, 0.84, 6.4 - y - 0.75))
    save(fig, path)
def ms_death(path):
    R = [("10%", 10, GREEN, "white"), ("27%", 27, DGRAY, "white"), ("7%", 7, "#6e7b74", "white"), ("56%", 56, GRAY, INK)]
    fig = fig_(3.8)
    y = head(fig, "Only 10% Know How Often\nChildren With Measles Die", "How many children who get measles die? U.S. adults, Nov. 2026")
    ax = ax_at(fig, 0.05, y + 0.15, 0.9, 0.9); acc = 0
    for t, v, c, tc in R:
        ax.barh(0, v - 0.4, 0.8, left=acc, color=c); ax.text(acc + v / 2, 0, t, ha="center", va="center", fontsize=14, fontweight="bold", color=tc); acc += v
    ax.set_xlim(0, 100); ax.axis("off")
    key(fig, y + 1.3, [(GREEN, "About 1 in 1,000 (correct)", None), (DGRAY, "Underestimate", None)], x0=0.05)
    key(fig, y + 1.65, [("#6e7b74", "Overestimate", None), (GRAY, "Not sure", None)], x0=0.05)
    note(fig, "The CDC says about 1 to 3 of every 1,000 children who get measles die.", 0.15)
    save(fig, path)
def ms_reddit(path):
    fig = fig_(9)
    y = head(fig, "Fewer Than Half Of Americans Know\nKids Need Two MMR Vaccine Doses", "How many MMR doses do children need for full protection?\nShare of U.S. adults")
    stack(ax_at(fig, 0.05, y + 0.15, 0.9, 1.75), [("November 2026", 46, 7, 2, 44), ("August 2025", 42, 8, 1, 48)], MC)
    key(fig, y + 2.15, DOSE_KEY, x0=0.05, gap=0.035)
    y2 = y + 2.7
    fig.text(0.5, 1 - y2 / 9, "Meanwhile, U.S. Measles Cases Are\nFour Times Last Year’s Total", ha="center", va="top", fontsize=17, fontweight="bold", color=INK, linespacing=1.08)
    fig.text(0.5, 1 - (y2 + 0.68) / 9, "Confirmed cases; 2026 through Dec. 17", ha="center", va="top", fontsize=12, color=MUTED)
    cases_ax(ax_at(fig, 0.13, y2 + 1.05, 0.84, 9 - y2 - 1.45), big=False)
    save(fig, path)

# ================= 3. CFP
G = [("Ole Miss", "Tulane", 41, 10, 2025), ("Penn State", "SMU", 38, 10, 2024), ("Texas", "Boise State", 44, 18, 2026), ("Ohio State", "Tennessee", 42, 17, 2024),
     ("Oregon", "James Madison", 51, 34, 2025), ("Texas", "Clemson", 38, 24, 2024), ("Notre Dame", "Indiana", 27, 17, 2024), ("BYU", "Indiana", 31, 21, 2026),
     ("Miami", "Texas Tech", 35, 33, 2026), ("Tennessee", "Iowa", 24, 25, 2026), ("Texas A&M", "Miami", 3, 10, 2025), ("Oklahoma", "Alabama", 24, 34, 2025)]
def cfp_margin(path):
    fig = fig_(9)
    y = head(fig, "Home Teams Are 9-3 In First-Round\nCollege Football Playoff Games", "Home team’s margin in every first-round game\nof the 12-team playoff, points, 2024–2026")
    n = len(G); top = y + 0.15
    ax = ax_at(fig, 0.05, top, 0.88, 9 - top - 0.75); ax.set_xlim(-11.5, 36); ax.set_ylim(-1.05, n - 0.25)
    for i, (h, a, hs, as_, yr) in enumerate(G):
        yy = n - 1 - i; m = hs - as_; c = GREEN if m > 0 else RUST
        ax.barh(yy, m, 0.42, color=c, zorder=2)
        ax.text(m + 0.6 if m > 0 else 0.6, yy, f"{'+' if m > 0 else '−'}{abs(m)}", ha="left", va="center", fontsize=12.5, fontweight="bold", color=c, zorder=4)
        pair(ax, -11.5, yy + 0.43, f"{h} {hs}, {a} {as_}", str(yr) + (", 2OT" if h == "Miami" else ""), ms=12, box=True)
    avg = sum(g[2] - g[3] for g in G) / n
    ax.axvline(avg, color=DGRAY, lw=1.2, ls=(0, (4, 3)), zorder=1)
    ax.text(avg + 0.5, -0.75, f"Average +{avg:.0f}", fontsize=11, fontweight="bold", color=MUTED, va="center")
    ax.axvline(0, color="black", lw=2, zorder=3)
    ax.set_xlim(-11.5, 36); ax.set_ylim(-1.05, n - 0.25); ax.set_yticks([])
    ax.set_xticks([-10, 0, 10, 20, 30]); ax.set_xticklabels(["−10", "0", "+10", "+20", "+30"])
    ax.grid(axis="x", color=FAINT, lw=1, zorder=0); ax.set_axisbelow(True); ticks(ax, 11); ax.spines["left"].set_visible(False)
    note(fig, "Scores listed home team first. The higher seed always hosts.")
    save(fig, path)
def cfp_years(path):
    R = [(2024, 4, 0), (2025, 2, 2), (2026, 3, 1)]
    fig = fig_(4.4)
    y = head(fig, "Road Teams Won Twice In 2025\nAnd Once In 2026", "First-round College Football Playoff games by season")
    for k, (yr, w, l) in enumerate(R):
        ax = ax_at(fig, 0.04 + k * 0.32, y + 0.1, 0.28, 4.4 - y - 0.55); ax.set_xlim(0, 4); ax.set_ylim(0, 2.6); ax.axis("off")
        ax.text(2, 2.2, str(yr), ha="center", fontsize=16, fontweight="bold", color=INK)
        for j in range(4):
            win = j < w
            ax.add_patch(FancyBboxPatch((j + 0.1, 0.85), 0.8, 0.95, boxstyle="round,pad=0,rounding_size=0.08", color=GREEN if win else RUST))
            ax.text(j + 0.5, 1.32, "H" if win else "R", ha="center", va="center", fontsize=14, fontweight="bold", color="white")
        ax.text(2, 0.25, f"Home {w}-{l}", ha="center", fontsize=13.5, fontweight="bold", color=GREEN if w > l else INK)
    note(fig, "H = home team won    R = road team won", 0.12)
    save(fig, path)

if __name__ == "__main__":
    for d in ["opening", "mmr", "cfphome"]: os.makedirs(d, exist_ok=True)
    bo_main("opening/opening-adjusted.png"); bo_raw("opening/opening-raw.png"); bo_friday("opening/opening-friday.png")
    ms_doses("mmr/mmr-doses.png"); ms_cases("mmr/mmr-cases.png"); ms_death("mmr/mmr-death.png"); ms_reddit("mmr/mmr-reddit.png")
    cfp_margin("cfphome/cfphome-margin.png"); cfp_years("cfphome/cfphome-years.png")
    shutil.copy("opening/opening-adjusted.png", "opening/opening-reddit.png"); shutil.copy("cfphome/cfphome-margin.png", "cfphome/cfphome-reddit.png")
    print("ok")
