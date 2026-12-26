"""Writes panorama/museum/index.html, with a drawing and a plain list that work before the script runs."""
import json, math, os, shutil
from html import escape
from museum import section
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, '../../panorama')
L = json.load(open(f'{HERE}/labels.json')); V = json.load(open(f'{HERE}/viewpoints.json')); FT, MI = .3048, 1609.344
FIRST = ['Mount Blue Sky', 'Longs Peak', 'Pikes Peak', 'James Peak', 'Mestaa’ėhehe Mountain', 'North Arapaho Peak', 'Mount Morrison', 'Devils Head', 'Lookout Mountain|Jefferson', 'Mount Audubon', 'Bergen Peak', 'Bear Peak|Boulder', 'The Flatirons']
# Names the prints leave out. They stay in the list and get a label when someone picks them. No. 1 leaves out Mount Meeker too, so that Longs Peak stands alone
QUIET = ['Mount Alice', 'Ypsilon Mountain', 'Rosalie Peak', 'Meridian Hill', 'Legault Mountain', 'Mount Tom', 'Storm Mountain']


def seen(view):
    """Summits in view, picked the way the page's own list picks them: on the skyline or in front of it, and not behind a tree or a building."""
    return [p for p in json.load(open(f'{P}/data/{view}.json'))['peaks'] if p['k'] in ('skyline', 'visible') and 't' not in p]


t = open(f'{HERE}/page.html').read(); shutil.copy(f'{HERE}/elevation-register.json', f'{P}/data/')      # linked from the page
# What kind of view this is. panorama.js reads it; the Glasgow page has its own.
SCENE = {'from': 180, 'to': 360, 'wrap': False, 'units': 'feet', 'high': 2.6, 'low': -.6, 'unit': [100, 300], 'spans': [180, 90, 60, 30], 'least': 20, 'relief': True, 'start': {'bearing': [271, 256], 'span': [60, 30]},
         'whole': 'Whole range', 'ask': {'id': 205084, 'name': 'Grays Peak'}, 'also': {'204716': 'mount evans mt blue sky mt evans'}}
H = json.load(open(f'{HERE}/heights.json'))['feet']; SCENE['heights'] = H; high = lambda p: H.get(str(p['id'])) or p['z'] / FT
n = {k: str(len({tuple(p['ll']) for p in seen(k)})) for k in V if k.startswith('museum')}      # two summits have two names each, and count once
about = lambda k: f'about {int(int(n[k]) / 10 + .5) * 10}'     # what a tree covers is only roughly known
PAGES = [dict(
    views=['museum-terrace', 'museum-ground'], quiet=['Mount Meeker'], WHICH='Colorado Panoramas, No. 1, from the fourth-floor terrace.', scene={'inset': 'The museum from the side', 'opens': {'museum-terrace': [187, 334]}, 'even': ['museum-ground'], 'name': 'Front Range from City Park', 'editions': {'museum-terrace': 'Colorado Panoramas No. 1, museum, fourth-floor terrace', 'museum-terrace-mountains': 'Colorado Panoramas No. 1, museum, fourth-floor terrace, mountains only'}, 'shop': {}, 'printed': {'museum-terrace': 'Colorado Panoramas, No. 1, from the fourth-floor terrace.', 'museum-ground': 'There’s no print from ground level. This is No. 1, from the fourth-floor terrace.'}, 'prints': {'museum-ground': 'museum-terrace'}}, PATH='museum/', SHEET='front-range.html', SITE='../../', HERE='../', TITLE='Front Range from City Park', TAB='Front Range from City Park: the museum', ABOUT='A labeled drawing of the mountains from the west side of the Denver Museum of Nature & Science, with the trees and downtown buildings in front of them.',
    SOCIAL='panorama-museum-social.png', SOCIALALT='Drawing of the Front Range behind the downtown Denver skyline, with the peaks labeled', OTHERS='<a href="../breckenridge/">Breckenridge</a><a href="../acadia/">Acadia</a><a href="../glasgow/">Glasgow</a>', INSET=section(), TOWN='<label><input type="checkbox" id="town" checked>Trees and buildings</label>', PRINTALT='The museum panorama',
    RISE='The mountains are drawn four times taller than life, and the city and trees 1.5 times.', PRINTRISE='On the print, the mountains are four times taller than life and the city and trees 1.5 times. The strip under them is at true proportions.',
    DISCLOSE='The trees are as they stood in 2020. The terrace drawing leaves out the closest ones and the museum’s own walls, and at ground level the closest trees are see-through. Weather and haze can change what you see.', CHECK='''<p>I checked the version of this skyline from the City Park ballfield, about 1,100 feet away, against a second survey, made by radar satellite. Beyond the first three miles, the two agree to about a hundredth of a degree across most of the view.</p>''', SUBJECT='Print%3A%20Front%20Range%20from%20City%20Park%2C%20No.%201%2C%20fourth-floor%20terrace',
    INTRO=f'<p>From the fourth-floor terrace of the museum in City Park, {about("museum-terrace")} summits clear the trees and the downtown skyline. Take the elevator down to ground level and {about("museum-ground")} do.</p>',
    FOOT='<p>Buildings: © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>, by way of Overture Maps, downloaded December 23, 2026.</p>\n<p>An independent work, not affiliated with the Denver Museum of Nature &amp; Science.</p>\n',
    SPOT='''<p>Both views are from the west side of the Denver Museum of Nature &amp; Science. One is from the fourth-floor Sky Terrace, whose floor is about 49 feet above the ground outside. The other is from the ground just below it.</p>
<p>The land looks nearly the same from both. What changes is what’s in front of it. The trees come from the same laser survey as the ground, flown in 2020, out to about 3.7 miles. The buildings are drawn from OpenStreetMap’s outlines and heights. Trees have grown since the survey, and winter branches let more through than this shows. You can turn them off to see the land alone.</p>
<p>From the terrace, I left out the trees within about 1,100 feet, because they’d cover much of the drawing. They do hide 13 smaller summits from the real terrace. Those still count as hidden, and if you pick one, the page says so.</p>
<p>From the terrace, the mountains and the city are drawn at separate scales. At four times their height the mountains are easy to tell apart, but the towers would look like needles, so the city and trees are only 1.5 times. That lets more of the mountains show over the roofs than you’d really see. What counts as hidden doesn’t come from the drawing. It’s worked out from the true heights, and “True proportions” draws it that way. At ground level everything has one scale, three times life, because the trees in the way are the point.</p>
<p>I left the museum’s own walls out, so the view runs all the way from south to north. On the real terrace they cover about the first 7 degrees and the last 26.</p>
<p>I lined the drawing up with <a href="https://www.loc.gov/item/2015633529/">Carol M. Highsmith’s photograph from the terrace</a>, at the Library of Congress. The towers and the mountains behind them land in the same places.</p>''',
    NEAR='''<p>The nearest 1,000 feet of ground come from a finer laser survey, with a height every 3 feet.</p>''')]
