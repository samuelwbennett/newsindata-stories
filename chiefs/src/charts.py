"""Every chart in the Chiefs penalty review, Dec. 22, 2026 (matplotlib, phone-first, 1080 px wide).
Run from chiefs/: python3 src/charts.py FINAL.json ANSWER.json GAP.json [name ...]
The three files come from the analysis; games.json and seasons.json sit in this folder."""
import json, sys, datetime as dt
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import LinearSegmentedColormap, Normalize, to_rgb
from matplotlib.cm import ScalarMappable
plt.rcParams["font.family"] = "Liberation Serif"
# The Chiefs' own colors, at Samuel's request (Dec. 23, 2026). Red and gold: flags helped Kansas City. Charcoal and gray: flags hurt, or another team.
RED, GOLD, PALE, INK, MUTED, DK, GRAY, FAINT, TILE = "#e31837", "#ffb81c", "#ffe7b0", "#1f1b1b", "#6d6766", "#2d2a2a", "#cfcac9", "#f1eeee", "#e9e5e4"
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
def save(fig, n, dpi=DPI): fig.savefig(f"{OUT}/{n}.png", dpi=dpi, facecolor="white"); plt.close(fig)

def tc(c):
    """White or dark text, whichever reads better on color c."""
    L = lambda k: sum(w * (x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4) for w, x in zip((.2126, .7152, .0722), to_rgb(k))); a = L(c) + .05; return "white" if 1.25 * 1.05 / a > a / (L(INK) + .05) else INK

def ink(v):
    """Text color inside a heat map square, set by the rounded number so equal numbers match."""
    return "white" if round(v) >= 6 or round(v) <= -7 else INK

def ten():
    rows = [("Pass interference erased a Chiefs interception", "Oct. 6, 2025, at Jaguars", -63), ("Pass interference on fourth-and-16", "Sept. 15, 2024, vs. Bengals", 54), ("Offside on Kadarius Toney erased a touchdown", "Dec. 10, 2023, vs. Bills", -43), ("Pass interference on fourth-and-9", "Sept. 26, 2021, vs. Chargers", -41),
            ("Illegal use of hands on fourth-and-1", "Jan. 2, 2022, at Bengals", -36), ("Offside on Dee Ford erased an interception", "Jan. 20, 2019, vs. Patriots, AFC title game", -35), ("Illegal use of hands erased a 21-yard gain", "Sept. 15, 2024, vs. Bengals", -30), ("47-yard pass interference on third-and-20", "Nov. 16, 2025, at Broncos", 29), ("Pass interference on third-and-10", "Nov. 22, 2020, at Raiders", -28), ("Offside erased a fumbled snap", "Nov. 22, 2020, at Raiders", -26)]
    fig = fig_(9.6); y = head(fig, "Eight Of The 10 Biggest Flags\nWent Against The Chiefs", "Change in the Chiefs’ chance of winning, in percentage points,\nMahomes starts since 2018")
    ax = axat(fig, .045, y + .02, .91, 9.6 - y - .18); bare(ax); ax.set_xlim(-72, 66); ax.set_ylim(len(rows) - .3, -.62)
    for i, (a, b, v) in enumerate(rows):
        c = RED if v > 0 else DK; ax.text(-72, i - .27, a, fontsize=14, fontweight="bold", color=INK, va="center"); ax.text(-72, i - .02, b, fontsize=12, color=MUTED, va="center")
        ax.barh(i + .3, v, .27, color=c, zorder=3); ax.text(v + (1.6 if v > 0 else -1.6), i + .3, f"{'+' if v > 0 else '−'}{abs(v)}", fontsize=14.5, fontweight="bold", color=c, va="center", ha="left" if v > 0 else "right")
    for i in range(len(rows)): ax.plot([0, 0], [i + .12, i + .48], color="black", lw=2, zorder=4)
    save(fig, "chiefs-ten")

