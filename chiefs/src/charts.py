"""Every chart in the Chiefs penalty review, Dec. 22, 2026 (matplotlib, phone-first, 1080 px wide).
Run from chiefs/: python3 src/charts.py FINAL.json ANSWER.json GAP.json [name ...]
The three files come from the analysis; games.json and seasons.json sit in this folder."""
import json, sys, datetime as dt
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.cm import ScalarMappable
plt.rcParams["font.family"] = "Liberation Serif"
GREEN, INK, MUTED, DK, GRAY, FAINT, LG = "#007a55", "#13241b", "#5f7268", "#2f3b35", "#c5cec9", "#eef1ef", "#9fcdb9"
F, A, Q = (json.load(open(f)) for f in sys.argv[1:4]); OUT = "."; DPI, W = 150, 7.2; ONLY = sys.argv[4:]
def fig_(h): return plt.figure(figsize=(W, h), dpi=DPI, facecolor="white")
def head(fig, t, s, fs=21):
    H = fig.get_figheight(); nl = t.count("\n") + 1
    fig.text(.5, 1 - .28 / H, t, ha="center", va="top", fontsize=fs, fontweight="bold", color=INK, linespacing=1.08)
    y = .28 + nl * .34 + .12; fig.text(.5, 1 - y / H, s, ha="center", va="top", fontsize=13.5, color=MUTED, linespacing=1.25)
    return y + (s.count("\n") + 1) * .25 + .1
def axat(fig, x0, top, w, h): H = fig.get_figheight(); return fig.add_axes([x0, 1 - (top + h) / H, w, h / H])
def bare(ax): ax.set_xticks([]); ax.set_yticks([]); [s.set_visible(False) for s in ax.spines.values()]
def bold(ax, s=12.5):
    ax.spines[["top", "right"]].set_visible(False); ax.spines[["left", "bottom"]].set_linewidth(2); ax.tick_params(labelsize=s, width=2, length=5)
    for t in ax.get_xticklabels() + ax.get_yticklabels(): t.set_fontweight("bold")
def note(fig, t, yb=.2): fig.text(.5, yb / fig.get_figheight(), t, ha="center", va="bottom", fontsize=11.5, color=MUTED, linespacing=1.3)
def lines(fig, x, y, t, fs, gap, **k):
    """Text block with even line spacing; y and gap in inches from the top."""
    for i, r in enumerate(t.split("\n")): fig.text(x, 1 - (y + i * gap) / fig.get_figheight(), r, va="baseline", fontsize=fs, **k)
def save(fig, n): fig.savefig(f"{OUT}/{n}.png", dpi=DPI, facecolor="white"); plt.close(fig)

def ten():
    rows = [("Pass interference erased a Chiefs interception", "Oct. 6, 2025, at Jaguars", -63), ("Pass interference on fourth-and-16", "Sept. 15, 2024, vs. Bengals", 54), ("Offside on Kadarius Toney erased a touchdown", "Dec. 10, 2023, vs. Bills", -43), ("Pass interference on fourth-and-9", "Sept. 26, 2021, vs. Chargers", -41),
            ("Illegal use of hands on fourth-and-1", "Jan. 2, 2022, at Bengals", -36), ("Offside on Dee Ford erased an interception", "Jan. 20, 2019, vs. Patriots, AFC title game", -35), ("Illegal use of hands erased a 21-yard gain", "Sept. 15, 2024, vs. Bengals", -30), ("47-yard pass interference on third-and-20", "Nov. 16, 2025, at Broncos", 29), ("Pass interference on third-and-10", "Nov. 22, 2020, at Raiders", -28), ("Offside erased a fumbled snap", "Nov. 22, 2020, at Raiders", -26)]
    fig = fig_(9.6); y = head(fig, "Eight Of The 10 Biggest Flags\nWent Against The Chiefs", "Change in the Chiefs’ chance of winning, in percentage points,\nMahomes starts since 2018")
    ax = axat(fig, .045, y + .02, .91, 9.6 - y - .18); bare(ax); ax.set_xlim(-72, 66); ax.set_ylim(len(rows) - .3, -.62)
    for i, (a, b, v) in enumerate(rows):
        c = GREEN if v > 0 else DK; ax.text(-72, i - .27, a, fontsize=14, fontweight="bold", color=INK, va="center"); ax.text(-72, i - .02, b, fontsize=12, color=MUTED, va="center")
        ax.barh(i + .3, v, .27, color=c, zorder=3); ax.text(v + (1.6 if v > 0 else -1.6), i + .3, f"{'+' if v > 0 else '−'}{abs(v)}", fontsize=14.5, fontweight="bold", color=c, va="center", ha="left" if v > 0 else "right")
    for i in range(len(rows)): ax.plot([0, 0], [i + .12, i + .48], color="black", lw=2, zorder=4)
    save(fig, "chiefs-ten")

