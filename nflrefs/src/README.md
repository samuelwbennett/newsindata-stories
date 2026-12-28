# How the NFL referee review was made

Story: https://www.thenewsindata.com/stories/some-nfl-refs-call-roughing-the-passer-twice-as-often-as-others
Published Dec. 27, 2026, with games through Dec. 21, 2026. Corrected Dec. 28, 2026: `people.py` now joins officials the source lists under two spellings, which had split some careers in two.

Updated Dec. 28, 2026: the second chart now shows every pairing of the 16 referees with a team, by name, in place of a chart of 35 unnamed referees.

The first two charts name the 16 referees, whose flags are public record. The team chart shows all 472 pairings, because no single pairing proves a referee favors or dislikes a team: about five would stand out on random schedules, and at least one as lopsided as the strongest turns up in about one of six. The playoff chart and the wider test of 35 referees (`c.csv`) only number the people behind them, some of whom have worked as few as four playoff games. Please keep it that way.

## Steps

Make the flags and games first with steps 1 and 2 of `chiefs/src/README.md` (`flags.pkl`, `games.pkl` and the nflverse files in `raw/`). Then, in an empty work folder, with this folder on `PYTHONPATH`:

| Script | Makes |
|---|---|
| `tables.py` | small tables of flags thrown, flags accepted, games with their seven officials, and plays from scrimmage |
| `people.py` | used by `tables.py`: gives each official one spelling, from jersey numbers and last names |
| `referees.py` | `a.csv` (chart 1), `a-detail.csv` (raw counts and margins of error), `c.csv` (the wider test of 35 referees) and `numbers.json`: referee rates adjusted for sample size, the held-out seasons, and the 20,000 reshuffled schedules |
| `pairings.py` | `d.csv` (chart 2) and `pairings.json`: the 16 referees against every team, with the same reshuffling |
| `playmodel.py` | `b.csv` (chart 3) and `when.json`: playoffs and the first five minutes against the same kinds of plays |
| `seats.py` | `seats.json`: how much each of the seven officials moves each foul |
| `others.py` | `others.json`: home teams, favorites, prime-time teams and make-up calls |
| `charts.py . OUT` | every image. Set `TIMES` to a folder with the Times New Roman files, which aren't in this repo |

`fouls.py` says which fouls count as judgment calls. `lean.py` and `reshuffle.c` hold the reshuffling. The numbers use fixed random seeds, so a rerun on the same data gives the same results.

## Images

| Image | Where it goes |
|---|---|
| `refs-calls`, `refs-playoffs`, `refs-teams` | the three charts in the story, each with a `-phone` version and a 4:5 `-reddit` version |
| `refs-lead` | link previews and cards, 16:9: the whole first chart |
| `refs-teams-wide` | the link preview for the team chart's own share page, 16:9 |

## Colors

The heat maps use a diverging scale because the league average sits in the middle: blue for fewer flags, neutral gray at zero, red for more. The two sides darken equally for the same distance from average, the scale is even from −50 to +50, and blue and red stay distinct for color-blind readers. Every square in the first chart also prints its number, and so does every outlined square in the team chart.

## Definitions

- **Adjusted for sample size (chart 1):** each referee's flags divided by the league average for the same seasons, then pulled toward average by the share of the gap that chance could produce over that many games.
- **Net flags on the team (chart 2):** judgment flags on the team minus those on its opponent in each game, less the league's home edge and the team's own average for that season, then pulled toward zero by the share of a gap that size that random schedules produce over that many games. A pairing stands out past 2.58 standard deviations, the 1-in-100 line.
- **Same kinds of plays (chart 3):** run or pass, down, distance, field position, score, shotgun, no huddle, season, and how often both teams are flagged in the other half of their season.
- **Expected range (the wider test):** referees dealt again at random among the games of the same week, with no more repeat meetings in a season than really happened. The bar runs from the 5th to the 95th percentile.