def rough():
    fig = fig_(8.4); y = head(fig, "Mahomes Draws Roughing Calls\nAt The League’s Average Rate", "Roughing and late-hit flags, and hits taken (including runs),\nquarterbacks with at least 300 hits, 2018–2026")
    ax = axat(fig, .1, y + .1, .85, 8.4 - y - .95); R = F["rate"]; ax.set_xlim(200, 1950); ax.set_ylim(0, 72)
    ax.plot([200, 1950], [200 * R / 100, 1950 * R / 100], color=DK, lw=1.8, ls=(0, (5, 4)), zorder=1); ax.text(1665, 45.2, "League average,\n3.1 per 100 hits", fontsize=13, color=DK, ha="left", va="center", linespacing=1.15, style="italic")
    L = {"J.Allen": ("Josh Allen", -14, 6, "right"), "L.Jackson": ("Lamar Jackson", 0, -17, "center"), "J.Burrow": ("Joe Burrow", 10, -16, "left"), "J.Hurts": ("Jalen Hurts", 0, -17, "center"), "D.Prescott": ("Dak Prescott", -9, 9, "right"), "B.Mayfield": ("Baker Mayfield", -9, 6, "right"), "R.Fitzpatrick": ("Ryan Fitzpatrick", 9, 8, "left"), "R.Wilson": ("Russell Wilson", 9, -10, "left")}
    for n, h, c, m in F["rough"]:
        ax.scatter(h, c, s=250 if m else 62, color=RED if m else GRAY, edgecolor=GOLD if m else "#a39d9c", lw=3 if m else .8, zorder=5 if m else 3)
        if n in L: t, dx, dy, ha = L[n]; ax.annotate(t, (h, c), (dx, dy), textcoords="offset points", fontsize=12.5, color=INK, ha=ha, va="center")
        if m: ax.annotate(f"Patrick Mahomes\n{c} flags on {h:,} hits", (h, c), (6, 25), textcoords="offset points", fontsize=15, fontweight="bold", color=RED, ha="right", va="center", linespacing=1.15)
    ax.set_xlabel("Hits Taken", fontsize=14, fontweight="bold", labelpad=6); ax.set_ylabel("Flags Drawn", fontsize=14, fontweight="bold"); ax.set_xticks([500, 1000, 1500]); ax.set_xticklabels(["500", "1,000", "1,500"]); ax.set_yticks([0, 20, 40, 60]); ax.grid(color=FAINT, zorder=0); ax.set_axisbelow(True); bold(ax, 13); save(fig, "chiefs-rough")

def ints():
    N = {"P.Mahomes": "Patrick Mahomes", "B.Roethlisberger": "Ben Roethlisberger", "J.Burrow": "Joe Burrow", "C.Wentz": "Carson Wentz", "R.Tannehill": "Ryan Tannehill", "A.Rodgers": "Aaron Rodgers", "G.Smith": "Geno Smith", "R.Wilson": "Russell Wilson", "D.Watson": "Deshaun Watson"}
    rows = [[N.get(r[0], r[0])] + r[1:5] for r in F["ints"]] + [["All quarterbacks"] + F["int_avg"]]
    fig = fig_(9.0); y = head(fig, "One In Five Mahomes Interceptions\nHas Been Wiped Out", "Share of interceptions erased by a flag or replay since 2018,\nquarterbacks with at least 40 thrown"); H = 9.0
    x = .055
    for c, t in ((RED, "Free play (offside)"), (GOLD, "Other fouls"), (GRAY, "Replay")): fig.patches.append(Rectangle((x, 1 - (y + .16) / H), .03, .15 / H, color=c, transform=fig.transFigure, figure=fig)); fig.text(x + .04, 1 - (y + .09) / H, t, va="center", fontsize=13, fontweight="bold", color=INK); x += .04 + len(t) * .0133 + .045
    ax = axat(fig, .055, y + .4, .89, H - y - .6); bare(ax); ax.set_xlim(0, 24.5); ax.set_ylim(len(rows) - .35, -.55)
    for i, (n, tot, fr, ju, rp) in enumerate(rows):
        avg = n == "All quarterbacks"; yb = i + (.18 if avg else 0); m = n.startswith("Patrick"); ax.text(0, yb - .27, n, fontsize=15 if m else 14, fontweight="bold", color=RED if m else INK, va="center"); l = 0
        for v, c in ((fr, RED), (ju, GOLD), (rp, GRAY)): ax.barh(yb + .12, 100 * v / tot, .36, left=l, color=c); l += 100 * v / tot
        e = fr + ju + rp; ax.text(l + .4, yb + .12, f"{100 * e / tot:.0f}%", fontsize=15 if m else 14, fontweight="bold", color=RED if m else INK, va="center"); ax.text(l + (2.5 if e / tot >= .095 else 2.05), yb + .12, f"{e:,} of {tot:,}", fontsize=12, color=MUTED, va="center")
        if avg: ax.plot([0, 24.5], [yb - .56] * 2, color=INK, lw=1.4)
    save(fig, "chiefs-interceptions")

