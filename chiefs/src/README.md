# How the Chiefs penalty review was made

Story: https://www.thenewsindata.com/stories/penalties-favor-mahomes-chiefs-only-in-the-playoffs
Published Dec. 22, 2026, with games through Dec. 21, 2026, and revised the same day after testing home field. It promises an update when the season ends.

`charts.py` draws every chart with matplotlib. `analysis/` holds the scripts behind the numbers, as they were run, and `analysis/data/` holds their output.

## To update it

The scripts expect a work folder at `/home/claude/work/chiefs` with `src/` (these scripts), `data/` and `raw/`. Change the paths if you work somewhere else.

1. Put these [nflverse files](https://github.com/nflverse/nflverse-data/releases) in `raw/`: `play_by_play_1999` to `play_by_play_2026`, `games`, `officials`, `players`, `ngs_passing`, `snap_counts_2012` to `2026`, and `pbp_participation_2016` to `2025` (all `.parquet`). For an update, only the 2026 files and `games`, `officials` and `players` change.
2. Run, in this order, from the work folder:

| Script | Makes |
|---|---|
| `load.py` | `plays.pkl`, every play since 1999 |
| `models.py` | `ep.txt`, `wp.txt`, `extra.pkl`, the expected-points and win-probability models |
| `flags.py` | `flags.pkl`, one row per flag with its price |
| `tg.py` | `teamgames.pkl`, each team's flags in each game, and the raw ranks |
| `style.py`, `luck.py` | the playing-style adjustment and the 10,000 fair leagues (the 37%) |
| `qb.py`, `qb2.py`, `erase.py` | roughing rates, erased interceptions, free plays |
| `helmet.py`, `chance.py` | same players on other teams, holding and coverage flags per chance |
| `poflags.py`, `poflags2.py`, `poflags3.py` | the 17-of-21 playoff flag count and its checks |
| `paper.py` | the rerun of the 2025 Financial Review study |
| `trends.py`, `crew_before.py`, `desc.py` | search interest, referees and the 2013–17 comparison, the biggest calls |
| `export.py` | `chiefs/games.json` and `chiefs/seasons.json` |
| `finaldata.py`, `answer.py` | `data/final.json` and `data/answer.json`, which feed the charts |
| `location.py` | `site.pkl`, and the Chiefs by home, road and neutral site |
| `road.py`, `gap.py` | the home-road gap by season, era and kind of flag, its luck test (the 3%), and `data/gap.json` for the gap chart |
| `regress.py` | the playoff gain after each set of adjustments (the +2.2, +2.3 and +1.5) |
| `stress.py` | 17 of 21 with real schedules, ties and every 21-game stretch (the 4%), and leaving out games and seasons |
| `exclude.py` | other ways to price flags, quarterbacks with 14 or more playoff starts, and the 2020 season |
| `search2.py` | searches with controls for playoffs, prime time, close games, results and season |
| `finish.py` | neutral sites in `games.json`, and home and road averages in `seasons.json` |
| `verify.py` | the headline numbers a second way, without the models |

3. From `chiefs/`, run `python3 src/charts.py FINAL.json ANSWER.json GAP.json`. It redraws every image and adds the tap positions to `games.json`. Add chart names to redraw only some of them.

| Image | Where it goes |
|---|---|
| `chiefs-grid.png`, `chiefs-grid-phone.png` | the lead figure in the story and on the home page, with a tap layer from `embed.js` |
| `chiefs-gap.png` | the home-road section, and a second slide for Reddit |
| `chiefs-lead.png` | link previews and cards, at 16:9 because Reddit crops to that shape. Upload it in Squarespace as the featured and social image. |
| `chiefs-reddit.png` | the heat map at 4:5 for posting to Reddit |
4. Raise `V` in `embed.js` and the `?v=` numbers in `post-body.html` and `home-lead.html`, then update the numbers in the text.

## Typed in by hand, so check these when updating

- `trends.py`: weekly and monthly Google Trends values for "chiefs refs" in the U.S.
- `finaldata.py`: fined fouls by team, counted from the NFL's accountability page for 2026 and archived copies of it for 2023 to 2025.
- `charts.py`: the 10 biggest calls, each team's best 21-game playoff stretch, the 37% note and the "29th of 32" and "3rd of 17" labels. The ranking chart stops with an error if those two ranks change. The gap chart does if the Chiefs no longer have the widest gap or if their number of games changes, because the game counts in its squares are typed in.

## Colors
The Chiefs' own red (#e31837) and gold (#ffb81c), at Samuel's request on Dec. 23, 2026. In the heat map and the four big squares, gold means flags were worth up to about 5 points to the Chiefs, red means 6 or more, and gray to charcoal means flags cost them. In the ranking and tile charts Kansas City is red with a gold highlight and every other team is gray. Page styles are in `<style id="nid-kc">` in post-body.html, tap panel and picker styles are in embed.js, and share card colors are `BRAND` in share/build.py. Text on white uses red, never gold.
