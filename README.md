# Kelvin & Platte Press

The website for the press: a static site with no build step. Serve the folder as it is, for example with `python3 -m http.server`.

- `index.html` is the home page, `front-range.html` and `glasgow.html` are the two prints, and `404.html` is shown for a missing page (it expects the site at the root of its domain).
- `site.css` holds the styles. `site.js` starts the wide drawings at a good spot and lets a mouse drag them.
- `img/logo.svg`, `img/logo-small.svg` and the favicons are copies from `logo/` in the private `randysmithjr-prints` repo, with the rose Randy chose on December 24, 2026 (the bud). Copy new files from there and don’t redraw them here.
- `tools/pictures.py` makes the other pictures from that repo: `python3 tools/pictures.py ../randysmithjr-prints`. Run it again after a print changes.
- Fonts are Source Serif 4, as on the prints, and Overpass. Both are open licensed, and the licenses are in `fonts/`.

## Rules

- The prints are for sale. Never commit a clean print file. Every picture of one carries the press's name.
- Keep the credits in the footers (Ordnance Survey, laser surveys, OpenStreetMap) and the notes on what is exaggerated or left out.
- Colors: green `#19352C`, ivory `#F4F0E4`, rose `#A65F60`, and rose on green `#C58A88`.

## Before it goes live

- Replace "Not on sale yet" on both print pages with the shop link. A comment above each one shows how.
- Once there is a web address, add `rel="canonical"` and a sharing image to each page.
- Check with the University of Glasgow about using its tower in the logo.
