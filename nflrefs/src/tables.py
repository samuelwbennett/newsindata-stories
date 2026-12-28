"""Step 1. Small tables for the referee story, from nflverse play-by-play, games and officials.
Needs the Chiefs story's work folder (chiefs/src/README.md, steps 1 and 2): flags.pkl, games.pkl and raw/. Writes to the current folder.
  thrown.parquet  one row per flag thrown since 2006 (accepted, declined or offsetting), read from the play descriptions
  accepted.parquet  one row per accepted flag since 2001, with what it was worth in points
  games.parquet   every game with its seven officials, one spelling for each person
  snaps.parquet   every play from scrimmage since 2006, marked when a judgment call or a pre-snap foul was flagged, and when a foul stopped the play before it began"""
import os, re, sys, numpy as np, pandas as pd
W = os.environ.get('CHIEFS', '/home/claude/work/chiefs/'); MOVED = {'OAK': 'LV', 'SD': 'LAC', 'STL': 'LA'}
SHORT = {**MOVED, 'JAC': 'JAX', 'ARZ': 'ARI', 'BLT': 'BAL', 'CLV': 'CLE', 'HST': 'HOU', 'SL': 'LA'}
from fouls import DEAD, JUDGMENT, PRESNAP; from people import one_name_each

f = pd.read_pickle(W + 'flags.pkl'); f = f[f.season >= 2001]
f = f[['game_id', 'play_id', 'season', 'season_type', 'home_team', 'away_team', 'penalty_type', 'pt', 'acc', 'val', 'desc', 'order_sequence']].copy()
for c in f.columns:
    if str(f[c].dtype) == 'category' or f[c].dtype == object: f[c] = f[c].astype(str)
a = f[f.acc].rename(columns={'penalty_type': 'foul', 'pt': 'team'})[['game_id', 'play_id', 'season', 'team', 'foul', 'val', 'order_sequence']]; a.to_parquet('accepted.parquet')

FLAG = re.compile(r'penalty on ([A-Z]{2,3})(?:-([^,]*))?, ([^,.]+)(?:, ([^,.]*))?', re.I)
t = [(g, p, SHORT.get(x.upper(), x.upper()), k.strip(), (s or '').strip().lower()) for g, p, d in zip(*[f[f.season >= 2006][c] for c in ('game_id', 'play_id', 'desc')]) for x, _, k, s in FLAG.findall(d)]
t = pd.DataFrame(t, columns=['game_id', 'play_id', 'team', 'foul', 'status']); t = t[~t.status.str.contains('superseded')]; t.to_parquet('thrown.parquet')

g = pd.read_pickle(W + 'games.pkl')[['game_id', 'season', 'game_type', 'week', 'gameday', 'away_team', 'home_team', 'location', 'result', 'spread_line', 'gametime', 'weekday', 'referee']].copy()
for c in ('home_team', 'away_team'): g[c] = g[c].astype(str).replace(MOVED)
o = pd.read_parquet(W + 'raw/officials.parquet'); o['position'] = o.position.astype(str).replace({'Down Judge': 'Head Linesman'}); o = o[~o.position.isin(['Replay Official', 'Video Operator'])].drop_duplicates(['game_id', 'position'])
x = g[g.referee.notna() & ~g.game_id.isin(o[o.position == 'Referee'].game_id)]; o = pd.concat([o, x[['game_id', 'season', 'week', 'referee']].rename(columns={'referee': 'official_name'}).assign(position='Referee')], ignore_index=True)   # games with no list of officials, where the schedule file still gives the referee
o, joined = one_name_each(o); print('spellings joined', joined); o = o.pivot(index='game_id', columns='position', values='official_name'); o.columns = [x.replace(' ', '_') for x in o.columns]
g = g.merge(o, left_on='game_id', right_index=True, how='left').drop(columns='referee'); g.to_parquet('games.parquet')

need = ['play_id', 'game_id', 'season', 'season_type', 'week', 'posteam', 'defteam', 'qtr', 'game_seconds_remaining', 'down', 'ydstogo', 'yardline_100', 'score_differential', 'play_type', 'pass', 'rush', 'qb_dropback', 'qb_hit', 'two_point_attempt', 'shotgun', 'no_huddle']
p = pd.concat([pd.read_parquet(f'{W}raw/play_by_play_{y}.parquet', columns=need) for y in range(2006, 2027)], ignore_index=True)
p = p[p.posteam.notna() & p.down.notna() & (p.two_point_attempt != 1) & ((p['pass'] == 1) | (p.rush == 1) | (p.play_type == 'no_play'))].copy()
for c in ('posteam', 'defteam'): p[c] = p[c].replace(MOVED)
key = lambda d: d.game_id.astype(str) + '_' + d.play_id.astype(int).astype(str); k = key(p)
for n, kinds in (('judgment', JUDGMENT), ('presnap', PRESNAP), ('holding', ['Offensive Holding']), ('dead', DEAD)): p[n] = k.map(key(t[t.foul.isin(kinds)]).value_counts()).fillna(0).astype(int).values
p['other'] = p.judgment - p.holding; p.to_parquet('snaps.parquet')
print('accepted', len(a), '| thrown', len(t), '| games', len(g), 'through', g[g.result.notna()].gameday.max(), '| plays', len(p))