def rough():
    fig = fig_(8.4); y = head(fig, "Mahomes Draws Roughing Calls\nAt The League’s Average Rate", "Roughing and late-hit flags, and hits taken (including runs),\nquarterbacks with at least 300 hits, 2018–2026")
    ax = axat(fig, .1, y + .1, .85, 8.4 - y - .95); R = F["rate"]; ax.set_xlim(200, 1950); ax.set_ylim(0, 72)
    ax.plot([200, 1950], [200 * R / 100, 1950 * R / 100], color=DK, lw=1.8, ls=(0, (5, 4)), zorder=1); ax.text(1665, 45.2, "League average,\n3.1 per 100 hits", fontsize=13, color=DK, ha="left", va="center", linespacing=1.15, style="italic")
    L = {"J.Allen": ("Josh Allen", -14, 6, "right"), "L.Jackson": ("Lamar Jackson", 0, -17, "center"), "J.Burrow": ("Joe Burrow", 10, -16, "left"), "J.Hurts": ("Jalen Hurts", 0, -17, "center"), "D.Prescott": ("Dak Prescott", -9, 9, "right"), "B.Mayfield": ("Baker Mayfield", -9, 6, "right"), "R.Fitzpatrick": ("Ryan Fitzpatrick", 9, 8, "left"), "R.Wilson": ("Russell Wilson", 9, -10, "left")}
    for n, h, c, m in F["rough"]:
        ax.scatter(h, c, s=210 if m else 62, color=GREEN if m else GRAY, edgecolor="white" if m else "#9aa8a1", lw=1.4 if m else .8, zorder=5 if m else 3)
        if n in L: t, dx, dy, ha = L[n]; ax.annotate(t, (h, c), (dx, dy), textcoords="offset points", fontsize=12.5, color=INK, ha=ha, va="center")
        if m: ax.annotate(f"Patrick Mahomes\n{c} flags on {h:,} hits", (h, c), (6, 25), textcoords="offset points", fontsize=15, fontweight="bold", color=GREEN, ha="right", va="center", linespacing=1.15)
    ax.set_xlabel("Hits Taken", fontsize=14, fontweight="bold", labelpad=6); ax.set_ylabel("Flags Drawn", fontsize=14, fontweight="bold"); ax.set_xticks([500, 1000, 1500]); ax.set_xticklabels(["500", "1,000", "1,500"]); ax.set_yticks([0, 20, 40, 60]); ax.grid(color=FAINT, zorder=0); ax.set_axisbelow(True); bold(ax, 13); save(fig, "chiefs-rough")

def ints():
    N = {"P.Mahomes": "Patrick Mahomes", "B.Roethlisberger": "Ben Roethlisberger", "J.Burrow": "Joe Burrow", "C.Wentz": "Carson Wentz", "R.Tannehill": "Ryan Tannehill", "A.Rodgers": "Aaron Rodgers", "G.Smith": "Geno Smith", "R.Wilson": "Russell Wilson", "D.Watson": "Deshaun Watson"}
    rows = [[N.get(r[0], r[0])] + r[1:5] for r in F["ints"]] + [["All quarterbacks"] + F["int_avg"]]
    fig = fig_(9.0); y = head(fig, "One In Five Mahomes Interceptions\nHas Been Wiped Out", "Share of interceptions erased by a flag or replay since 2018,\nquarterbacks with at least 40 thrown"); H = 9.0
    x = .055
    for c, t in ((GREEN, "Free play (offside)"), (LG, "Other fouls"), (GRAY, "Replay")): fig.patches.append(Rectangle((x, 1 - (y + .16) / H), .03, .15 / H, color=c, transform=fig.transFigure, figure=fig)); fig.text(x + .04, 1 - (y + .09) / H, t, va="center", fontsize=13, fontweight="bold", color=INK); x += .04 + len(t) * .0133 + .045
    ax = axat(fig, .055, y + .4, .89, H - y - .6); bare(ax); ax.set_xlim(0, 24.5); ax.set_ylim(len(rows) - .35, -.55)
    for i, (n, tot, fr, ju, rp) in enumerate(rows):
        avg = n == "All quarterbacks"; yb = i + (.18 if avg else 0); m = n.startswith("Patrick"); ax.text(0, yb - .27, n, fontsize=15 if m else 14, fontweight="bold", color=GREEN if m else INK, va="center"); l = 0
        for v, c in ((fr, GREEN), (ju, LG), (rp, GRAY)): ax.barh(yb + .12, 100 * v / tot, .36, left=l, color=c); l += 100 * v / tot
        e = fr + ju + rp; ax.text(l + .4, yb + .12, f"{100 * e / tot:.0f}%", fontsize=15 if m else 14, fontweight="bold", color=GREEN if m else INK, va="center"); ax.text(l + (2.5 if e / tot >= .095 else 2.05), yb + .12, f"{e:,} of {tot:,}", fontsize=12, color=MUTED, va="center")
        if avg: ax.plot([0, 24.5], [yb - .56] * 2, color=INK, lw=1.4)
    save(fig, "chiefs-interceptions")

