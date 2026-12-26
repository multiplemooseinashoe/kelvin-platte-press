"""Draws the two small maps beside "Two rivers" and puts them in index.html, between the "map" comments. Both cover 24 by 18 km, north up, so they are at one scale.
Usage: python3 tools/rivers.py FOLDER     Needs geopandas. FOLDER holds these, unzipped, in any subfolders:
- oprvrs_gb.gpkg, OS Open Rivers from https://osdatahub.os.uk/downloads/open/OpenRivers
- NHD_H_10190002, 10190003 and 10190004 _HU8_GPKG.gpkg, the National Hydrography Dataset from https://prd-tnm.s3.amazonaws.com/index.html?prefix=StagedProducts/Hydrography/NHD/HU8/GPKG/
The courses are the surveyed center lines, simplified by less than a line's width. The widths of the lines are by eye: the named river is heaviest."""
import glob, os, re, sys, warnings
import geopandas as gpd
from pyproj import Transformer
from shapely.geometry import box
from shapely.ops import linemerge, unary_union
warnings.filterwarnings('ignore')
HOME = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html'); IVORY, SAGE = '#f4f0e4', '#8fae9d'
W, H, UNIT = 24000, 18000, 75      # metres across and down, metres to one unit of the drawing
find = lambda name: glob.glob(f'{sys.argv[1]}/**/{name}', recursive=True)


def lines(files, layer, column, names, crs, frame):
    """The named watercourses inside the frame, each as one geometry in drawing units."""
    got = {}
    for f in files:
        here = gpd.GeoSeries([frame], crs=crs).to_crs(gpd.read_file(f, layer=layer, rows=1).crs).total_bounds
        g = gpd.read_file(f, layer=layer, bbox=tuple(here)).to_crs(crs)
        for n, part in g[g[column].isin(names)].groupby(column): got.setdefault(n, []).extend(part.geometry.force_2d())
    x0, y0, _, y1 = frame.bounds
    def path(geoms):
        g = unary_union(geoms).intersection(frame); g = linemerge(g) if g.geom_type == 'MultiLineString' else g
        d = ''
        for l in getattr(g, 'geoms', [g]):
            if l.length < 800: continue
            d += 'M' + 'L'.join(f'{(x - x0) / UNIT:.1f} {(y1 - y) / UNIT:.1f}' for x, y in l.simplify(22).coords)
        return d
    return {n: path(v) for n, v in got.items()}


def draw(name, crs, corner, files, layer, column, river, others, you, labels, title):
    frame = box(corner[0], corner[1], corner[0] + W, corner[1] + H); got = lines(files, layer, column, [river, *others], crs, frame)
    missing = {river, *others} - set(got); assert not missing, missing
    x, y = Transformer.from_crs(4326, crs, always_xy=True).transform(*you); x, y = (x - corner[0]) / UNIT, (frame.bounds[3] - y) / UNIT
    w, h = W / UNIT, H / UNIT; thin = ''.join(f'<path d="{got[n]}" stroke-width="{others[n]}"/>' for n in others)
    text = ''.join(f'<text x="{a}" y="{b}" text-anchor="{anchor}"' + (f' transform="rotate({turn} {a} {b})"' if turn else '') + (' class="main"' if main else '') + f'>{t}</text>' for t, a, b, anchor, turn, main in labels)
    bar = 5 * 1609.344 / UNIT; right, low = w - 12, h - 12
    svg = (f'<svg viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="{title}"><g fill="none" stroke-linejoin="round" stroke-linecap="round"><g stroke="{SAGE}">{thin}</g><path d="{got[river]}" stroke="{IVORY}" stroke-width="3"/></g>'
           f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#c58a88" stroke="#19352c" stroke-width="1.5"/>{text}<path d="M{right - bar:.1f} {low - 5}v5H{right}v-5" fill="none" stroke="{IVORY}"/><text x="{right - bar / 2:.1f}" y="{low - 6}" text-anchor="middle" class="bar">5 miles</text></svg>')
    page = open(HOME).read(); page, n = re.subn(f'(<!-- map: {name} -->).*?(<!-- end -->)', lambda m: m[1] + svg + m[2], page, flags=re.S); assert n == 1
    open(HOME, 'w').write(page); print(name, len(svg) // 1024, 'KB')


draw('kelvin', 27700, (252500, 662000), find('oprvrs_gb.gpkg'), 'watercourse_link', 'watercourse_name', 'River Kelvin',
     {'River Clyde': 2, 'Allander Water': .9, 'Glazert Water': .9, 'Luggie Water': .9, 'Bothlin Burn': .9}, (-4.288639, 55.871093),
     [('River Kelvin', 226, 43, 'middle', -19, True), ('Clyde', 36, 218, 'start', 0, False), ('University spire', 76, 183, 'start', 0, False)], 'The River Kelvin, from its source in the northeast to the Clyde. A dot marks the spire of the University of Glasgow, beside the Kelvin near its mouth.')
draw('platte', 26913, (490500, 4387500), find('NHD_H_1019000[234]_HU8_GPKG.gpkg'), 'NHDFlowline', 'gnis_name', 'South Platte River',
     {'Clear Creek': .9, 'Cherry Creek': .9, 'Bear Creek': .9, 'Sand Creek': .9, 'Ralston Creek': .9}, (-104.943627, 39.747518),
     [('South Platte', 137, 180, 'start', 0, True), ('Cherry Creek', 226, 143, 'start', 0, False), ('Museum terrace', 200, 81, 'start', 0, False)], 'The South Platte River running north through Denver, joined by Cherry Creek. A dot marks the museum terrace in City Park, east of the river.')