def po():
    rows = [("Chiefs", 17, 3, "2019–2025"), ("Colts", 13, 7, "2000–2014"), ("Patriots", 13, 5, "2014–2026"), ("Steelers", 12, 8, "2003–2017"), ("Packers", 11, 9, "2005–2020"), ("Ravens", 10, 10, "2010–2025"), ("Eagles", 10, 10, "2000–2018"), ("Seahawks", 10, 11, "2000–2016"), ("49ers", 10, 10, "2003–2024"), ("Rams", 9, 7, "2002–2026")]
    fig = fig_(8.9); H = 8.9; y = head(fig, "The Chiefs’ Opponents Drew More Flags\nIn 17 Of 21 Playoff Games", "Each team’s best stretch of 21 straight playoff games since 1999,\nby which side was flagged more"); x = .12
    for c, c2, t in ((RED, PALE, "Opponent"), (FAINT, FAINT, "Even"), (DK, "#a39d9c", "Team itself")): [fig.patches.append(Rectangle((x + j * .013, 1 - (y + .16) / H), .013 if c != c2 else .026, .15 / H, facecolor=q, edgecolor="#bdb6b4" if c == FAINT else q, lw=1, transform=fig.transFigure, figure=fig)) for j, q in enumerate((c, c2) if c != c2 else (c,))]; fig.text(x + .036, 1 - (y + .09) / H, t + (" flagged more" if t != "Even" else ""), va="center", fontsize=13, fontweight="bold", color=INK); x += .036 + len(t + (" flagged more" if t != "Even" else "")) * .0128 + .04
    ax = axat(fig, .05, y + .4, .9, H - y - .55); bare(ax); ax.set_xlim(0, 23.6); ax.set_ylim(len(rows) - .3, -.5)
    for i, (n, w, l, d) in enumerate(rows):
        m = i == 0; ax.text(0, i - .29, n, fontsize=15 if m else 14, fontweight="bold", color=RED if m else INK, va="center"); ax.text(23.6, i - .29, d, fontsize=12, color=MUTED, ha="right", va="center")
        for k in range(21): c = RED if k < w else (FAINT if k < 21 - l else DK); c = c if m or c == FAINT else (PALE if k < w else "#a39d9c"); ax.add_patch(Rectangle((k * 1.0 + .06, i - .1), .88, .42, facecolor=c, edgecolor="#bdb6b4" if k >= w and k < 21 - l else "none", lw=.9))
        ax.text(23.6, i + .11, f"{w}", fontsize=18 if m else 16, fontweight="bold", color=RED if m else INK, ha="right", va="center")
    save(fig, "chiefs-playoffs")

def uncalled():
    rows = F["index"]; fig = fig_(6.9); H = 6.9; y = head(fig, "Chiefs Fouls Get Called More Often\nThan Expected In Four Of Five Checks", "Flags on the Chiefs per chance to throw one, where 100 is\nthe rate expected of an average team")
    ax = axat(fig, .055, y + .22, .89, H - y - .5); bare(ax); ax.set_xlim(0, 177); ax.set_ylim(len(rows) - .35, -.5); ax.plot([100, 100], [-.42, len(rows) - .38], color=INK, lw=1.6, ls=(0, (4, 3)), zorder=5); ax.text(100, -.52, "Average, 100", ha="center", va="bottom", fontsize=12.5, fontweight="bold", color=INK)
    for i, (n, v, s) in enumerate(rows):
        c = DK if v > 100 else RED; ax.text(0, i - .23, n, fontsize=14.5, fontweight="bold", color=INK, va="center", bbox=dict(fc="white", ec="none", pad=1.2), zorder=6); ax.barh(i + .13, v, .33, color=c, zorder=3); ax.text(max(v, 100) + 3, i + .13, f"{v}", fontsize=17, fontweight="bold", color=c, va="center"); ax.text(max(v, 100) + 17.5 - (3.5 if v < 100 else 0), i + .13, s.replace(", ", ",\n"), fontsize=11.5, color=MUTED, va="center", linespacing=1.1)
    save(fig, "chiefs-uncalled")