def po():
    rows = [("Chiefs", 17, 3, "2019–2025"), ("Colts", 13, 7, "2000–2014"), ("Patriots", 13, 5, "2014–2026"), ("Steelers", 12, 8, "2003–2017"), ("Packers", 11, 9, "2005–2020"), ("Ravens", 10, 10, "2010–2025"), ("Eagles", 10, 10, "2000–2018"), ("Seahawks", 10, 11, "2000–2016"), ("49ers", 10, 10, "2003–2024"), ("Rams", 9, 7, "2002–2026")]
    fig = fig_(8.9); H = 8.9; y = head(fig, "The Chiefs’ Opponents Drew More Flags\nIn 17 Of 21 Playoff Games", "Each team’s best stretch of 21 straight playoff games since 1999,\nby which side was flagged more"); x = .12
    for c, t in ((GREEN, "Opponent"), (FAINT, "Even"), (DK, "Team itself")): fig.patches.append(Rectangle((x, 1 - (y + .16) / H), .026, .15 / H, facecolor=c, edgecolor="#b9c4be" if c == FAINT else c, lw=1, transform=fig.transFigure, figure=fig)); fig.text(x + .036, 1 - (y + .09) / H, t + (" flagged more" if t != "Even" else ""), va="center", fontsize=13, fontweight="bold", color=INK); x += .036 + len(t + (" flagged more" if t != "Even" else "")) * .0128 + .04
    ax = axat(fig, .05, y + .4, .9, H - y - .55); bare(ax); ax.set_xlim(0, 23.6); ax.set_ylim(len(rows) - .3, -.5)
    for i, (n, w, l, d) in enumerate(rows):
        m = i == 0; ax.text(0, i - .29, n, fontsize=15 if m else 14, fontweight="bold", color=GREEN if m else INK, va="center"); ax.text(23.6, i - .29, d, fontsize=12, color=MUTED, ha="right", va="center")
        for k in range(21): c = GREEN if k < w else (FAINT if k < 21 - l else DK); c = c if m or c == FAINT else (LG if k < w else "#8a9690"); ax.add_patch(Rectangle((k * 1.0 + .06, i - .1), .88, .42, facecolor=c, edgecolor="#b9c4be" if k >= w and k < 21 - l else "none", lw=.9))
        ax.text(23.6, i + .11, f"{w}", fontsize=18 if m else 16, fontweight="bold", color=GREEN if m else INK, ha="right", va="center")
    save(fig, "chiefs-playoffs")

def uncalled():
    rows = F["index"]; fig = fig_(6.9); H = 6.9; y = head(fig, "Chiefs Fouls Get Called More Often\nThan Expected In Four Of Five Checks", "Flags on the Chiefs per chance to throw one, where 100 is\nthe rate expected of an average team")
    ax = axat(fig, .055, y + .22, .89, H - y - .5); bare(ax); ax.set_xlim(0, 177); ax.set_ylim(len(rows) - .35, -.5); ax.plot([100, 100], [-.42, len(rows) - .38], color=INK, lw=1.6, ls=(0, (4, 3)), zorder=5); ax.text(100, -.52, "Average, 100", ha="center", va="bottom", fontsize=12.5, fontweight="bold", color=INK)
    for i, (n, v, s) in enumerate(rows):
        c = DK if v > 100 else GREEN; ax.text(0, i - .23, n, fontsize=14.5, fontweight="bold", color=INK, va="center", bbox=dict(fc="white", ec="none", pad=1.2), zorder=6); ax.barh(i + .13, v, .33, color=c, zorder=3); ax.text(max(v, 100) + 3, i + .13, f"{v}", fontsize=17, fontweight="bold", color=c, va="center"); ax.text(max(v, 100) + 17.5 - (3.5 if v < 100 else 0), i + .13, s.replace(", ", ",\n"), fontsize=11.5, color=MUTED, va="center", linespacing=1.1)
    save(fig, "chiefs-uncalled")

