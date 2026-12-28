"""Step 6. Draws the three charts from a.csv, which names the 16 referees in the first chart, and from b.csv and c.csv, which only number them. matplotlib, real Times New Roman, one-sentence titles. The heat map runs from blue through gray to red; the other two charts use greens and flag yellow.
python3 charts.py DATA_FOLDER OUT_FOLDER   (set TIMES to the folder with the Times New Roman files)"""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'corrupt', 'src')); from kit import *
from matplotlib.patches import Circle
DATA, OUT = (sys.argv[1:] + ['.', 'out'])[:2] if len(sys.argv) > 2 else ('.', 'out'); A, B, C = (pd.read_csv(f'{DATA}/{x}.csv') for x in 'abc'); FLAG, PALE, SOFT = '#ffd21f', '#f1f4f1', '#d6e6de'
whole = lambda v: int(np.floor(abs(v) + .5)) * (1 if v >= 0 else -1); sign = lambda v: ('+' if v > 0 else '−' if v < 0 else '') + str(abs(v))
def light(L, C, h):   # OKLCH color as linear light
    a, b = C * np.cos(np.radians(h)), C * np.sin(np.radians(h)); l, m, s = (L + .3963377774 * a + .2158037573 * b) ** 3, (L - .1055613458 * a - .0638541728 * b) ** 3, (L - .0894841775 * a - 1.291485548 * b) ** 3
    return np.array([4.0767416621 * l - 3.3077115913 * m + .2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s, -.0041960863 * l - .7034186147 * m + 1.707614701 * s])
def paint(v, top=50):
    """Blue for fewer flags and red for more, meeting at neutral gray. Both sides darken by the same amount for the same distance from average, so neither looks stronger. Blue and red stay apart for color-blind readers."""
    t = min(1, abs(v) / top); L, C, h = .955 - .545 * t, (.172 if v > 0 else .148) * min(1, t / .6), 17 if v > 0 else 254; c = light(L, C, h)
    while c.min() < -1e-4 or c.max() > 1.0001: C *= .98; c = light(L, C, h)
    c = np.clip(c, 0, 1); return tuple(np.where(c <= .0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - .055)), ('white' if c @ [.2126, .7152, .0722] < .211 else INK)   # the text color with more contrast
def key(P, x0, x1, y, h, px):   # the color scale, with words at its two ends
    n = 101; w = (x1 - x0) / n
    for i in range(n): P.box(x0 + i * w, y - h / 2, w + .6, h, paint(-50 + i * 100 / (n - 1))[0])
    P.text(x0 - 14, y, 'Fewer flags', px, INK, True, 'right', 'center'); P.text(x1 + 14, y, 'More flags', px, INK, True, 'left', 'center')
def save(P, name, scale=1.):
    r = P.fig.canvas.get_renderer(); bad = []
    for t in P.t:
        b = t.get_window_extent(r)
        if b.x0 < 12 or b.x1 > P.W - 12 or b.y0 < 8 or b.y1 > P.H - 8: bad.append((t.get_text()[:28], round(b.x0), round(b.x1), round(b.y0), round(b.y1)))
    P.fig.savefig(f'{OUT}/{name}.png', dpi=DPI * scale, facecolor='white'); plt.close(P.fig); print(name, round(P.W * scale), 'x', round(P.H * scale), '| outside:', bad or 'none')
def both(draw, name): save(draw(), name, 1240 / 1080); save(draw(), name + '-reddit', 2)   # the same drawing at the story's width and at 4:5 for Reddit

SHORT = {'Unsportsmanlike conduct and taunting': 'Unsports-\nmanlike', 'Offensive pass interference': 'Off. pass\ninterf.', 'Illegal use of hands': 'Illegal\nhands', 'Illegal formation, shift or motion': 'Forma-\ntion', 'Offensive holding': 'Off.\nholding', 'Defensive holding': 'Def.\nholding',
         'Personal fouls': 'Personal\nfouls', 'Delay of game': 'Delay\nof game', 'Offside': 'Offside', 'Defensive pass interference': 'Def. pass\ninterf.', 'False start': 'False\nstart'}
UPRIGHT = {'Unsportsmanlike conduct and taunting': 'Unsportsmanlike', 'Offensive pass interference': 'Off. pass interf.', 'Illegal use of hands': 'Illegal hands', 'Illegal formation, shift or motion': 'Formation', 'Offensive holding': 'Off. holding', 'Defensive holding': 'Def. holding',
           'Personal fouls': 'Personal fouls', 'Delay of game': 'Delay of game', 'Offside': 'Offside', 'Defensive pass interference': 'Def. pass interf.', 'False start': 'False start'}