def search():
    H = 9.0; fig = fig_(H); y = head(fig, "Searches For The Chiefs And The Refs\nPeak In The Playoffs", "U.S. Google searches for “chiefs refs” by week, and what flags\nwere worth to the Chiefs in each game, August 2022 to now")
    a = axat(fig, .1, y + .3, .86, 2.75); b = axat(fig, .1, y + 3.75, .86, H - y - 4.25); D = lambda s: dt.date.fromisoformat(s); x0, x1 = dt.date(2022, 7, 20), dt.date(2027, 1, 25)
    w = F["week"]; X = [D(i) + dt.timedelta(days=3) for i, _ in w]; Y = [v for _, v in w]; a.fill_between(X, Y, color="#ffd06a", lw=0); a.plot(X, Y, color=RED, lw=1.8); a.set_ylim(0, 112); a.set_yticks([0, 50, 100])
    for s, v, t, dx, ha in (("2025-01-29", 100, "Bills in the\nAFC title game", -9, "right"), ("2023-02-01", 22, "Bengals,\nAFC title game", 0, "center"), ("2025-10-15", 24, "Lions", 0, "center"), ("2026-12-20", 25, "Patriots,\nMonday", 6, "right")): a.annotate(t, (D(s), v), (dx, 7 if ha != "right" or v < 90 else -12), textcoords="offset points", fontsize=12.5, fontweight="bold", color=RED, ha=ha, va="bottom" if v < 90 else "center", linespacing=1.1)
    fig.text(.1, 1 - (y + .13) / H, "Search interest, 100 = peak week", fontsize=13.5, fontweight="bold", color=INK, va="center"); fig.text(.1, 1 - (y + 3.55) / H, "Points gained or lost from flags, by game", fontsize=13.5, fontweight="bold", color=INK, va="center")
    for d, v, s, o, p in F["games"]: b.bar(D(d), v, width=6.2, color=RED if v > 0 else DK, zorder=3)
    b.axhline(0, color="black", lw=2, zorder=4); b.set_ylim(-19, 19); b.set_yticks([-10, 0, 10]); b.set_yticklabels(["−10", "0", "+10"])
    for s, v, t, dx in (("2022-12-18", -14.6, "at Texans", 0), ("2023-09-17", -13.5, "at Jaguars", 0), ("2025-10-06", -14.3, "at Jaguars", 0), ("2025-11-16", 15.2, "at Broncos", 0), ("2023-12-17", 10.1, "at Patriots", 0)): b.annotate(t, (D(s), v), (dx, 4 if v > 0 else -4), textcoords="offset points", fontsize=12, color=INK, ha="center", va="bottom" if v > 0 else "top")
    for ax in (a, b): ax.set_xlim(x0, x1); ax.set_xticks([dt.date(k, 1, 1) for k in range(2023, 2028)]); ax.set_xticklabels([str(k) for k in range(2023, 2028)]); ax.grid(axis="x", color="#e6e1df", zorder=0); ax.set_axisbelow(True); bold(ax, 13)
    save(fig, "chiefs-searches")

SJ = json.load(open("seasons.json")); N = SJ["nick"]; GJ = json.load(open("games.json"))
sg = lambda v, d=1: ("+" if round(v, d) > 0 else "−" if round(v, d) < 0 else "") + f"{abs(v):.{d}f}"
RANK = "The Chiefs Rank 29th In The Regular\nSeason And 3rd In The Playoffs"
CM = LinearSegmentedColormap.from_list("flags", [(0, "#2d2a2a"), (.25, "#928c8b"), (.5, "#f7f5f3"), (.5001, "#fff6df"), (.729, "#ffb81c"), (.7292, "#e31837"), (1, "#a50d25")], N=2048); NM = Normalize(-12, 12)
K4 = [("Regular season at home", "reg_home"), ("Regular season on the road", "reg_road"), ("Playoffs at home", "po_home"), ("Playoffs elsewhere", "po_else")]
def rank():
    """Every team, regular season and playoffs, on one scale."""
    H = 9.0; fig = fig_(H); fig.text(.5, 1 - .26 / H, RANK, ha="center", va="top", fontsize=23, fontweight="bold", color=INK, linespacing=1.05)
    fig.text(.5, 1 - 1.13 / H, "Net points per game each NFL team has gained or lost from\nflags since Patrick Mahomes became the starter in 2018", ha="center", va="top", fontsize=13.5, color=MUTED, linespacing=1.22)
    top, rh, x0, x1, w = 2.42, .1965, -3.9, 3.0, .455
    for key, x, name, verdict in (("reg", .035, "Regular Season", "Chiefs rank 29th of 32"), ("po", .51, "Playoffs", "Chiefs rank 3rd of 17")):
        d = A[key]; n = len(d); ax = axat(fig, x, top, w, rh * n); bare(ax); ax.set_xlim(x0, x1); ax.set_ylim(n - .5, -.5)
        assert [t for t, _, _ in d].index("KC") + 1 == (29 if key == "reg" else 3) and n == (32 if key == "reg" else 17)
        for i, (t, v, g) in enumerate(d):
            m = t == "KC"; c = RED if m else INK; k = dict(va="center_baseline", fontweight="bold" if m else "normal"); up = v > 0; (ax.axhspan(i - .56, i + .56, color=PALE, zorder=0) if m else None); ax.barh(i, v, .74, color=RED if m else GRAY, zorder=3)
            ax.text(-.13 if up else .13, i, N[t], ha="right" if up else "left", fontsize=14 if m else 11.8, color=c, **k); ax.text(v + (.1 if up else -.1), i, sg(v), ha="left" if up else "right", fontsize=14 if m else 11, color=RED if m else MUTED, **k)
        ax.plot([0, 0], [-.5, n - .5], color="black", lw=2.2, zorder=4); c = x + w * -x0 / (x1 - x0)
        fig.text(c, 1 - (top - .45) / H, name, ha="center", va="center", fontsize=17, fontweight="bold", color=INK); fig.text(c, 1 - (top - .17) / H, verdict, ha="center", va="center", fontsize=14, fontweight="bold", color=RED)
    b = top + rh * 17 + .55; lines(fig, .767, b, "The Chiefs played 14 of\ntheir 21 playoff games at\nhome. By chance alone, some\nteam would be this far\nahead 37% of the time.", 14.5, .245, ha="center", color=INK)
    lines(fig, .767, b + 1.5, "Playoff ranking includes teams\nwith at least five games.", 11.8, .19, ha="center", color=MUTED); save(fig, "chiefs-rank")