def search():
    H = 9.0; fig = fig_(H); y = head(fig, "Searches For The Chiefs And The Refs\nPeak In The Playoffs", "U.S. Google searches for “chiefs refs” by week, and what flags\nwere worth to the Chiefs in each game, August 2022 to now")
    a = axat(fig, .1, y + .3, .86, 2.75); b = axat(fig, .1, y + 3.75, .86, H - y - 4.25); D = lambda s: dt.date.fromisoformat(s); x0, x1 = dt.date(2022, 7, 20), dt.date(2027, 1, 25)
    w = F["week"]; X = [D(i) + dt.timedelta(days=3) for i, _ in w]; Y = [v for _, v in w]; a.fill_between(X, Y, color=LG, lw=0); a.plot(X, Y, color=GREEN, lw=1.8); a.set_ylim(0, 112); a.set_yticks([0, 50, 100])
    for s, v, t, dx, ha in (("2025-01-29", 100, "Bills in the\nAFC title game", -9, "right"), ("2023-02-01", 22, "Bengals,\nAFC title game", 0, "center"), ("2025-10-15", 24, "Lions", 0, "center"), ("2026-12-20", 25, "Patriots,\nMonday", 6, "right")): a.annotate(t, (D(s), v), (dx, 7 if ha != "right" or v < 90 else -12), textcoords="offset points", fontsize=12.5, fontweight="bold", color=GREEN, ha=ha, va="bottom" if v < 90 else "center", linespacing=1.1)
    fig.text(.1, 1 - (y + .13) / H, "Search interest, 100 = peak week", fontsize=13.5, fontweight="bold", color=INK, va="center"); fig.text(.1, 1 - (y + 3.55) / H, "Points gained or lost from flags, by game", fontsize=13.5, fontweight="bold", color=INK, va="center")
    for d, v, s, o, p in F["games"]: b.bar(D(d), v, width=6.2, color=GREEN if v > 0 else DK, zorder=3)
    b.axhline(0, color="black", lw=2, zorder=4); b.set_ylim(-19, 19); b.set_yticks([-10, 0, 10]); b.set_yticklabels(["−10", "0", "+10"])
    for s, v, t, dx in (("2022-12-18", -14.6, "at Texans", 0), ("2023-09-17", -13.5, "at Jaguars", 0), ("2025-10-06", -14.3, "at Jaguars", 0), ("2025-11-16", 15.2, "at Broncos", 0), ("2023-12-17", 10.1, "at Patriots", 0)): b.annotate(t, (D(s), v), (dx, 4 if v > 0 else -4), textcoords="offset points", fontsize=12, color=INK, ha="center", va="bottom" if v > 0 else "top")
    for ax in (a, b): ax.set_xlim(x0, x1); ax.set_xticks([dt.date(k, 1, 1) for k in range(2023, 2028)]); ax.set_xticklabels([str(k) for k in range(2023, 2028)]); ax.grid(axis="x", color="#dfe5e2", zorder=0); ax.set_axisbelow(True); bold(ax, 13)
    save(fig, "chiefs-searches")

SJ = json.load(open("seasons.json")); N = SJ["nick"]; GJ = json.load(open("games.json"))
sg = lambda v, d=1: ("+" if round(v, d) > 0 else "−" if round(v, d) < 0 else "") + f"{abs(v):.{d}f}"
TITLE = "Penalties Help The Chiefs At Home\nAnd Hurt Them On The Road"; RANK = "The Chiefs Rank 29th In The Regular\nSeason And 3rd In The Playoffs"
K4 = [("Regular season at home", "reg_home"), ("Regular season on the road", "reg_road"), ("Playoffs at home", "po_home"), ("Playoffs elsewhere", "po_else")]
def four(ax, f1, f2, f3, lo, hi):
    """The Chiefs in four settings. Label sits on the empty side of the zero line."""
    ax.set_xlim(lo, hi); ax.set_ylim(4.12, -.5); bare(ax)
    for y, (a, k) in zip((0, 1, 2.45, 3.45), K4):
        v, n = Q["kc"][k][:2]; up = v > 0; c = GREEN if up else DK; ha = "right" if up else "left"; x = -.16 if up else .16
        ax.barh(y, v, .62, color=c, zorder=3); ax.text(v + (.13 if up else -.13), y, sg(v), ha="left" if up else "right", va="center", fontsize=f1, fontweight="bold", color=c); ax.text(x, y - .02, a, ha=ha, va="bottom", fontsize=f2, fontweight="bold", color=INK); ax.text(x, y + .04, f"{n} games", ha=ha, va="top", fontsize=f3, color=MUTED)
    for u, w in ((-.48, 1.48), (1.97, 3.93)): ax.plot([0, 0], [u, w], color="black", lw=2.4, zorder=4)
def gaps(ax, names, f1, f2):
    """Home minus road for every team."""
    d = Q["gap"]; assert d[0][0] == "KC"; ax.set_xlim(-.7, 31.7); bare(ax); ax.bar(range(32), [v for _, v in d], .74, color=[GREEN if t == "KC" else GRAY for t, _ in d], zorder=3); ax.plot([-.7, 31.7], [0, 0], color="black", lw=2.2, zorder=4)
    if names:
        for i, (t, v) in enumerate(d): m = t == "KC"; ax.text(i, -.12 if v > -.03 else v - .12, N[t], rotation=90, ha="center", va="top", fontsize=names * (1.12 if m else 1), fontweight="bold" if m else "normal", color=GREEN if m else INK, clip_on=False)
    ax.text(.62, d[0][1] - .02, f"Chiefs {sg(d[0][1])}", ha="left", va="top", fontsize=f1, fontweight="bold", color=GREEN); ax.text(1.55, d[1][1] + .1, f"{N[d[1][0]]} {sg(d[1][1])}", ha="left", va="bottom", fontsize=f2, color=MUTED)
