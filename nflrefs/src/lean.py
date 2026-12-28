"""Shared pieces for the referee-team test: net flags, distance from a team's own season average, and the reshuffled schedules."""
import os, subprocess, tempfile, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); EXE = os.path.join(tempfile.gettempdir(), 'nid-reshuffle')
subprocess.run(['gcc', '-O3', '-march=native', '-o', EXE, os.path.join(HERE, 'reshuffle.c'), '-lm'], check=True)

def net(d, flags, kinds=None, value=None):
    """Flags (or points) charged to the visitors minus those charged to the home team, for each game in d."""
    z = flags if kinds is None else flags[flags.foul.isin(kinds)]; z = z.groupby(['game_id', 'team']); z = z.size() if value is None else z[value].sum()
    side = lambda c: z.reindex(pd.MultiIndex.from_arrays([d.game_id, d[c]])).fillna(0).values
    return side('away_team') - side('home_team')

def distance(x, season, home, away, seasons):
    """Each team's margin in each game, less the league's home edge and that team's own average for the season."""
    y = x - (np.bincount(season, weights=x) / np.bincount(season))[season]; code = np.r_[season * 32 + home, season * 32 + away]; n = np.bincount(code, minlength=seasons * 32); v = np.r_[y, -y]
    return (v - (np.bincount(code, weights=v, minlength=seasons * 32) / np.maximum(n, 1))[code]) * np.sqrt(n[code] / np.maximum(1, n[code] - 1))

def reshuffle(d, measures, who='Referee', draws=20000, least=5, games=40, only=None):
    """only: a list of people to measure. Everybody else is still dealt again with them."""
    keep = (d[who].map(d[who].value_counts()) >= games).values; m = {k: np.asarray(v, float)[keep] for k, v in measures.items()}   # drops games with nobody listed in that seat
    d = d[keep].reset_index(drop=True); T = np.unique(np.r_[d.home_team, d.away_team]); home, away = np.searchsorted(T, d.home_team), np.searchsorted(T, d.away_team)
    S, season = np.unique(d.season, return_inverse=True); people = list(only or []); people += [x for x in d[who].unique() if x not in people]; ref = d[who].map({x: i for i, x in enumerate(people)}).values; Q = len(only or people); week = pd.factorize(d.season * 100 + d.week)[0]
    E = {k: distance(v, season, home, away, len(S)) for k, v in m.items()}
    with tempfile.TemporaryDirectory() as t:
        with open(t + '/in', 'wb') as f:
            np.array([len(d), len(people), len(S), len(E), draws, 3, least, Q], np.int32).tofile(f)
            for x in (week, season, home, away, ref): np.asarray(x, np.int32).tofile(f)
            for e in E.values(): (e / e.std()).astype(np.float64).tofile(f)
        subprocess.run([EXE, t + '/in', t + '/out'], check=True); X = np.fromfile(t + '/out', np.float32).reshape(draws + 1, len(E), 5 + 2 * Q)
    met = np.bincount(np.r_[ref, ref] * 32 + np.r_[home, away], minlength=len(people) * 32)[:Q * 32]; often = met[met >= least].mean()   # games in the average pairing
    out = {}
    for j, k in enumerate(E):
        real, shuffled = X[0, j, :5], X[1:, j, :5]; q = X[:, j, 5:].reshape(draws + 1, -1, 2); teams = q[0, :, 1]; spread = q[:, :, 0] / np.maximum(q[:, :, 1], 1); ok = teams >= 10
        p = ((spread[1:] >= spread[0]).sum(0) + 1) / (draws + 1); rank = (np.argsort(np.argsort(-spread[1:], 0), 0) + 1) / draws; c = (rank[:, ok] < .05).sum(1); n = int((p[ok] < .05).sum())
        out[k] = dict(pairings=int(real[0]), past=int(real[1]), past_expected=float(shuffled[:, 1].mean()), past_p=float((shuffled[:, 1] >= real[1]).mean()), past20=int(real[2]), past20_expected=float(shuffled[:, 2].mean()), widest_p=float((shuffled[:, 4] >= real[4]).mean()), spread_p=float((shuffled[:, 3] / shuffled[:, 0] >= real[3] / real[0]).mean()),
                      people=int(ok.sum()), uneven=n, uneven_expected=float(c.mean()), uneven_p=float((c >= n).mean()), sd=float(E[k].std()), lean=float(E[k].std() * np.sqrt(max(0, real[3] / real[0] - (shuffled[:, 3] / shuffled[:, 0]).mean()) / often)),
                      each=dict(spread=spread[0][ok], low=np.percentile(spread[1:], 5, axis=0)[ok], mid=np.percentile(spread[1:], 50, axis=0)[ok], high=np.percentile(spread[1:], 95, axis=0)[ok], p=p[ok], person=np.array(people[:Q])[ok]))
    return out