short, last = lambda r: r[0] + '. ' + r.split()[-1], lambda r: r.split()[-1]
def what(X0=166, px=24):
    P = Page(1080, 1350); P.title('Some NFL Refs Call Roughing The\nPasser Twice As Often As Others', 64, 80); Y0, H, W0 = 306, 56, 136; w = (1080 - 26 - X0 - W0 - 10) / 11; k_ = min(1, w / 73); P.text(X0 - 13, 258, '16\nrefs', 27, INK, True, 'right', 'center', 1.06)
    for j, k in enumerate(A.columns[1:]):
        x, ww = (X0, W0) if j == 0 else (X0 + W0 + 10 + (j - 1) * w, w); lab = 'Roughing\nthe passer' if j == 0 else SHORT[k]; P.text(x + ww / 2, 258, lab, 27 if j == 0 else (16.5 if lab[:2] == 'Un' else 18.5) * k_, INK, True, 'center', 'center', 1.06)
        for i, v in enumerate(A[k]): c, ink = paint(v); y = Y0 + i * H; P.box(x + 2, y + 2, ww - 4, H - 4, c, 6); P.text(x + ww / 2, y + H / 2, sign(v), 34 if j == 0 else 25, ink, j == 0, 'center', 'center')
    for i, r in enumerate(A.referee): P.text(X0 - 13, Y0 + (i + .5) * H, short(r), px, INK, True, 'right', 'center')
    P.box(X0 - 3, Y0 - 5, W0 + 6, 16 * H + 10, 'none', 10, INK, 4, 7); key(P, 330, 750, 1246, 26, 28); P.text(540, 1306, 'PERCENT ABOVE OR BELOW LEAGUE AVERAGE (ADJUSTED FOR SAMPLE SIZE)', 26, INK, True, 'center', 'center'); return P
def what_phone():
    P = Page(1000, 1890); P.title('Some NFL Refs Call\nRoughing The Passer\nTwice As Often As Others', 80, 92); X0, Y0, H, W0 = 163, 590, 70, 116; w = (1000 - 12 - X0 - W0 - 8) / 11; P.text(X0 - 12, Y0 - 58, '16\nrefs', 37, INK, True, 'right', 'center', 1.02)
    for j, k in enumerate(A.columns[1:]):
        x, ww = (X0, W0) if j == 0 else (X0 + W0 + 8 + (j - 1) * w, w)
        if j == 0: P.text(x + ww / 2, Y0 - 78, 'Rough-\ning the\npasser', 35, INK, True, 'center', 'center', 1.02)
        else: P.t.append(P.ax.text(x + ww / 2, Y0 - 16, UPRIGHT[k], rotation=90, ha='center', va='bottom', fontsize=32 * 72 / DPI, fontweight='bold', color=INK))
        for i, v in enumerate(A[k]): c, ink = paint(v); y = Y0 + i * H; P.box(x + 2, y + 2, ww - 4, H - 4, c, 6); P.text(x + ww / 2, y + H / 2, sign(v), 43 if j == 0 else 30, ink, j == 0, 'center', 'center')
    for i, r in enumerate(A.referee): P.text(X0 - 12, Y0 + (i + .5) * H, last(r), 31.5, INK, True, 'right', 'center')
    P.box(X0 - 2, Y0 - 4, W0 + 4, 16 * H + 8, 'none', 10, INK, 5, 7); key(P, 262, 738, 1754, 34, 38); P.text(500, 1826, 'PERCENT ABOVE OR BELOW LEAGUE\nAVERAGE (ADJUSTED FOR SAMPLE SIZE)', 34, INK, True, 'center', 'center'); return P
def tiles():   # 16:9 for link previews and cards: the first column alone, big. Nothing sits in the 46 pixels at the top and bottom that Facebook and LinkedIn cut off
    P = Page(2400, 1350); P.title('Some NFL Refs Call Roughing The\nPasser Twice As Often As Others', 138, 180); X0, Y0, W, H = 100, 440, 275, 350
    for i, (r, v) in enumerate(zip(A.referee, A.iloc[:, 1])): c, ink = paint(v); x, y = X0 + i % 8 * W, Y0 + i // 8 * H; P.box(x + 8, y + 8, W - 16, H - 16, c, 18); P.text(x + W / 2, y + 74, last(r), 52, ink, True, 'center', 'center'); P.text(x + W / 2, y + H / 2 + 38, sign(v), 124, ink, True, 'center', 'center')
    P.text(1200, 1218, 'ROUGHING FLAGS, PERCENT ABOVE OR BELOW\nLEAGUE AVERAGE (ADJUSTED FOR SAMPLE SIZE)', 50, INK, True, 'center', 'center'); return P
