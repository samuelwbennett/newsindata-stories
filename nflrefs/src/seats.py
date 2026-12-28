"""Step 5. Which of the seven officials decides how often each foul is called? One mixed model per foul since 2010: season averages plus a random effect for the person in each seat, all seven at once (REML)."""
import json, numpy as np, pandas as pd; from scipy.linalg import cho_factor, cho_solve; from scipy.optimize import minimize
from fouls import CHART
SEATS = ['Referee', 'Umpire', 'Head_Linesman', 'Line_Judge', 'Field_Judge', 'Side_Judge', 'Back_Judge']; g = pd.read_parquet('games.parquet'); t = pd.read_parquet('thrown.parquet')
d = g[(g.game_type == 'REG') & g.result.notna() & (g.season >= 2010) & g[SEATS].notna().all(axis=1)].reset_index(drop=True); one = lambda c: (c[:, None] == np.arange(c.max() + 1)).astype(float)
X = one(pd.factorize(d.season)[0]); Z = [one(pd.factorize(d[s])[0]) for s in SEATS]; size = np.array([z.shape[1] for z in Z]); W = np.hstack([X] + Z); C = W.T @ W; a, n = X.shape[1], len(d); lab = np.repeat(np.arange(7), size); dg = np.arange(a, a + size.sum())
def value(th, r, yy):   # th: log of each seat's variance over the error variance, which is profiled out
    D = C.copy(); D[dg, dg] += np.exp(-th[lab]); f = cho_factor(D, lower=True, check_finite=False); s2 = (yy - cho_solve(f, r, check_finite=False) @ r) / (n - a); return .5 * ((n - a) * np.log(s2) + 2 * np.log(np.diag(f[0])).sum() + (size * th).sum()), s2
def fit(y, without=None):
    r, yy = W.T @ y, y @ y; free = [j for j in range(7) if j != without]
    def full(u): th = np.full(7, -16.); th[free] = u; return th
    m = minimize(lambda u: value(full(u), r, yy)[0], np.full(len(free), -5.), method='L-BFGS-B', bounds=[(-14, 0)] * len(free), options=dict(maxiter=40, ftol=1e-10)); return full(m.x), value(full(m.x), r, yy)[1], m.fun
out = {}
for k in ('Roughing the passer', 'Offensive holding', 'Defensive pass interference', 'Defensive holding', 'Offside'):
    y = d.game_id.map(t[t.foul.isin(CHART[k])].game_id.value_counts()).fillna(0).values; m = y.mean(); th, s2, f0 = fit(y - m); sd = 100 * np.sqrt(np.exp(th) * s2) / m
    out[k] = {s: [round(float(v), 1), round(float(2 * (fit(y - m, without=j)[2] - f0)), 1) if v > 1 else 0.] for j, (s, v) in enumerate(zip(SEATS, sd))}; print(k, out[k], flush=True)
json.dump(dict(games=n, spread_percent_and_likelihood_ratio=out), open('seats.json', 'w'), indent=1)   # a likelihood ratio above 2.7 is p < .05 and above 10.8 is p < .0005
