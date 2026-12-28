# The videos

`render.sh tall 1024` makes the 9:16 Reel (34.1 seconds) and `render.sh wide 2304` makes the 16:9 YouTube version (76.8 seconds), both at 30 frames a second. The paths at the top of each file point to the folder it was built in.

| File | What it does |
|---|---|
| `film.c`, `lib.py` | a cloth simulation for the penalty flags, a small renderer for them, and fast picture mixing. Build with the command on the first line of `film.c` |
| `plates.py tall\|wide` | draws the chart pages, titles and numbers once in matplotlib, from the same tables as the story, and checks the figures on screen against the data |
| `film.py tall\|wide still 0,60,…` | draws single frames. With `run`, writes the video |
| `music.py tall\|wide` | an original drumline and marimba track, timed to the scenes |
| `art.py tall\|wide` | the Reel cover and the YouTube thumbnail |

Every yellow flag in the first chart scene stands for one roughing flag per 100 games.