for g in PAGES:
    v = g['views'][0]; have = seen(v); names = L['city-park']; order = [x for x in FIRST + [x for x in names if x not in FIRST]]; peaks = []
    for x in order:
        x, _, c = x.partition('|'); k = [p for p in have if p['n'] == x and c in p['c']]
        if k: peaks.append(max(k, key=lambda p: (p['k'] == 'skyline', p['z'])))
    rows = '\n'.join(f'<li><div class="row"><b>{escape(p["n"])}</b><span>{int(high(p) / 10 + .5) * 10:,} ft</span><small>{p["d"] / MI:.1f} miles, {p["b"]:.1f}°</small></div></li>' for p in peaks)
    ids = [p['id'] for p in peaks]; ids += [p['id'] for x in order for p in json.load(open(f'{P}/data/{v}.json'))['peaks'] if (p['n'], ) == (x.partition('|')[0], ) and x.partition('|')[2] in p['c'] and p['k'] in ('skyline', 'visible') and p['id'] not in ids and 't' in p]
    hush = {p['id'] for k in g['views'] for p in json.load(open(f'{P}/data/{k}.json'))['peaks'] if p['n'] in QUIET + g.get('quiet', [])}; ids = [x for x in ids if x not in hush]
    opts = ''.join(f'<button type="button" data-view="{k}" aria-pressed="{str(not i).lower()}">{escape(V[k]["short"])}</button>' for i, k in enumerate(g['views']))
    h = t
    for k, x in (dict(g, ROWS=rows, OPTIONS=opts, NAMES=json.dumps(ids), SCENE=json.dumps(SCENE | {'views': g['views']} | g['scene'], ensure_ascii=False), VIEW=v) | dict(SITE=g['SITE'])).items():
        if k not in ('views', 'scene', 'quiet', 'SITE', 'HERE'): h = h.replace('{{' + k + '}}', escape(x) if k == 'ABOUT' else x)
    h = h.replace('{{SITE}}', g['SITE']).replace('{{HERE}}', g['HERE']); assert '{{' not in h
    os.makedirs(f'{P}/{g["PATH"]}', exist_ok=True); open(f'{P}/{g["PATH"]}index.html', 'w').write(h)