def answer():
    """The one figure: do flags favor the Chiefs? It depends where they play, more than for any other team."""
    H = 9.0; fig = fig_(H); fig.text(.5, 1 - .24 / H, TITLE, ha="center", va="top", fontsize=24, fontweight="bold", color=INK, linespacing=1.05)
    lines(fig, .5, 1.24, "Net points per game the Chiefs have gained or lost from flags\nsince Patrick Mahomes became the starter in 2018", 13.5, .215, ha="center", color=MUTED); four(axat(fig, .05, 1.85, .9, 3.05), 20, 14.5, 12.5, -5.2, 4.6)
    lines(fig, .5, 5.43, "The Gap Between Home And Road Is The NFL’s Widest", 16, .2, ha="center", fontweight="bold", color=INK); lines(fig, .5, 5.7, "Home minus road, points per game, every team’s regular seasons since 2018", 12.6, .2, ha="center", color=MUTED); ax = axat(fig, .05, 5.86, .905, 2.05); gaps(ax, 11.5, 16, 13); ax.set_ylim(-1.0, 4.0); save(fig, "chiefs-answer")
def answer_phone():
    H = 9.6; fig = fig_(H); fig.text(.5, 1 - .22 / H, TITLE, ha="center", va="top", fontsize=30, fontweight="bold", color=INK, linespacing=1.04); lines(fig, .5, 1.45, "Net points per game from flags since\n2018, when Mahomes became the starter", 19, .3, ha="center", color=MUTED)
    four(axat(fig, .015, 2.1, .97, 4.05), 28, 18, 17, -5.0, 5.35); lines(fig, .5, 6.78, "The NFL’s Widest Home-Road Gap", 23, .3, ha="center", fontweight="bold", color=INK); lines(fig, .5, 7.12, "Home minus road, points per game, all 32 teams", 17.5, .3, ha="center", color=MUTED); ax = axat(fig, .04, 7.3, .92, 2.1); gaps(ax, 0, 25, 19); ax.set_ylim(-1.05, 4.05); save(fig, "chiefs-answer-phone")
def wide():
    """The same answer at link-preview size."""
    H = 628 / 150; fig = plt.figure(figsize=(8, H), dpi=DPI, facecolor="white"); fig.text(.5, 1 - .17 / H, TITLE.replace("\n", " "), ha="center", va="top", fontsize=19, fontweight="bold", color=INK); four(axat(fig, .01, .82, .56, 3.1), 18, 12.2, 11, -5.7, 4.7)
    lines(fig, .785, 1.06, "Home Minus Road, All 32 Teams", 14, .2, ha="center", fontweight="bold", color=INK); ax = axat(fig, .6, 1.2, .37, 2.35); gaps(ax, 0, 17, 13.5); ax.set_ylim(-1.05, 4.05); lines(fig, .785, 3.86, "Points per game from flags since 2018", 12, .2, ha="center", color=MUTED); save(fig, "chiefs-lead")
def rank():
    """Every team, regular season and playoffs, on one scale."""
    H = 9.0; fig = fig_(H); fig.text(.5, 1 - .26 / H, RANK, ha="center", va="top", fontsize=23, fontweight="bold", color=INK, linespacing=1.05)
    fig.text(.5, 1 - 1.13 / H, "Net points per game each NFL team has gained or lost from\nflags since Patrick Mahomes became the starter in 2018", ha="center", va="top", fontsize=13.5, color=MUTED, linespacing=1.22)
    top, rh, x0, x1, w = 2.42, .1965, -3.9, 3.0, .455
    for key, x, name, verdict in (("reg", .035, "Regular Season", "Chiefs rank 29th of 32"), ("po", .51, "Playoffs", "Chiefs rank 3rd of 17")):
        d = A[key]; n = len(d); ax = axat(fig, x, top, w, rh * n); bare(ax); ax.set_xlim(x0, x1); ax.set_ylim(n - .5, -.5)
        assert [t for t, _, _ in d].index("KC") + 1 == (29 if key == "reg" else 3) and n == (32 if key == "reg" else 17)
        for i, (t, v, g) in enumerate(d):
            m = t == "KC"; c = GREEN if m else INK; k = dict(va="center_baseline", fontweight="bold" if m else "normal"); up = v > 0; ax.barh(i, v, .74, color=GREEN if m else GRAY, zorder=3)
            ax.text(-.13 if up else .13, i, N[t], ha="right" if up else "left", fontsize=14 if m else 11.8, color=c, **k); ax.text(v + (.1 if up else -.1), i, sg(v), ha="left" if up else "right", fontsize=14 if m else 11, color=GREEN if m else MUTED, **k)
        ax.plot([0, 0], [-.5, n - .5], color="black", lw=2.2, zorder=4); c = x + w * -x0 / (x1 - x0)
        fig.text(c, 1 - (top - .45) / H, name, ha="center", va="center", fontsize=17, fontweight="bold", color=INK); fig.text(c, 1 - (top - .17) / H, verdict, ha="center", va="center", fontsize=14, fontweight="bold", color=GREEN)
    b = top + rh * 17 + .55; lines(fig, .767, b, "The Chiefs played 14 of\ntheir 21 playoff games at\nhome. By chance alone, some\nteam would be this far\nahead 37% of the time.", 14.5, .245, ha="center", color=INK)
    lines(fig, .767, b + 1.5, "Playoff ranking includes teams\nwith at least five games.", 11.8, .19, ha="center", color=MUTED); save(fig, "chiefs-rank")