def when(phone=False):
    v = B.iloc[:, 1].values; n = len(v); assert (v < 100).all()
    if phone: P = Page(1000, 1400); P.title('NFL Refs Throw 27%\nFewer Judgment Flags\nIn The Playoffs', 86, 96); X0, X1, Y0, Y1, a, b, num, tick = 96, 984, 1254, 470, 31, 36, 30, 36
    else: P = Page(1080, 1350); P.title('NFL Refs Throw 27% Fewer\nJudgment Flags In The Playoffs', 70, 92); X0, X1, Y0, Y1, a, b, num, tick = 112, 1046, 1200, 342, 25, 30, 27, 32
    w = (X1 - X0 - 8) / n; sy = lambda q: Y0 - q / 100 * (Y0 - Y1); P.text(X0 - 72 if not phone else 20, Y1 - (78 if not phone else 92), 'JUDGMENT FLAGS PER PLAY (REGULAR SEASON = 100)', a, INK, True, 'left', 'center')
    for q in (0, 25, 50, 75, 100): P.text(X0 - 16, sy(q), str(q), tick, INK, True, 'right', 'center')
    for i, q in enumerate(v): x = X0 + 8 + i * w; g = 3 if not phone else 2.5; P.box(x + g, Y1, w - 2 * g, Y0 - Y1, SOFT); P.box(x + g, sy(q), w - 2 * g, Y0 - sy(q), FLAG, z=4); P.text(x + w / 2, sy(q) + 26, str(whole(q)), num, INK, True, 'center', 'center')
    P.line(X0, Y1, X1, Y1, GREEN, 7, 6); P.line(X0, Y0, X1, Y0, INK, 5, 6); P.line(X0, Y1 - 3, X0, Y0 + 2, INK, 5, 6); P.text((X0 + X1) / 2, Y1 - 30, 'Each referee’s own regular season', b, GREEN, True, 'center', 'center')
    if phone: P.text((X0 + X1) / 2, Y0 + 80, '20 REFEREES WITH FOUR OR MORE\nPLAYOFF GAMES SINCE 2010', a + 1, INK, True, 'center', 'center')
    else: P.text((X0 + X1) / 2, Y0 + 58, '20 REFEREES WITH FOUR OR MORE PLAYOFF GAMES SINCE 2010', a, INK, True, 'center', 'center')
    return P
def who(phone=False):
    y, lo, hi, up = (C.iloc[:, k].values for k in range(1, 5)); n = len(C); assert up.sum() == 6 and n == 35
    if phone: P = Page(1000, 1480); P.title('6 Of 35 NFL Refs Split\nJudgment Calls More\nUnevenly Than Expected', 80, 88); X0, X1, Y0, Y1, a, b, tick, rad = 104, 984, 1350, 460, 30, 38, 36, 1.18
    else: P = Page(1080, 1350); P.title('6 Of 35 NFL Refs Split Judgment Calls\nMore Unevenly Than Expected', 61, 88); X0, X1, Y0, Y1, a, b, tick, rad = 112, 1046, 1220, 330, 25, 33, 32, 1.
    w = (X1 - X0 - 10) / n; sy = lambda q: Y0 - (q - 60) / 90 * (Y0 - Y1); sx = lambda i: X0 + 10 + (i + .5) * w; P.text(X0 - 72 if not phone else 20, Y1 - (66 if not phone else 74), 'HOW UNEVENLY CALLS SPLIT BETWEEN TEAMS (EXPECTED = 100)', a if not phone else 28.5, INK, True, 'left', 'center')
    for q in range(60, 151, 10):
        if q % 20 == 0: P.text(X0 - 16, sy(q), str(q), tick, INK, True, 'right', 'center')
    for i in range(n): P.box(sx(i) - w / 2 + 1.5, sy(hi[i]), w - 3, sy(lo[i]) - sy(hi[i]), SOFT, 5)
    P.line(X0, sy(100), X1, sy(100), GREEN, 3, 4)
    for i in range(n): u = bool(up[i]); P.ax.add_patch(Circle((sx(i), sy(y[i])), (15.5 if u else 10.5) * rad, fc=FLAG if u else DK, ec=INK if u else 'white', lw=1.6 if u else .8, zorder=7 if u else 6))
    P.text(sx(17), sy(66.5), 'Pale bars show the expected range', b, '#00563c', True, 'center', 'center'); P.text(sx(27.6), sy(141), 'Six referees\nland above it', b, INK, True, 'right', 'center')
    P.line(X0, Y0, X1, Y0, INK, 5, 6); P.line(X0, Y1 - 6, X0, Y0 + 2, INK, 5, 6); P.text((X0 + X1) / 2, Y0 + 58, '35 REFEREES SINCE 2001', a + (0 if not phone else 1), INK, True, 'center', 'center'); return P
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    both(what, 'refs-calls'); both(when, 'refs-playoffs'); both(who, 'refs-teams')
    save(what_phone(), 'refs-calls-phone'); save(when(True), 'refs-playoffs-phone'); save(who(True), 'refs-teams-phone'); save(tiles(), 'refs-lead')
