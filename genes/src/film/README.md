# Gene therapy animation

31 seconds, 1080×1350, 30 frames a second, loops. Files on the site: `drugprice/how-gene-therapy.mp4` and `drugprice/how-gene-therapy-phone.mp4`, played by `drugprice/how-video.js`.

1. `python mats.py` (Blender's Python package) renders each material once on a ball and exports the virus shell and protein shapes. The results are here as `cap-*.png` and `shapes.npz`, so this step can be skipped.
2. `gcc -O3 -march=native -ffast-math -shared -fPIC -o librast.so rast.c -lm` builds the small renderer.
3. `python film.py still sheet.png .32 1 5 9 23 28` draws stills at those seconds. `python film.py part 0 2 p0.mp4` and `python film.py part 1 2 p1.mp4` render the two halves (about four minutes).
4. Join the halves with ffmpeg's concat demuxer, then encode with x264 (crf 24 for the page, crf 25 at 864×1080 for phones).

`act1.py` holds the camera, virus and protein timing for the first ten seconds. `film.py` holds the words, the chart, the last scene and the overall timing. The dates come from `genes/src/data.py` and are checked against `data/gene-therapies-by-gene-length.csv` on every run. Times New Roman isn't in the repo; `film.py` reads it from the folder in its font line.