def rank_phone():
    """The same figure for phone screens: bigger type, taller rows."""
    rh = .3; H = 3.02 + rh * 32 + .2; fig = fig_(H); fig.text(.5, 1 - .22 / H, RANK, ha="center", va="top", fontsize=29, fontweight="bold", color=INK, linespacing=1.04)
    lines(fig, .5, 1.6, "Net points per game from flags since 2018,\nwhen Mahomes became the starter", 19.5, .3, ha="center", color=MUTED); top = 3.02
    for key, x, w, x0, x1, name, verdict in (("reg", .01, .44, -3.55, 3.0, "Regular Season", "29th of 32 teams"), ("po", .455, .54, -4.6, 3.44, "Playoffs", "3rd of 17 teams")):
        d = A[key]; n = len(d); ax = axat(fig, x, top, w, rh * n); bare(ax); ax.set_xlim(x0, x1); ax.set_ylim(n - .5, -.5)
        for i, (t, v, g) in enumerate(d):
            m = t == "KC"; c = GREEN if m else INK; k = dict(va="center_baseline", fontweight="bold" if m else "normal"); up = v > 0; ax.barh(i, v, .74, color=GREEN if m else GRAY, zorder=3)
            ax.text(-.15 if up else .15, i, N[t], ha="right" if up else "left", fontsize=20.5 if m else 18, color=c, **k); ax.text(v + (.12 if up else -.12), i, sg(v), ha="left" if up else "right", fontsize=20.5 if m else 16.5, color=GREEN if m else MUTED, **k)
        ax.plot([0, 0], [-.5, n - .5], color="black", lw=2.6, zorder=4); c = x + w * -x0 / (x1 - x0)
        fig.text(c, 1 - (top - .56) / H, name, ha="center", va="center", fontsize=23, fontweight="bold", color=INK); fig.text(c, 1 - (top - .2) / H, verdict, ha="center", va="center", fontsize=19.5, fontweight="bold", color=GREEN)
    b = top + rh * 17 + .75; lines(fig, .74, b, "The Chiefs played\n14 of their 21 playoff\ngames at home. By\nchance alone, some\nteam would be this far\nahead 37% of the time.", 20.5, .36, ha="center", color=INK)
    lines(fig, .74, b + 2.3, "Playoff ranking includes\nteams with at least\nfive games.", 16.5, .28, ha="center", color=MUTED); save(fig, "chiefs-rank-phone")
def five():
    """Same split on five ways of counting."""
    H = 8.1; fig = fig_(H); y = head(fig, "The Split Holds On Five Ways\nOf Counting Penalties", "The Chiefs among NFL teams since 2018. Each gray dot is a team,\nand dots farther right mean flags helped that team more.")
    T = {(t["sec"], t["name"]): t for t in A["tests"]}; rows = [("Points from all flags", "Points from\nall flags"), ("Flag count", "Number\nof flags"), ("Penalty yards", "Penalty\nyards"), ("Judgment calls", "Judgment\ncalls"), ("Late flags in close games", "Late flags in\nclose games")]; rh = .455; top = y + .32
    for sec, lab in (("reg", "Regular Season"), ("po", "Playoffs")):
        ax = axat(fig, .235, top + .18, .565, rh * 5); bare(ax); ax.set_xlim(-3.1, 3.1); ax.set_ylim(4.5, -.5); ax.plot([0, 0], [-.5, 4.5], color="black", lw=2.2, zorder=2); fig.text(.235 + .565 / 2, 1 - (top - .02) / H, lab, ha="center", va="center", fontsize=17, fontweight="bold", color=INK)
        for i, (k, nm) in enumerate(rows):
            t = T[(sec, k)]; r = t["rank"]; o = {1: "1st", 2: "2nd", 3: "3rd", 23: "23rd", 32: "32nd"}.get(r, f"{r}th"); ax.plot([-3.1, 3.1], [i, i], color="#dfe5e2", lw=1.4, zorder=1); ax.scatter(np.clip(t["others"], -3, 3), [i] * len(t["others"]), s=58, color=GRAY, edgecolor="#8f9d96", lw=.8, zorder=3); ax.scatter(t["z"], i, s=260, color=GREEN, edgecolor="white", lw=1.6, zorder=5)
            lines(fig, .235 - .02, top + .18 + rh * (i + .5) - .035, nm, 13.2, .185, ha="right", fontweight="bold", color=INK); ax.text(3.32, i, f"{o} of {t['n']}", ha="left", va="center", fontsize=14, fontweight="bold", color=GREEN)
        if sec == "reg": fig.text(.235, 1 - (top - .02) / H, "Hurt more", ha="left", va="center", fontsize=13, color=MUTED, style="italic"); fig.text(.8, 1 - (top - .02) / H, "Helped more", ha="right", va="center", fontsize=13, color=MUTED, style="italic")
        top += rh * 5 + .66
    save(fig, "chiefs-five")
