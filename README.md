# Kelvin & Platte Press

The website for the press: a static site with no build step. Serve the folder as it is, for example with `python3 -m http.server`.

- `index.html` is the home page: the four panoramas, then their prints. `panorama/` has the panoramas you can look around. `front-range.html` and `glasgow.html` say more about those two prints; the Breckenridge and Mount Desert Island prints are described on their panorama pages. `404.html` is shown for a missing page (it expects the site at the root of its domain).
- `site.css` holds the styles. `site.js` starts the wide drawings at a good spot and lets a mouse drag them.
- `img/logo.svg`, `img/logo-small.svg` and the favicons are copies from `logo/` in the private `kelvin-platte-prints` repo, with the rose Randy chose on December 24, 2026 (the bud). Copy new files from there and don’t redraw them here.
- `tools/pictures.py` makes the other pictures from that repo: `python3 tools/pictures.py ../kelvin-platte-prints`. Run it again after a print changes.
- `img/panorama-*.webp` are the home page's pictures of the panoramas, the same as on randysmithjr.com, where `tools/home/panoramas.js` makes them. `img/panorama-*-social.png` are for shared links.
- Fonts are Source Serif 4, as on the prints, and Overpass. Both are open licensed, and the licenses are in `fonts/`. The panorama pages load the same two and Overpass Mono from Google Fonts.

## Rules

- The prints are for sale. Never commit a clean print file. Every picture of one carries the press's name.
- Keep the credits in the footers (Ordnance Survey, laser surveys, OpenStreetMap) and the notes on what is exaggerated or left out.
- Colors: green `#19352C`, ivory `#F4F0E4`, rose `#A65F60`, and rose on green `#C58A88`.

## The panoramas

They moved here from randysmithjr.com in December 2026.