def rank_phone():
    """The same figure for phone screens: bigger type, taller rows."""
    rh = .3; H = 3.02 + rh * 32 + .2; fig = fig_(H); fig.text(.5, 1 - .22 / H, RANK, ha="center", va="top", fontsize=29, fontweight="bold", color=INK, linespacing=1.04)
    lines(fig, .5, 1.6, "Net points per game from flags since 2018,\nwhen Mahomes became the starter", 19.5, .3, ha="center", color=MUTED); top = 3.02
    for key, x, w, x0, x1, name, verdict in (("reg", .01, .44, -3.55, 3.0, "Regular Season", "29th of 32 teams"), ("po", .455, .54, -4.6, 3.44, "Playoffs", "3rd of 17 teams")):
        d = A[key]; n = len(d); ax = axat(fig, x, top, w, rh * n); bare(ax); ax.set_xlim(x0, x1); ax.set_ylim(n - .5, -.5)
        for i, (t, v, g) in enumerate(d):
            m = t == "KC"; c = RED if m else INK; k = dict(va="center_baseline", fontweight="bold" if m else "normal"); up = v > 0; (ax.axhspan(i - .56, i + .56, color=PALE, zorder=0) if m else None); ax.barh(i, v, .74, color=RED if m else GRAY, zorder=3)
            ax.text(-.15 if up else .15, i, N[t], ha="right" if up else "left", fontsize=20.5 if m else 18, color=c, **k); ax.text(v + (.12 if up else -.12), i, sg(v), ha="left" if up else "right", fontsize=20.5 if m else 16.5, color=RED if m else MUTED, **k)
        ax.plot([0, 0], [-.5, n - .5], color="black", lw=2.6, zorder=4); c = x + w * -x0 / (x1 - x0)
        fig.text(c, 1 - (top - .56) / H, name, ha="center", va="center", fontsize=23, fontweight="bold", color=INK); fig.text(c, 1 - (top - .2) / H, verdict, ha="center", va="center", fontsize=19.5, fontweight="bold", color=RED)
    b = top + rh * 17 + .75; lines(fig, .74, b, "The Chiefs played\n14 of their 21 playoff\ngames at home. By\nchance alone, some\nteam would be this far\nahead 37% of the time.", 20.5, .36, ha="center", color=INK)
    lines(fig, .74, b + 2.3, "Playoff ranking includes\nteams with at least\nfive games.", 16.5, .28, ha="center", color=MUTED); save(fig, "chiefs-rank-phone")
