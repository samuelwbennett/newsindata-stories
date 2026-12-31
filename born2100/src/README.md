# Three in four babies born in 2027 are on track to see the year 2100

These scripts make every chart, the lookup and the data files for the story. They use matplotlib, numpy, pandas, geopandas, pyproj, shapely and pyreadr.

1. Download the data files of the `wpp2024` R package (https://github.com/PPgp/wpp2024, CC BY 3.0 IGO), which holds the United Nations' World Population Prospects 2024, and put the Natural Earth 1:10m country shapes beside them.
2. `load.py` reads births, death rates by single year of age, and head counts. `cohort.py` follows one birth year through the death rate for each age and calendar year. `all.py` does that for every country and writes `countries.csv`, and `facts.py` prints the figures used in the text.
3. `shapes.py` matches Natural Earth borders to the U.N. country list, `anchor.py` picks a place for each country's flower, and `dots.py` and `garden.py` lay the dots out and keep the flowers from overlapping.
4. `lead.py` draws the two-map chart, `map2100.py` the world map, `sprite.py` the sheet of 101 flowers and `table.py` the lookup table.

One dot is 50,000 babies. Set `TIMES` to a folder holding the Times New Roman font files before drawing.
