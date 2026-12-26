"""Draws the ground under two sightlines and puts each drawing on its print's page, between the "section" comments: Ben Lomond in glasgow.html, Sargent Mountain in acadia.html and Pacific Peak in making.html.
The ground comes from the panoramas' own data. The bend of the earth and of light is taken off the heights, so the sightline is straight. Usage: python3 tools/sections.py"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); DATA = f'{ROOT}/panorama/data'; BEND = .857 / (2 * 6371000); WIDE = 1200
low = lambda d, z: z - d * d * BEND


def draw(page, ground, eye, top, tall, names, title):
    """`tall` is how many times taller than life. `names` are (words, metres out, height, anchor, up)."""
    far, z = top; k = WIDE / far; peak = max(low(d, h) for d, h in ground + [top]); head = 70; base = head + (peak + 0) * k * tall; Y = lambda v: base - v * k * tall
    points = ' '.join(f'{d * k:.1f},{Y(low(d, h)):.1f}' for d, h in ground + [top]); floor = min(low(d, h) for d, h in ground); foot = Y(floor) + 24
    text = ''.join(f'<text x="{d * k:.0f}" y="{Y(low(d, h)) - up:.0f}" text-anchor="{a}">{t}</text>' for t, d, h, a, up in names)
    svg = (f'<svg class="cut" viewBox="0 0 {WIDE} {foot:.0f}" role="img" aria-label="{title}"><polygon points="0,{foot:.0f} {points} {WIDE},{foot:.0f}" fill="#8fae9d"/><path d="M0 {Y(eye):.1f}L{WIDE} {Y(low(far, z)):.1f}" stroke="#c58a88" stroke-width="2.5" vector-effect="non-scaling-stroke"/><circle cx="6" cy="{Y(eye):.1f}" r="6" fill="#f4f0e4"/>{text}</svg>')
    f = f'{ROOT}/{page}'; h = open(f).read(); h, n = re.subn(r'(<!-- section -->).*?(<!-- end -->)', lambda m: m[1] + svg + m[2], h, flags=re.S); assert n == 1; open(f, 'w').write(h); print(page, f'{foot:.0f} tall')


G = json.load(open(f'{DATA}/glasgow-tower.json')); b = next(p for p in G['peaks'] if p['id'] == 'ben-lomond'); g = [p for p in json.load(open(f'{DATA}/glasgow-tower/lines/ben-lomond.json'))['g'] if p[0] < b['d']]
draw('glasgow.html', g, G['observer']['eye'], (b['d'], b['z']), 8, [('Spire', 0, 330, 'start', 0), ('Kilpatrick Hills', 11300, 316, 'middle', 40), ('Ben Lomond', b['d'], b['z'], 'end', 24)], 'A cross-section from the spire to Ben Lomond. The sightline passes just over the Kilpatrick Hills and reaches the summit.')
A = json.load(open(f'{DATA}/acadia-cranberry.json')); s = next(p for p in A['peaks'] if p['n'] == 'Sargent Mountain'); sea = A['ground']
draw('acadia.html', [p for p in s['p'] if p[0] < s['d']], sea + A['eye'], (s['d'], s['z']), 3, [('Penobscot', 6900, 349, 'end', 26), ('Sargent', s['d'], s['z'], 'end', 24)], 'A cross-section from the water to Sargent Mountain. The sightline to its summit just touches the side of Penobscot Mountain on the way.')
B = json.load(open(f'{DATA}/breckenridge-boreas-road.json')); c = next(p for p in B['peaks'] if p['n'] == 'Pacific Peak')
draw('making.html', [p for p in c['p'] if p[0] < c['d']], B['ground'] + B['eye'], (c['d'], c['z']), 1.5, [('Pacific Peak', c['d'], c['z'], 'end', 24)], 'A cross-section from Boreas Pass Road to Pacific Peak. A nearer ridge rises above the sightline.')
