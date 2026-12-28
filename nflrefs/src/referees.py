"""Step 3. Every number about who the calls fall on, and the referee rates in the first chart. Run in the folder with step 1's tables.
The first chart's tables (a.csv and a-detail.csv) name the 16 referees. The team chart's table (c.csv) only numbers them, because about two of the six above the expected range are probably there by coincidence."""
import json, sys, numpy as np, pandas as pd
from fouls import *; from lean import net, reshuffle
rng = np.random.default_rng(12); out = {}
g = pd.read_parquet('games.parquet'); acc, thr = pd.read_parquet('accepted.parquet'), pd.read_parquet('thrown.parquet'); g = g[g.result.notna() & g.Referee.notna()]
reg = g[(g.game_type == 'REG') & (g.location == 'Home') & (g.season >= 2001)].reset_index(drop=True); late = reg[reg.season >= 2006].reset_index(drop=True)
show = lambda k, r: print(f"{k:34s} pairings {r['pairings']} | past 1 in 100: {r['past']} against {r['past_expected']:.1f} (P {r['past_p']:.3f}) | uneven {r['uneven']} of {r['people']} against {r['uneven_expected']:.1f} (P {r['uneven_p']:.4f}) | spread P {r['spread_p']:.4f} | typical lean {.8 * r['lean']:.2f}")
clean = lambda r: {k: v for k, v in r.items() if k != 'each'}

# who: referee and team pairings
A = reshuffle(reg, {'judgment calls': net(reg, acc, JUDGMENT), 'pre-snap fouls': net(reg, acc, PRESNAP), 'every accepted flag': net(reg, acc), 'points from flags': net(reg, acc, value='val'), 'holding': net(reg, acc, ['Offensive Holding']), 'judgment without holding': net(reg, acc, [x for x in JUDGMENT if x != 'Offensive Holding'])})
B = reshuffle(late, {'judgment thrown since 2006': net(late, thr, JUDGMENT)})
for k, r in {**A, **B}.items(): show(k, r); out[k] = clean(r)
six = [0, 0, 0.]
for seat in ('Umpire', 'Head_Linesman', 'Line_Judge', 'Field_Judge', 'Side_Judge', 'Back_Judge'):
    r = reshuffle(reg, {'x': net(reg, acc, JUDGMENT)}, who=seat, draws=10000)['x']; show('  ' + seat, r); six = [six[0] + r['uneven'], six[1] + r['people'], six[2] + r['uneven_expected']]
out['other seats'] = dict(uneven=six[0], people=six[1], expected=six[2]); print('   other six seats together', six)
for lo, hi in ((2001, 2013), (2014, 2026)): d = reg[reg.season.between(lo, hi)].reset_index(drop=True); r = reshuffle(d, {'x': net(d, acc, JUDGMENT)}, draws=10000)['x']; show(f'  judgment {lo}-{hi}', r); out[f'judgment {lo}-{hi}'] = clean(r)
kinds = {**{k: v for k, v in CHART.items() if k != 'Unsportsmanlike conduct and taunting' and k != 'Personal fouls'}, 'Personal fouls and unsportsmanlike conduct': PERSONAL + ['Unsportsmanlike Conduct', 'Taunting'], 'Illegal block': ['Illegal Block Above the Waist'], 'Intentional grounding': ['Intentional Grounding'], 'Illegal contact': ['Illegal Contact']}
r = reshuffle(reg, {k: net(reg, acc, v) for k, v in kinds.items()}, draws=10000); out['one kind of foul at a time: chance of a spread this wide'] = {k: round(v['spread_p'], 4) for k, v in r.items()}; print(len(kinds), 'kinds of foul, one at a time:', out['one kind of foul at a time: chance of a spread this wide'])
e = A['judgment calls']['each']; C = pd.DataFrame({k: 100 * np.sqrt(e[k] / e['mid']) for k in ('spread', 'low', 'high')}); C['outside'] = e['p'] < .05; C = C.sort_values('spread').reset_index(drop=True); C.insert(0, 'referee', np.arange(1, len(C) + 1)); assert C.outside.sum() == C.outside.tail(int(C.outside.sum())).sum(); C.round(1).rename(columns={'spread': 'unevenness_index_expected_is_100', 'low': 'expected_low', 'high': 'expected_high', 'outside': 'above_expected_range'}).to_csv('c.csv', index=False)