def grid():
    """Heat map of every start, for the page on wide screens: home games, games away from Arrowhead, playoffs."""
    ys, B, av = blocks(); n0, n1 = (max(c for _, c, _ in B[q]) + 1 for q in (0, 1)); PG = .8; off = (0, n0 + PG, n0 + n1 + 2 * PG); cols = off[2] + 4; x0, wid = .075, .915; u = wid * W / cols; rh = u * .92; R = len(ys); H = 3.08 + rh * R
    fig = fig_(H); y = head(fig, "What Flags Were Worth In Every Mahomes Start", "Net points the Chiefs gained (gold and red) or lost (gray) from penalties", fs=19.5); top = y + .62; ax = axat(fig, x0, top, wid, rh * R); bare(ax); ax.set_xlim(0, cols); ax.set_ylim(R, 0); f = lambda q: x0 + wid * q / cols; b0 = top + rh * R; ly = 1 - (top - .1) / H
    for b in range(3):
        for r, c, v in B[b]: x = off[b] + c; ax.add_patch(Rectangle((x, r), 1, 1, facecolor=CM(NM(v)), edgecolor="white", lw=1.6)); ax.text(x + .5, r + .52, num(v), ha="center", va="center", fontsize=10.4 if abs(v) >= 9.5 else 11.4, color=ink(v))
    for i, k in enumerate(ys): ax.text(-.2, i + .52, str(k), ha="right", va="center", fontsize=13.5, fontweight="bold", color=INK)
    for k, n in enumerate(("WC", "Div", "Conf", "SB")): fig.text(f(off[2] + k + .5), ly, n, ha="center", va="baseline", fontsize=9.6, color=MUTED)
    for b, (c, n) in enumerate(((n0 / 2, "At Arrowhead"), (off[1] + n1 / 2, "Away From Arrowhead"), (off[2] + 2, "Playoffs"))):
        if b < 2: fig.text(f(c), ly, "Regular season", ha="center", va="baseline", fontsize=12.5, color=MUTED)
        fig.text(f(c), 1 - (top - .33) / H, n, ha="center", va="baseline", fontsize=14.5, fontweight="bold", color=INK); fig.text(f(c), 1 - (b0 + .12) / H, sg(av[b]) + (" a game" if b < 2 else ""), ha="center", va="top", fontsize=19, fontweight="bold", color=RED if av[b] > 0 else DK); fig.text(f(c), 1 - (b0 + .45) / H, f"{len(B[b])} games", ha="center", va="top", fontsize=12.5, color=MUTED)
    b = b0 + .84; key(fig, [f(3), 1 - (b + .18) / H, f(cols - 3) - f(3), .18 / H]); put("d", [(b, r, c, f(off[b] + c), (top + r * rh) / H) for b in range(3) for r, c, _ in B[b]], u / W, rh / H); print("grid averages", [round(float(v), 2) for v in av], [len(q) for q in B]); save(fig, "chiefs-grid", 225)
def num(v): t = f"{abs(v):.0f}"; return "0" if t == "0" else ("+" if v > 0 else "−") + t
def key(fig, box): cb = fig.colorbar(ScalarMappable(NM, CM), cax=fig.add_axes(box), orientation="horizontal", ticks=[-12, -6, 0, 6, 12]); cb.ax.set_xticklabels(["−12 points", "−6", "0", "+6", "+12 points"], fontsize=12, fontweight="bold", color=INK); cb.outline.set_linewidth(1.6); cb.ax.tick_params(width=1.6, length=4)
def blocks():
    """Mahomes' starts as three lists of (season row, position, points): at Arrowhead, away from it, playoffs."""
    G = GJ["games"]; ys = sorted({g[1] for g in G}); cnt = {}; B = [[], [], []]; GJ["at"] = []
    for g in G:
        r = ys.index(g[1]); b = 2 if g[2] > 18 else (0 if g[3] == 1 else 1)
        if b == 2: c = g[2] - 19
        else: c = cnt.get((r, b), 0); cnt[(r, b)] = c + 1
        B[b].append((r, c, g[7])); GJ["at"].append((b, r, c))
    return ys, B, [np.mean([v for _, _, v in q]) for q in B]
def put(kind, cells, w, h):
    """Where each game's square sits in the image, as fractions from the top left, for the page's tap layer."""
    d = {(b, r, c): [round(x, 4), round(y, 4)] for b, r, c, x, y in cells}; GJ.setdefault("sq", {})[kind] = dict(w=round(w, 4), h=round(h, 4), p=[d[k] for k in GJ["at"]])
