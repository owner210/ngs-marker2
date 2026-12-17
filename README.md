# Iowa Survey Marker Finder

A static website (Leaflet map) for viewing NGS survey markers with an icon per mark type.

## No Python? (school computer)
1. Open `converter.html` in a browser (Chrome/Edge), choose IA.zip, then download `marks.geojson`.
2. Put it in the `data` folder (replace the sample) and upload to GitHub.

## Setup with Python
1. Put your `IA.zip` in this folder.
2. Run: `python parse_ngs.py IA.zip` (needs Python 3, no extra packages). This creates `data/marks.geojson`.
3. Test locally: `python -m http.server` then open http://localhost:8000
4. Push to GitHub, then Settings > Pages > Deploy from branch `main` / root.

`data/marks.geojson` ships with 3 sample marks so the page works right away.

## Notes
- Marker codes map to icon categories in `CATS` inside `parse_ngs.py`. Add more there.
- Icons live in `icons/*.svg`; edit or replace them freely (keep the same file names).
- Check the first parsing run: if the count is 0 or low, open one datasheet in IA.zip and adjust the regexes.
- Do not commit IA.zip if it is very large (GitHub limit is 100 MB per file); `.gitignore` excludes it.
