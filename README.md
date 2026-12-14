# Metro Guesser

Pick a city, then draw its metro lines from memory on a blank map. You get a
score out of 100, and thin lines show how far off you were.

There are four cities, each with its own postage stamp and collage: Delhi,
Mumbai, Bengaluru and Hyderabad.

**Live:** https://an1kens.github.io/metro-guesser/

## Run locally

It's a static site with no build step:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.

- `js/game.js`: drawing and scoring
- `js/cities.js`: the stamps, collages and score jokes
- `maps/`: city outlines, water and metro lines
- `tools/`: the scripts that made the maps and artwork (the photos, raw map data
  and full fonts they read are not included)

## Credits

- Metro lines, borders and water: © OpenStreetMap contributors, under the
  [Open Database License](https://www.openstreetmap.org/copyright).
- Photos: from Wikimedia Commons, cut out and recoloured. Each one is credited,
  with its licence, in `credits.html`.
- Fonts: SIL Open Font License (`fonts/OFL.txt`).