def tall(phone):
    """The heat map with seasons across the top, so the squares are wide enough to hold a readable number on a phone. 4:5 with a key for Reddit; taller rows for the page on phones."""
    ys, B, av = blocks(); ch = .33 if phone else .258; H = 10.08 if phone else 9; fig = fig_(H); X = lambda x: x / W; Y = lambda y: 1 - y / H; x0, cw, y = .74, .69, 1.78; cells = []
    fig.text(.5, Y(.3), "What Flags Were Worth In Every Mahomes Start", ha="center", va="top", fontsize=21.5, fontweight="bold", color=INK)
    fig.text(.5, Y(.74), "Net points the Chiefs gained (gold and red) or lost (gray) from penalties", ha="center", va="top", fontsize=15, color=MUTED)
    for i, k in enumerate(ys): fig.text(X(x0 + (i + .5) * cw), Y(1.38), str(k), ha="center", va="baseline", fontsize=16, fontweight="bold", color=INK)
    for b, (ny, n, d) in enumerate(((9, "At Arrowhead", f"{len(B[0])} regular-season games"), (9, "Away From Arrowhead", f"{len(B[1])} regular-season games"), (4, "Playoffs", f"{len(B[2])} games"))):
        ax = fig.add_axes([X(x0), Y(y + .1 + ch * ny), X(cw * 9), ch * ny / H]); bare(ax); ax.set_xlim(0, 9); ax.set_ylim(ny, 0)
        for r, c, v in B[b]: ax.add_patch(Rectangle((r, c), 1, 1, facecolor=CM(NM(v)), edgecolor="white", lw=2)); ax.text(r + .5, c + .52, num(v), ha="center", va="center", fontsize=15.5 if phone else 13.8, color=ink(v)); cells.append((b, r, c, X(x0 + r * cw), (y + .1 + c * ch) / H))
        if b == 2: [ax.text(-.1, k + .52, t, ha="right", va="center", fontsize=13, color=MUTED) for k, t in enumerate(("WC", "Div", "Conf", "SB"))]
        h = fig.text(X(x0), Y(y), n, ha="left", va="baseline", fontsize=16.5, fontweight="bold", color=INK); bb = h.get_window_extent(fig.canvas.get_renderer()); fig.text(bb.x1 / (W * fig.dpi) + .014, Y(y), d, ha="left", va="baseline", fontsize=13, color=MUTED)
        fig.text(X(x0 + 9 * cw), Y(y), sg(av[b]) + " a game", ha="right", va="baseline", fontsize=17.5, fontweight="bold", color=RED if av[b] > 0 else DK); y += ny * ch + .43
    if phone: put("m", cells, X(cw), ch / H); save(fig, "chiefs-grid-phone")
    else: key(fig, [X(x0 + 1.4 * cw), Y(8.68), X(6.2 * cw), .14 / H]); save(fig, "chiefs-reddit", 300)
def wide():
    """The gap figure at 16:9 for link previews and cards. Reddit crops to that shape, so everything stays inside a margin."""
    w, H = 8, 4.5; fig = plt.figure(figsize=(w, H), dpi=150, facecolor="white"); X = lambda x: x / 1200; Y = lambda y: 1 - y / 675
    for i, t in enumerate(("The Chiefs Have The NFL’s Widest", "Home-Road Gap In Penalties")): fig.text(.5, Y(84 + 50 * i), t, ha="center", va="baseline", fontsize=22.5, fontweight="bold", color=INK)
    x0, y0, tw, th = 158, 232, 200, 178; quad(fig.add_axes([X(x0), Y(y0 + 2 * th), X(2 * tw), 2 * th / 675]), 33, 10.4, 11.5)
    for j, n in enumerate(("At Arrowhead", "Away")): fig.text(X(x0 + (j + .5) * tw), Y(y0 - 13), n, ha="center", va="baseline", fontsize=13.5, fontweight="bold", color=INK)
    fig.text(X(890), Y(y0 - 32), "Home Minus Road, All 32 Teams", ha="center", va="baseline", fontsize=13.5, fontweight="bold", color=INK); fig.text(X(890), Y(y0 - 7), "Points a game from penalties since 2018", ha="center", va="baseline", fontsize=10.6, color=MUTED)
    stack(fig.add_axes([X(640), Y(y0 + 2 * th), X(500), (2 * th - 14) / 675]), 8.7, 11.5, 18, "\n", 10.6, 10.5); fig.savefig("chiefs-lead.png", dpi=300, facecolor="white"); plt.close(fig)
NB = Normalize(-3.4, 3.4); FOUR = (("reg_home", "72 home games", "reg_road", "72 road games"), ("po_home", "14 home games", "po_else", "2 road, 5 neutral"))
def quad(ax, big, small, side):
    """The Chiefs' four numbers as big squares in the heat map's colors."""
    K = Q["kc"]; assert (K["reg_home"][1], K["reg_road"][1], K["po_home"][1], K["po_else"][1]) == (72, 72, 14, 7); bare(ax); ax.set_xlim(0, 2); ax.set_ylim(2, 0)
    for i, r in enumerate(FOUR):
        ax.text(-.045, i + .5, ("Regular\nseason", "Playoffs")[i], ha="right", va="center", fontsize=side, fontweight="bold", color=INK, linespacing=1.05)
        for j in (0, 1): v = K[r[2 * j]][0]; k = CM(NB(v)); ax.add_patch(Rectangle((j, i), 1, 1, facecolor=k, edgecolor="white", lw=5)); ax.text(j + .5, i + .43, sg(v), ha="center", va="center", fontsize=big, fontweight="bold", color=tc(k)); ax.text(j + .5, i + .81, r[2 * j + 1], ha="center", va="center", fontsize=small, color=tc(k))