CM = LinearSegmentedColormap.from_list("flags", ["#2f3b35", "#8a9690", "#f3f5f4", "#5fb18f", "#00543b"]); NM = Normalize(-12, 12)
def grid(phone):
    """Heat map of every start: home games, games away from Arrowhead, playoffs. The page lays an invisible tap layer over it, so positions go into games.json."""
    G = GJ["games"]; ys = sorted({g[1] for g in G}); blk = lambda g: 2 if g[2] > 18 else (0 if g[3] == 1 else 1); cnt = {}; pos = []
    for g in G:
        b = blk(g)
        if b == 2: pos.append((2, g[2] - 19)); continue
        cnt[(g[1], b)] = cnt.get((g[1], b), 0) + 1; pos.append((b, cnt[(g[1], b)] - 1))
    n0, n1 = (max(c for b, c in pos if b == q) + 1 for q in (0, 1)); PG = .8; off = (0, n0 + PG, n0 + n1 + 2 * PG); cols = off[2] + 4; X = [off[b] + c for b, c in pos]; x0, wid = (.075, .915) if not phone else (.1, .89); u = wid * W / cols; rh = u * (.92 if not phone else 1.4); H = 1.72 + rh * len(ys) + 1.36 + (.1 if phone else 0)
    fig = fig_(H); y = head(fig, "What Flags Were Worth In Every Mahomes Start", "Net points the Chiefs gained (green) or lost (gray) from penalties", fs=19.5); top = y + .62; ax = axat(fig, x0, top, wid, rh * len(ys)); bare(ax); ax.set_xlim(0, cols); ax.set_ylim(len(ys), 0)
    for g, x in zip(G, X):
        r, v = ys.index(g[1]), g[7]; ax.add_patch(Rectangle((x, r), 1, 1, facecolor=CM(NM(v)), edgecolor="white", lw=1.6))
        if not phone: s = f"{abs(v):.0f}"; ax.text(x + .5, r + .52, "0" if s == "0" else ("+" if v > 0 else "−") + s, ha="center", va="center", fontsize=10.4 if abs(v) >= 9.5 else 11.4, color="white" if abs(v) > 5.5 else INK)
    for i, k in enumerate(ys): ax.text(-.2, i + .52, str(k), ha="right", va="center", fontsize=13.5, fontweight="bold", color=INK)
    for k, n in enumerate(("WC", "Div", "Conf", "SB")): ax.text(off[2] + k + .5, -.12, n, ha="center", va="bottom", fontsize=10, color=MUTED)
    f = lambda q: x0 + wid * q / cols; b0 = top + rh * len(ys); mid = (off[0] + n0 / 2, off[1] + n1 / 2, off[2] + 2); av = [np.mean([g[7] for g, p in zip(G, pos) if p[0] == q]) for q in range(3)]; ct = [sum(p[0] == q for p in pos) for q in range(3)]
    for c, n, v, m in zip(mid, ("At Arrowhead", "Away From Arrowhead", "Playoffs"), av, ct):
        fig.text(f(c), 1 - (top - (.12 if n != "Playoffs" else .33)) / H, n, ha="center", va="bottom", fontsize=14.5, fontweight="bold", color=INK); fig.text(f(c), 1 - (b0 + .12) / H, sg(v) + (" a game" if n != "Playoffs" else ""), ha="center", va="top", fontsize=19 if not phone else 20, fontweight="bold", color=GREEN if v > 0 else DK); fig.text(f(c), 1 - (b0 + .45) / H, f"{m} games", ha="center", va="top", fontsize=12.5 if not phone else 14, color=MUTED)
    b = b0 + .84; cx = fig.add_axes([f(3), 1 - (b + .18) / H, f(cols - 3) - f(3), .18 / H]); cb = fig.colorbar(ScalarMappable(NM, CM), cax=cx, orientation="horizontal", ticks=[-12, -6, 0, 6, 12]); cb.ax.set_xticklabels(["−12 points", "−6", "0", "+6", "+12 points"], fontsize=12, fontweight="bold", color=INK); cb.outline.set_linewidth(1.6); cb.ax.tick_params(width=1.6, length=4)
    GJ["col"] = [round(x, 3) for x in X]; GJ["cols"] = round(cols, 3); GJ.setdefault("geo", {})["m" if phone else "d"] = [round(v, 5) for v in (x0, top / H, wid, rh * len(ys) / H)]; print("grid averages", [round(float(v), 2) for v in av], ct); save(fig, "chiefs-grid" + ("-phone" if phone else ""))
