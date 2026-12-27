# Kelvin & Platte Press

The website for the press: a static site with no build step. Serve the folder as it is, for example with `python3 -m http.server`.

- `index.html` is the home page: the first print, then one entry for each place, then the story. `prints.html` shows the seven whole sheets. `front-range.html`, `flatirons.html`, `glasgow.html`, `edinburgh.html`, `breckenridge.html`, `acadia.html` and `olympic-mountains.html` are the print pages, with the same parts in the same order. `panorama/` has the panoramas you can look around. `credits.html` has the data credits. `404.html` is shown for a missing page (it expects the site at the root of its domain).
- The bar at the top and the footer are repeated in every page, so change them in all of them.
- `site.css` holds the styles. `site.js` starts the wide drawings at a good spot and lets a mouse drag them.
- `img/logo.svg`, `img/logo-small.svg` and the favicons are copies from `logo/` in the private `kelvin-platte-prints` repo, with the rose Randy chose on December 24, 2026 (the bud). Copy new files from there and don’t redraw them here.
- The other pictures come from the private repo too. Don't edit them here.
- `img/panorama-*.webp` are the home page's pictures of the panoramas, the same as on randysmithjr.com. `img/panorama-*-social.png` are for shared links.
- `making.html` is “How the panoramas are made”, linked from “Two rivers”. Its pictures (`img/making-*.webp`) are real working drawings, marked with the press’s name. Keep it general: no scripts, settings or exact methods.
- The maps beside “Two rivers” and the cross-sections are generated, and sit between comments in the pages.
- Fonts are Source Serif 4, as on the prints, and Overpass. Both are open licensed, and the licenses are in `fonts/`. The panorama pages load the same two and Overpass Mono from Google Fonts.

## Rules

- The prints are for sale. Never commit a clean print file. Every picture of one carries the press's name.
- Every footer links to `credits.html`. Keep the credits there complete (Ordnance Survey, laser surveys, OpenStreetMap, Copernicus), and keep the Sources, Scale and Omissions rows on the print pages. The panorama pages have their own credits too.
- Colors: green `#19352C`, ivory `#F4F0E4`, rose `#A65F60`, and rose on green `#C58A88`.

## The panoramas

- `panorama/museum/`, `glasgow/`, `edinburgh/`, `breckenridge/`, `acadia/`, `seattle/` and `flatirons/` are the seven pages. They share `panorama.js`, `panorama.css` and `base.css`. The pages, `data/` and `prints/` are generated elsewhere, so don't edit them by hand.
- `panorama/index.html` only sends people to the home page. Old randysmithjr.com addresses arrive at the first four pages with their settings (`?bearing=` and so on), so keep the folder names.
- `prints/` has low-resolution watermarked previews only.

## Before the prints go on sale

- Replace "In preparation" on the seven print pages with the shop link (a comment above each one shows how), and change the line at the top of `prints.html`.
- Check with the University of Glasgow about using its tower in the logo.