def stack(ax, fs, kc, top, nx, note, axis):
    """Every team as a tile, stacked by its home-road gap in half-point bins."""
    n = {}; G = sorted(Q["gap"], key=lambda q: q[1]); at = {}; assert G[-1][0] == "KC", "the Chiefs no longer have the widest gap"
    for t, v in G: b = int(np.floor((v + 1) / .5)); at[t] = (b, n.get(b, 0)); n[b] = n.get(b, 0) + 1
    m = max(n.values()); bare(ax); ax.set_xlim(0, 10); ax.set_ylim(0, m); w = G[-2][0]; g = dict(Q["gap"])
    for t, v in G: b, i = at[t]; m1 = t == "KC"; e = .07 if m1 else 0; ax.add_patch(Rectangle((b + e, i + e), 1 - 2 * e, 1 - 2 * e, facecolor=RED if m1 else TILE, edgecolor=GOLD if m1 else "white", lw=kc / 5 if m1 else 2.4, zorder=5 if m1 else 1)); ax.text(b + .5, i + .47, t, ha="center", va="center", fontsize=kc if m1 else fs, fontweight="bold" if m1 else "normal", color="white" if m1 else INK, zorder=6)
    ax.plot([0, 10], [0, 0], color="black", lw=4, clip_on=False, solid_capstyle="butt")
    for i in range(0, 11, 2): v = i / 2 - 1; ax.text(i, -.2, "0" if v == 0 else ("+" if v > 0 else "−") + f"{abs(v):.0f}", ha="center", va="top", fontsize=axis, fontweight="bold", color=INK)
    ax.text(at["KC"][0] + .5, 1.18, sg(g["KC"]), ha="center", va="bottom", fontsize=top, fontweight="bold", color=RED); ax.text(at[w][0] + 1.12, at[w][1] + .47, f"{N[w]} are next,{nx}at {sg(g[w])}", ha="left", va="center", fontsize=note, color=MUTED, linespacing=1.15); print("next widest", w, g[w], "| tallest stack", m)
def gap():
    """Four big numbers, then every team's home-road gap as stacked tiles."""
    H = 9; fig = fig_(H); Y = lambda y: 1 - y / H; lines(fig, .5, .56, "The Chiefs Have The NFL’s Widest\nHome-Road Gap In Penalties", 23, .37, ha="center", fontweight="bold", color=INK)
    fig.text(.5, Y(1.27), "Points a game the Chiefs have gained or lost from flags since 2018", ha="center", va="baseline", fontsize=14.5, color=MUTED); y, x0, tw, th = 1.86, 1.25, 2.7, 1.2
    quad(fig.add_axes([x0 / W, Y(y + 2 * th), 2 * tw / W, 2 * th / H]), 42, 14, 16); [fig.text((x0 + (j + .5) * tw) / W, Y(y - .12), n, ha="center", va="baseline", fontsize=17, fontweight="bold", color=INK) for j, n in enumerate(("At Arrowhead", "Away"))]
    y += 2 * th + .5; fig.text(.5, Y(y), "Home Minus Road, All 32 Teams", ha="center", va="baseline", fontsize=18.5, fontweight="bold", color=INK); fig.text(.5, Y(y + .28), "Points a game, regular seasons since 2018", ha="center", va="baseline", fontsize=14.5, color=MUTED)
    stack(fig.add_axes([.045, Y(8.55), .91, (8.05 - y) / H]), 15.5, 19, 24, " ", 14.5, 14); save(fig, "chiefs-gap", 200)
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
            for q in seg: tmp += ax.plot([x[j] for j in q], [yv[j] for j in q], color=RED, lw=2.6, zorder=4)
            tmp.append(ax.scatter(x, yv, s=95, color=RED, edgecolor="white", lw=1.4, zorder=5))
            if k == "KC": tmp += [ax.axvspan(2017.5, 2026.8, color="#fff1cf", zorder=0), ax.text(2017.75, Y - .1, "Mahomes era", fontsize=14, fontweight="bold", color=RED, va="top")]
            fig.savefig("s/_.png", dpi=DPI, facecolor="white"); Image.open("s/_.png").convert("RGB").quantize(48, dither=0).save(f"s/{k}.png"); [t.remove() for t in tmp]
        plt.close(fig)
    os.remove("s/_.png"); print(len(todo), "season images")
ALL = dict(gap=gap, wide=wide, reddit=lambda: tall(False), rank=rank, rankphone=rank_phone, grid=lambda: (grid(), tall(True), [GJ.pop(k, None) for k in ("at", "geo", "col", "cols")], json.dump(GJ, open("games.json", "w"), ensure_ascii=False, separators=(",", ":"))), ten=ten, rough=rough, ints=ints, playoffs=po, uncalled=uncalled, searches=search, seasons=seasons)
for k in ONLY or ALL: ALL[k]()
