"""Step 4. When the calls come: judgment flags on each play against what a model expects for the same kind of play, in the playoffs, in the first five minutes and for each referee.
The model (LightGBM, regular-season plays only) sees run or pass, down, distance, field position, score, shotgun, no huddle, season and how often both teams draw flags. A team's rate comes from the other half of its season, and every play is scored by a model that never saw its game."""
import json, warnings, numpy as np, pandas as pd, lightgbm as lgb; warnings.filterwarnings('ignore')
p = pd.read_parquet('snaps.parquet'); g = pd.read_parquet('games.parquet')[['game_id', 'Referee', 'game_type']]; out = {}; rng = np.random.default_rng(3)
def per100(d, c): return 100 * d[c].mean()
s = p[p.season >= 2010]; po = s[s.season_type == 'POST']; both = set(zip(po.posteam, po.season)); rs = s[s.season_type == 'REG']; one = rs[[x in both for x in zip(rs.posteam, rs.season)]]
raw = {c: [per100(one, c), per100(po, c), 100 * (per100(po, c) / per100(one, c) - 1)] for c in ('judgment', 'presnap', 'holding', 'other')}; t = (3600 - rs.game_seconds_remaining) / 60; reg4 = rs.qtr <= 4
early = {c: [per100(rs[reg4 & (t < 5)], c), per100(rs[reg4 & (t >= 15) & (t < 55)], c)] for c in ('judgment', 'presnap')}; out['raw per 100 plays, same teams: regular season, playoffs, change %'] = raw; out['raw per 100 plays: first five minutes, minutes 15 to 55'] = early
out['playoff games'] = int(po.game_id.nunique()); out['judgment flags a game'] = {str(y): float(d.judgment.sum() / d.game_id.nunique()) for y, d in rs.groupby('season') if y >= 2022}
r = p[(p.dead == 0) & ((p['pass'] == 1) | (p.rush == 1))].reset_index(drop=True); r['pass'] = r['pass'].astype(int); r['reg'] = r.season_type == 'REG'; r['half'] = r.week.astype(int) % 2; r = r.merge(g, on='game_id', how='left')
def expected(col):
    y = (r[col] > 0).astype(int); d = r.assign(y=y); mu = y.mean()
    for n, team in (('off', 'posteam'), ('def', 'defteam')):
        a = d[d.reg].groupby([team, 'season', 'half']).y.agg(['sum', 'size']).reset_index(); a['half'] = 1 - a.half; a[n] = (a['sum'] + 4) / (a['size'] + 4 / mu); d = d.merge(a[[team, 'season', 'half', n]], on=[team, 'season', 'half'], how='left')
    d[['off', 'def']] = d[['off', 'def']].fillna(mu); X = ['pass', 'down', 'ydstogo', 'yardline_100', 'score_differential', 'shotgun', 'no_huddle', 'season', 'off', 'def']; game = pd.factorize(d.game_id)[0]; e = np.zeros(len(d))
    for turn in range(3):   # three different ways to split the games, averaged, so the result doesn't hang on one split
        fold = np.random.default_rng(turn).integers(0, 5, game.max() + 1)[game]
        for k in range(5):
            a, b = (fold != k) & d.reg.values, fold == k; m = lgb.train(dict(objective='binary', learning_rate=.04, num_leaves=31, min_data_in_leaf=1500, feature_fraction=.8, bagging_fraction=.8, bagging_freq=1, verbose=-1, num_threads=2, seed=k), lgb.Dataset(d.loc[a, X], d.loc[a, 'y']), 200); e[b] += m.predict(d.loc[b, X]) / 3
    return d.assign(e=e)[lambda x: x.season >= 2010]
def ratio(d, base):
    k = d.groupby('game_id')[['y', 'e']].sum().values; w = rng.poisson(1, (2000, len(k))); b = (w @ k[:, 0]) / (w @ k[:, 1]) / base; return [float(k[:, 0].sum() / k[:, 1].sum() / base), float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5)), int(k[:, 0].sum())]
for col, name in (('judgment', 'judgment calls'), ('other', 'judgment without holding')):
    d = expected(col); c = d.game_seconds_remaining; oe = lambda x: x.y.sum() / x.e.sum(); first, mid = d.reg & (c > 3300), d.reg & (c <= 2700) & (c > 300); pl = d[~d.reg]; n = d[d.reg].groupby('Referee').game_id.nunique(); use = n.index[n >= 40]
    f = {w: oe(d[first & (d.Referee == w)]) / oe(d[mid & (d.Referee == w)]) for w in use}; k = pl.groupby('Referee').game_id.nunique(); vets = k.index[k >= 4]; x = pd.Series({w: 100 * oe(pl[pl.Referee == w]) / oe(d[d.reg & (d.Referee == w)]) for w in k.index}).dropna()
    out[name] = dict(playoffs=ratio(pl, oe(d[d.reg])), first_five=ratio(d[first], oe(d[mid])), late_close=ratio(d[d.reg & (c <= 300) & (d.qtr == 4) & (d.score_differential.abs() <= 8)], oe(d[mid])), referees_early=[int(sum(v < 1 for v in f.values())), len(f)], referees_playoffs=[int((x[vets] < 100).sum()), len(vets), float(x[vets].min()), float(x[vets].max())], fewer_playoff_games=[int((x.drop(vets) < 100).sum()), int(len(x) - len(vets))])
    if col == 'judgment': b = x[vets].sort_values(ascending=False); pd.DataFrame({'referee': range(1, len(b) + 1), 'playoff_judgment_flags_regular_season_is_100': b.round(2).values}).to_csv('b.csv', index=False)
print(json.dumps(out, indent=1)); json.dump(out, open('when.json', 'w'), indent=1)