# what: each current referee's rate for each foul since 2018
q = g[(g.game_type == 'REG') & (g.season >= 2018)].reset_index(drop=True); K = list(CHART); Y = np.stack([q.game_id.map(thr[thr.foul.isin(v)].game_id.value_counts()).fillna(0).values for v in CHART.values()], 1).astype(float); L = np.stack([pd.Series(Y[:, j]).groupby(q.season).transform('mean').values for j in range(len(K))], 1)
now = q[q.season == 2026].Referee.value_counts(); keep = (q.Referee.map(q.Referee.value_counts()) >= 40).values; q, Y, L = q[keep].reset_index(drop=True), Y[keep], L[keep]; r, who = pd.factorize(q.Referee); k = len(who); wk = pd.factorize(q.season * 100 + q.week)[0]; order = np.argsort(wk, kind='stable')
S = lambda i, v: np.stack([np.bincount(i, weights=v[:, j], minlength=k) for j in range(v.shape[1])], 1)
O, E = S(r, Y), S(r, L); X = O / E; T = (E * (X - 1) ** 2).sum(0); shuffled = []
for _ in range(4000): i = np.empty(len(q), int); i[order] = r[np.argsort(rng.random(len(q)) + wk, kind='stable')]; e_ = S(i, L); shuffled.append((e_ * (S(i, Y) / e_ - 1) ** 2).sum(0))
true = np.maximum(0, (T - np.mean(shuffled, 0)) / (E.sum(0) - (E ** 2).sum(0) / E.sum(0))); noise = S(r, (Y - L * X[r]) ** 2) / E ** 2; F = 1 + (X - 1) * true / (true + noise)
cur = np.array([now.get(x, 0) >= 8 for x in who]); tidy = lambda x: x.replace('Ronald Torbert', 'Ron Torbert'); names = [tidy(who[i]) for i in np.where(cur)[0][np.argsort(-F[cur][:, 0])]]
margin = 196 * np.sqrt(true * noise / (true + noise)); first = q.groupby('Referee').season.min(); played = np.bincount(r); each = [i for i in np.argsort(-F[:, 0]) if cur[i]]   # margin: 95% range around each adjusted number, in percentage points
pd.DataFrame([dict(referee=tidy(who[i]), first_season_counted=int(first[who[i]]), games=int(played[i]), foul=K[j], flags=int(O[i, j]), flags_at_league_average=round(E[i, j], 1), raw_percent=round(100 * (X[i, j] - 1), 1), adjusted_percent=round(100 * (F[i, j] - 1), 1), margin_95=round(margin[i, j], 1)) for i in each for j in range(len(K))]).to_csv('a-detail.csv', index=False)
clear = [tidy(who[i]) for i in each if abs(100 * (F[i, 0] - 1)) > margin[i, 0]]; F = pd.DataFrame(100 * (F[cur] - 1), columns=K); rough = X[cur, 0]; F = F.iloc[np.argsort(-F[K[0]].values)].reset_index(drop=True); F.insert(0, 'referee', names); F.round(0).astype({c: int for c in K}).to_csv('a.csv', index=False)
o = np.argsort(rough); hi, lo = o[-4:], o[:4]; ratio = lambda a, b: (O[cur, 0][a].sum() / E[cur, 0][a].sum()) / (O[cur, 0][b].sum() / E[cur, 0][b].sum()); per = 10 * O[cur, 0] / np.bincount(r)[cur]
ids = np.where(cur)[0]
ys = pd.DataFrame({'who': np.where(np.isin(r, ids[hi]), 'strict', np.where(np.isin(r, ids[lo]), 'lenient', '')), 's': q.season, 'y': Y[:, 0]}).groupby(['who', 's']).y.mean().unstack(0)   # flags a game, season by season
out['roughing'] = dict(strict=[tidy(who[i]) for i in ids[hi][::-1]], lenient=[tidy(who[i]) for i in ids[lo]], clear=clear, referees=int(cur.sum()), low=float(F[K[0]].min()), high=float(F[K[0]].max()), per10_low=float(per.min()), per10_high=float(per.max()), four_vs_four=float(ratio(hi, lo)), seasons=len(ys), seasons_strict_ahead=int((ys.strict > ys.lenient).sum()), holding=[float(F['Offensive holding'].min()), float(F['Offensive holding'].max())], interference=[float(F['Defensive pass interference'].min()), float(F['Defensive pass interference'].max())], p=float((np.array(shuffled)[:, 0] >= T[0]).mean()))
half = []
for odd in (1, 0):
    a, b = (q.season % 2 == odd).values, (q.season % 2 != odd).values; ra = [np.bincount(r[m], weights=v[m], minlength=k) for m in (a, b) for v in (Y[:, 0], L[:, 0])]; n = [np.bincount(r[m], minlength=k) for m in (a, b)]; ok = np.where((n[0] >= 25) & (n[1] >= 25))[0]; s = ok[np.argsort((ra[0] / ra[1])[ok])]; half.append(float((ra[2][s[-3:]].sum() / ra[3][s[-3:]].sum()) / (ra[2][s[:3]].sum() / ra[3][s[:3]].sum())))
out['roughing']['held_out'] = half
# does the order change per quarterback hit, or with the two teams' own habits taken out?
hits = q.game_id.map(pd.read_parquet('snaps.parquet', columns=['game_id', 'qb_hit']).groupby('game_id').qb_hit.sum()).fillna(0).values; lh = (pd.Series(Y[:, 0]).groupby(q.season).transform('sum') / pd.Series(hits).groupby(q.season).transform('sum')).values * hits
t = pd.concat([q[['season', c]].set_axis(['season', 'team'], axis=1).assign(y=Y[:, 0], l=L[:, 0], i=np.arange(len(q))) for c in ('home_team', 'away_team')]); z = t.groupby(['season', 'team'])[['y', 'l']].transform('sum'); t['rate'] = (z.y - t.y + 8 * .44) / (z.l - t.l + 8 * .44)   # each team's rate in its other games that season, pulled toward average
lt = L[:, 0] * t.groupby('i').rate.prod().values; by = lambda e: (np.bincount(r, weights=Y[:, 0], minlength=k) / np.bincount(r, weights=e, minlength=k))[cur]; out['roughing']['same_order_per_hit'] = float(np.corrcoef(rough, by(lh))[0, 1]); out['roughing']['same_order_without_teams'] = float(np.corrcoef(rough, by(lt))[0, 1]); c = by(lt); out['roughing']['four_vs_four_without_teams'] = float(np.sort(c)[-4:].mean() / np.sort(c)[:4].mean()); print(json.dumps(out['roughing'])); json.dump(out, open('numbers.json', 'w'), indent=1)
