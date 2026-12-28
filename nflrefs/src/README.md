# How the NFL referee review was made

Story: https://www.thenewsindata.com/stories/some-nfl-refs-call-roughing-the-passer-twice-as-often-as-others
Published Dec. 27, 2026, with games through Dec. 21, 2026. Corrected Dec. 28, 2026: `people.py` now joins officials the source lists under two spellings, which had split some careers in two.

The first chart names the 16 referees, whose flags are public record. The second and third charts don't name anyone, and these scripts only number the referees behind them: some have worked as few as four playoff games, and one or two of the six above the expected range in the third chart are probably there by coincidence. Please keep it that way.

## Steps

Make the flags and games first with steps 1 and 2 of `chiefs/src/README.md` (`flags.pkl`, `games.pkl` and the nflverse files in `raw/`). Then, in an empty work folder, with this folder on `PYTHONPATH`:

| Script | Makes |
|---|---|
| `tables.py` | small tables of flags thrown, flags accepted, games with their seven officials, and plays from scrimmage |
| `people.py` | used by `tables.py`: gives each official one spelling, from jersey numbers and last names |
| `referees.py` | `a.csv` (chart 1), `a-detail.csv` (raw counts and margins of error), `c.csv` (chart 3) and `numbers.json`: referee rates adjusted for sample size, the held-out seasons, and the 20,000 reshuffled schedules |
| `playmodel.py` | `b.csv` (chart 2) and `when.json`: playoffs and the first five minutes against the same kinds of plays |
| `seats.py` | `seats.json`: how much each of the seven officials moves each foul |
| `others.py` | `others.json`: home teams, favorites, prime-time teams and make-up calls |
| `charts.py . OUT` | every image. Set `TIMES` to a folder with the Times New Roman files, which aren't in this repo |

`fouls.py` says which fouls count as judgment calls. `lean.py` and `reshuffle.c` hold the reshuffling. The numbers use fixed random seeds, so a rerun on the same data gives the same results.

## Images

| Image | Where it goes |
|---|---|
| `refs-calls`, `refs-playoffs`, `refs-teams` | the three charts in the story, each with a `-phone` version and a 4:5 `-reddit` version |
| `refs-lead` | link previews and cards, 16:9 |

## Colors

The heat map uses a diverging scale because the league average sits in the middle: blue for fewer flags, neutral gray at zero, red for more. The two sides darken equally for the same distance from average, the scale is even from −50 to +50, and blue and red stay distinct for color-blind readers. Every square also prints its number.

## Definitions

- **Adjusted for sample size (chart 1):** each referee's flags divided by the league average for the same seasons, then pulled toward average by the share of the gap that chance could produce over that many games.
- **Same kinds of plays (chart 2):** run or pass, down, distance, field position, score, shotgun, no huddle, season, and how often both teams are flagged in the other half of their season.
- **Expected range (chart 3):** referees dealt again at random among the games of the same week, with no more repeat meetings in a season than really happened. The bar runs from the 5th to the 95th percentile.