- `panorama/museum/` is Front Range from City Park, from the west side of the Denver Museum of Nature & Science. `panorama.js` draws the labels, compass and cross-sections over the terrain drawing, and the trees and buildings in front of the range. `base.css` has the type, colors and the bar at the top that all four pages share.
  - `glasgow/` is Glasgow from Gilmorehill, a full circle. It uses the same script with its own settings (`<script id="scene">` in each page) and its own sentences in `glasgow/words.js`. The drawing is in 30 degree pieces in `data/glasgow-tower/`, with one file per sightline in `lines/`. `data/glasgow-sources.json` has the datasets, dates and checks.
  - `breckenridge/` is The Tenmile Range from Breckenridge. It opens at true proportions. Its data is `data/breckenridge-boreas-road.json` and `.svg`, with sources in `data/breckenridge-sources.json`.
  - `acadia/` is Mount Desert Island from the Cranberry Isles. Its view crosses north, so bearings run from 260 to 440 in the data. It opens at true scale, with the print’s doubled land as a choice. The section on the old postcard shows no picture until `tools/panorama/acadia/viewpoint.json` says permission is on file.
  - `data/` has one `.json` (skyline, summits, sightlines, outlines of hidden ranges) and one `.svg` (the drawing) per viewpoint. `prints/` has low-resolution watermarked previews only, as PDFs and framed mockups. The ground-level museum print is on hold, so that view links to the terrace print (`prints` in the page's scene settings). The prints are for sale: never commit the clean files or the script that makes them. The four pages, `data/` and `prints/` are generated, so change `tools/panorama/` instead.
  - `panorama/index.html` only sends people to the home page. Old randysmithjr.com addresses arrive at the four pages with their settings (`?bearing=` and so on), so keep the folder names.
  - `data/sources.json` lists the datasets, dates and settings. The numbers in it are typed by hand; update it after a rebuild.
- `tools/panorama/` makes the panorama. It needs Python with numpy, numba, pyproj, rasterio, shapely and pillow. The terrain is about 4 GB and stays out of the repo.
  1. `mkdir data && python3 fetch_dem.py` saves the USGS terrain in `./data`, and `python3 fetch_near.py data` adds the 1 meter lidar around the diamond. Get the Colorado names file from the link in `sources.json`.
  2. `python3 test_model.py` checks the sightlines against made-up terrain with known answers.
  3. `python3 surface.py DEM_FOLDER` saves the laser points for the museum views, `python3 buildings.py DEM_FOLDER` gets the building outlines, and `surface.py` again draws both (these also need laspy, lazrs and pyarrow).
  4. `python3 build.py DEM_FOLDER NAMES_FILE` writes `panorama/data/`, then `python3 make_page.py` writes the museum page. It also writes data for the City Park ballfield, a view that is retired: don’t add it back.
  - `viewpoints.json` sets where each view stands: `labels.json` lists the peaks that get a permanent label. `trim` leaves trees closer than that many meters out of the drawing without changing what counts as hidden, and `see` draws them see-through. `heights.json` has the summit heights to show in place of the terrain model's, and `elevation-register.json` (also in `panorama/data/`) says where each one comes from.
  - The trees and buildings in `panorama/data/museum-terrace.json` (`front`) are drawn by a private script. After `build.py`, put them back from the committed file, or the older trees return. `opens` in `make_page.py` gives the bearings the museum's own walls leave open, and `shop` is where a store link goes once there is one.
- Panorama scales: with “True proportions” off, `panorama.js` draws land four times taller than life (`LAND`) and the city and trees 1.5 times (`CITY`), like print No. 1. The two scales meet at `hinge`: the foot of the drawing in Denver, half a degree below level in Glasgow, where the hills end and the city begins. Glasgow opens at true proportions. Its stretched view draws hills at twice life and leaves the city true, like its print (`LAND` and `CITY` in `tiles.py`, which `page.py` passes to the page as `scale`), and has its own pictures (`tall-city`, `tall-land`). The museum's ground level keeps one scale (`even`), because there the trees in the way are the point. None of this touches angles or visibility. The terrace's drawing comes from the private print repo.
- `tools/panorama/glasgow/` makes the Glasgow data and page. `glasgow.py` holds the eye position and the sightline math. Run in this order: `region`, `cop`, `os50`, `city`, `mid`, `wires`, `cranes`, `masts`, `names`, `infra`, `ids`, `vis`, `solids`, `land`, `marks`, `draw`, `city_draw`, `targets`, `scene`, `tiles`, then `page.py` and `pictures.py`. `tiles.py` turns the SVG pieces into WebP pictures at four sizes, which the page shows because the SVGs are too heavy to redraw while turning; run it again whenever a piece changes. The SVGs still draw the "Closer" picture and the print. Intermediate files are several GB and land in the folder you run from. `second.py` compares the skyline with the radar survey. `wires.py` takes overhead power lines out of the laser surface, because each cable otherwise hides what is behind it like a wall. `cranes.py` takes out the tower cranes that were up in April 2021. `masts.py` does the same for pylons, masts and wind turbines beyond 3 km, which otherwise fill in as solid towers on the skyline. `landmarks.py` draws nineteen landmarks one at a time for `city_draw.py`: positions and rooflines from the survey, windows and tracery from general knowledge. `bell_tower.py` is the drawing beside the title; the private print repo has the same file. To change wording or label lists, only `page.py` is needed.
- `tools/panorama/breckenridge/` makes the Breckenridge data and page with the shared model, `page.html` and `panorama.js`. `viewpoint.json` holds the eye point and the names. Run `build.py`, then `pictures.py` with the artwork from the private print kit, then `page.py`. The names have to match `labels.json` in the print kit. In `panorama.js`, `bank`, `trees` and `taller` in a page's scene settings replace sentences that only fit Denver.
- `tools/panorama/acadia/` does the same for the Acadia page: `verdicts.py`, then `pictures.py`, then `page.py`. The notes at the top of `page.py` say how to add the postcard.

## Before the prints go on sale

- Replace "Not on sale yet" on both print pages with the shop link (a comment above each one shows how), change the line under "The prints" on the home page, and fill in `shop` in each panorama's settings (`make_page.py` and the `page.py` files).
- Check with the University of Glasgow about using its tower in the logo.
