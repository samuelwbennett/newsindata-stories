"""Step 3b. Every pairing of a team with one of the 16 referees in the first chart, for the second chart. Run in the folder with step 1's tables and step 3's a.csv.
  d.csv          one row per pairing of five or more games: judgment flags on the team and on its opponents, what is normal for that team, and the net number adjusted for sample size
  pairings.json  how many pairings stand out against the random schedules, for judgment calls and for the checks in the story"""
import json, numpy as np, pandas as pd
from fouls import *; from lean import distance, net, reshuffle
g = pd.read_parquet('games.parquet'); acc, thr = pd.read_parquet('accepted.parquet'), pd.read_parquet('thrown.parquet'); g = g[g.result.notna() & g.Referee.notna()]
reg = g[(g.game_type == 'REG') & (g.location == 'Home') & (g.season >= 2001)].reset_index(drop=True); late = reg[reg.season >= 2006].reset_index(drop=True); six = list(pd.read_csv('a.csv').referee.replace('Ron Torbert', 'Ronald Torbert')); assert len(six) == 16
NAME = dict(ARI='Cardinals', ATL='Falcons', BAL='Ravens', BUF='Bills', CAR='Panthers', CHI='Bears', CIN='Bengals', CLE='Browns', DAL='Cowboys', DEN='Broncos', DET='Lions', GB='Packers', HOU='Texans', IND='Colts', JAX='Jaguars', KC='Chiefs', LA='Rams', LAC='Chargers', LV='Raiders', MIA='Dolphins', MIN='Vikings', NE='Patriots', NO='Saints', NYG='Giants', NYJ='Jets', PHI='Eagles', PIT='Steelers', SEA='Seahawks', SF='49ers', TB='Buccaneers', TEN='Titans', WAS='Commanders')
A = reshuffle(reg, {'judgment calls': net(reg, acc, JUDGMENT), 'pre-snap fouls': net(reg, acc, PRESNAP), 'every accepted flag': net(reg, acc), 'holding': net(reg, acc, ['Offensive Holding']), 'judgment without holding': net(reg, acc, [x for x in JUDGMENT if x != 'Offensive Holding']), 'points from flags': net(reg, acc, value='val')}, only=six)
B = reshuffle(late, {'judgment thrown since 2006': net(late, thr, JUDGMENT)}, only=six)

# each team's margin in each game, then each pairing
d = reg[reg.Referee.map(reg.Referee.value_counts()) >= 40].reset_index(drop=True); T = np.unique(np.r_[d.home_team, d.away_team]); home, away = np.searchsorted(T, d.home_team), np.searchsorted(T, d.away_team); S, season = np.unique(d.season, return_inverse=True); n = len(d)
e = -distance(net(d, acc, JUDGMENT).astype(float), season, home, away, len(S)); f = acc[acc.foul.isin(JUDGMENT)].groupby(['game_id', 'team']).size(); on = lambda c: f.reindex(pd.MultiIndex.from_arrays([d.game_id, d[c]])).fillna(0).values   # above zero means the flags went against the team
side = lambda me, it, x, won: pd.DataFrame(dict(ref=d.Referee, team=d[me], season=d.season, x=x, own=on(me), opp=on(it), cover=won))
line = pd.to_numeric(d.spread_line).values; beat = d.result.values - line; L = pd.concat([side('home_team', 'away_team', e[:n], beat), side('away_team', 'home_team', e[n:], -beat)], ignore_index=True); L['win'] = np.r_[d.result > 0, d.result < 0]
usual = L.groupby(['team', 'season'])[['own', 'opp']].transform('mean'); L['own_n'], L['opp_n'] = usual.own, usual.opp; L = L[L.ref.isin(six)]; P = L.groupby(['ref', 'team']).agg(games=('x', 'size'), x=('x', 'mean'), own=('own', 'sum'), own_n=('own_n', 'sum'), opp=('opp', 'sum'), opp_n=('opp_n', 'sum'), wins=('win', 'sum')).reset_index(); P = P[P.games >= 5]
r = A['judgment calls']; sd = r['sd']; z = P.x * np.sqrt(P.games) / sd; P['out'] = z.abs() > 2.5758; assert len(P) == r['pairings'] and P.out.sum() == r['past']; often = P.games.mean(); assert abs(sd - e.std()) < 1e-9
P['fair'] = P.x * P.games / (P.games + (sd / r['lean']) ** 2)   # pulled toward zero by the share of a gap this size that random schedules produce over that many games
o = pd.Series(r['each']['p'], r['each']['person']); order = sorted(six, key=lambda x: (o.get(x, 9), x)); P['k'] = P.ref.map(order.index); P['team'] = P.team.map(NAME); P = P.sort_values(['k', 'team']); P['ref'] = P.ref.replace('Ronald Torbert', 'Ron Torbert')
out = P[['ref', 'team', 'games', 'own', 'own_n', 'opp', 'opp_n', 'x', 'fair', 'out', 'wins']].round(dict(own_n=1, opp_n=1, x=2, fair=3)).astype(dict(own=int, opp=int, wins=int)); out.columns = ['referee', 'team', 'games', 'judgment_flags_on_team', 'normal_for_team', 'judgment_flags_on_opponents', 'normal_for_opponents', 'net_flags_per_game_against_team', 'net_adjusted_for_sample_size', 'stands_out', 'team_wins']; out.to_csv('d.csv', index=False)

# results against the point spread: do the leans reach the scoreboard?
s = reg[reg.spread_line.notna()].reset_index(drop=True); S_ = reshuffle(s, {'x': (s.result - pd.to_numeric(s.spread_line)).values.astype(float)}, only=six)['x']   # note: also less each team's own season average
J = {k: {a: b for a, b in v.items() if a != 'each'} for k, v in {**A, **B, 'results against the spread': S_}.items()}; J['more uneven than 95% of random schedules'] = {x: round(float(q), 4) for x, q in o.sort_values().items() if q < .05}; json.dump(J, open('pairings.json', 'w'), indent=1)
for k, v in J.items(): print(k, v if 'past' not in v else f"pairings {v['pairings']} | stand out {v['past']} against {v['past_expected']:.2f} (P {v['past_p']:.3f}) | widest P {v['widest_p']:.3f} | spread P {v['spread_p']:.4f} | uneven {v['uneven']} of {v['people']} against {v['uneven_expected']:.2f}")
print(out[out.stands_out].sort_values('net_adjusted_for_sample_size').to_string(index=False))
