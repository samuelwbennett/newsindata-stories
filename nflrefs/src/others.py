"""Step 5. Other places a lean could show: home teams, favorites, teams the league puts in prime time, and make-up calls. Judgment calls that were accepted, against referees reshuffled inside each week."""
import json, numpy as np, pandas as pd
from fouls import *; from lean import net
rng = np.random.default_rng(9); out = {}; g = pd.read_parquet('games.parquet'); acc = pd.read_parquet('accepted.parquet'); g = g[g.result.notna() & g.Referee.notna() & (g.season >= 2001)]
h = pd.to_numeric(g.gametime.astype(str).str[:2], errors='coerce'); g = g.assign(prime=(h >= 20) | (g.weekday.isin(['Monday', 'Thursday']) & (h >= 19)))
share = pd.concat([g[['season', c, 'prime']].set_axis(['season', 'team', 'prime'], axis=1) for c in ('home_team', 'away_team')]).groupby(['season', 'team']).prime.mean()
reg = g[(g.game_type == 'REG') & (g.location == 'Home')].reset_index(drop=True); late = reg.season >= 2018; every = net(reg, acc)
out['flags a game visitors draw beyond the home team since 2018'] = float(every[late].mean()); out['standard error'] = float(every[late].std() / late.sum() ** .5)
d = reg[(reg.Referee.map(reg.Referee.value_counts()) >= 40)].reset_index(drop=True); y = net(d, acc, JUDGMENT); y = y - pd.Series(y).groupby(d.season).transform('mean').values; r, who = pd.factorize(d.Referee); wk = pd.factorize(d.season * 100 + d.week)[0]; order = np.argsort(wk, kind='stable')
pop = lambda c: share.reindex(pd.MultiIndex.from_arrays([d.season, d[c]])).fillna(0).values; center = lambda x: x - x.mean()
X = {'home teams': np.ones(len(d)), 'favorites': center(d.spread_line.astype(float).fillna(0).values), 'prime-time teams': center(pop('home_team') - pop('away_team'))}
def slopes(i): return np.stack([np.bincount(i, weights=x * y, minlength=len(who)) / np.bincount(i, weights=x * x, minlength=len(who)) for x in X.values()])
real, shuffled = slopes(r), []
for _ in range(5000): i = np.empty(len(d), int); i[order] = r[np.argsort(rng.random(len(d)) + wk, kind='stable')]; shuffled.append(slopes(i))
shuffled = np.array(shuffled); lo, hi = np.percentile(shuffled, [2.5, 97.5], axis=0); past = ((real < lo) | (real > hi)).sum(1); usual = ((shuffled < lo) | (shuffled > hi)).sum(2).mean(0)
out['referees outside the expected range'] = {k: [int(a), len(who), round(float(b), 1)] for k, a, b in zip(X, past, usual)}
a = acc[acc.season >= 2010].merge(g[['game_id', 'home_team']], on='game_id').sort_values(['game_id', 'order_sequence', 'play_id'], kind='stable'); k = pd.factorize(a.game_id)[0]; t = (a.team == a.home_team).values; same = k[1:] == k[:-1]; turn = lambda v: float(((v[1:] != v[:-1]) & same).sum() / same.sum())
out['make-up calls since 2010: flags, next one on the other team, shuffled order'] = [int(len(a)), turn(t), float(np.mean([turn(t[np.lexsort((rng.random(len(t)), k))]) for _ in range(1000)]))]
out['roughing flags a game since 2018, holding flags a game'] = [float(v) for v in (lambda q, th: [th[th.game_id.isin(q.game_id) & (th.foul == f)].shape[0] / len(q) for f in ('Roughing the Passer', 'Offensive Holding')])(g[(g.game_type == 'REG') & (g.season >= 2018)], pd.read_parquet('thrown.parquet'))]
print(json.dumps(out, indent=1)); json.dump(out, open('others.json', 'w'), indent=1)