FULL = dict(ARI="Arizona", ATL="Atlanta", BAL="Baltimore", BUF="Buffalo", CAR="Carolina", CHI="Chicago", CIN="Cincinnati", CLE="Cleveland", DAL="Dallas", DEN="Denver", DET="Detroit", GB="Green Bay", HOU="Houston", IND="Indianapolis", JAX="Jacksonville", KC="Kansas City", LA="Los Angeles", LAC="Los Angeles", LV="Las Vegas", MIA="Miami", MIN="Minnesota", NE="New England", NO="New Orleans", NYG="New York", NYJ="New York", PHI="Philadelphia", PIT="Pittsburgh", SEA="Seattle", SF="San Francisco", TB="Tampa Bay", TEN="Tennessee", WAS="Washington")
def seasons():
    """One image per team and per quarterback with 48 or more starts, for the picker."""
    import os; from PIL import Image; os.makedirs("s", exist_ok=True); Y = 6.4; allT = {k: v for k, v in SJ["teams"].items()}; allQ = {k: v[2] for k, v in SJ["qbs"].items()}; todo = [("t", k) for k in allT] + [("q", k) for k, v in SJ["qbs"].items() if v[1] >= 48]
    for mode, base in (("t", allT), ("q", allQ)):
        H = 6.1; fig = fig_(H); ttl = fig.text(.5, 1 - .2 / H, "", ha="center", va="top", fontsize=22, fontweight="bold", color=INK); fig.text(.5, 1 - .66 / H, "Net points per " + ("game" if mode == "t" else "start") + " from flags in each regular season.\nEach gray dot is another " + ("team." if mode == "t" else "quarterback with at least eight starts."), ha="center", va="top", fontsize=13.5, color=MUTED, linespacing=1.22)
        ax = axat(fig, .085, 1.34, .895, H - 1.77); pts = np.array([(d[0], np.clip(d[1], -Y + .1, Y - .1)) for v in base.values() for d in v]); ax.scatter(pts[:, 0], pts[:, 1], s=17, color=GRAY, lw=0, zorder=2); ax.axhline(0, color="black", lw=2, zorder=3); ax.set_xlim(1998.2, 2026.8); ax.set_ylim(-Y, Y); ax.set_yticks([-6, -4, -2, 0, 2, 4, 6]); ax.set_yticklabels(["−6", "−4", "−2", "0", "+2", "+4", "+6"]); ax.set_xticks([2000, 2005, 2010, 2015, 2020, 2025]); ax.grid(axis="y", color=FAINT, zorder=0); ax.set_axisbelow(True); bold(ax, 13)
        ax.text(1998.55, Y - .1, "Flags helped", fontsize=12.5, style="italic", color=MUTED, va="top"); ax.text(1998.55, -Y + .15, "Flags hurt", fontsize=12.5, style="italic", color=MUTED, va="bottom")
        for m, k in todo:
            if m != mode: continue
            v = base[k]; ttl.set_text(FULL[k] + " " + N[k] if m == "t" else SJ["qbs"][k][0]); tmp = []; x = [d[0] for d in v]; yv = [np.clip(d[1], -Y + .1, Y - .1) for d in v]; seg = [[]]
            for j in range(len(x)): (seg.append([]) if j and x[j] != x[j - 1] + 1 else None); seg[-1].append(j)
            for q in seg: tmp += ax.plot([x[j] for j in q], [yv[j] for j in q], color=GREEN, lw=2.6, zorder=4)
            tmp.append(ax.scatter(x, yv, s=95, color=GREEN, edgecolor="white", lw=1.4, zorder=5))
            if k == "KC": tmp += [ax.axvspan(2017.5, 2026.8, color="#e6f2ec", zorder=0), ax.text(2017.75, Y - .1, "Mahomes era", fontsize=14, fontweight="bold", color=GREEN, va="top")]
            fig.savefig("s/_.png", dpi=DPI, facecolor="white"); Image.open("s/_.png").convert("RGB").quantize(48, dither=0).save(f"s/{k}.png"); [t.remove() for t in tmp]
        plt.close(fig)
    os.remove("s/_.png"); print(len(todo), "season images")
ALL = dict(answer=answer, phone=answer_phone, wide=wide, rank=rank, rankphone=rank_phone, five=five, grid=lambda: (grid(False), grid(True), json.dump(GJ, open("games.json", "w"), ensure_ascii=False, separators=(",", ":"))), ten=ten, rough=rough, ints=ints, playoffs=po, uncalled=uncalled, searches=search, seasons=seasons)
for k in ONLY or ALL: ALL[k]()
