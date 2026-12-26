"""Makes the pictures in img/ from the private prints repo: python3 tools/pictures.py ../kelvin-platte-prints [NAME...]
Needs pymupdf and pillow. Every picture carries the press's name, because the prints are for sale and this site is public.
Nothing from prints/print-ready/ may be copied here without that mark."""
import os, sys
import pymupdf
from PIL import Image, ImageDraw, ImageFont

KIT = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'img')
FACE = f'{KIT}/kit/fonts/SourceSerif4-Regular.ttf'
UNIT = 36 / 2000  # crops are measured on a sheet drawn 2000 wide and 667 tall

PLACE = {'museum-terrace': 'denver', 'glasgow-tower': 'glasgow', 'breckenridge-boreas-road': 'breckenridge', 'acadia-cranberry': 'acadia'}  # the folder each sheet is in

# name: (sheet, left, top, right, bottom, pixels wide, where the marks go as shares of the picture, mark height in pixels)
PICTURES = {
    'front-range-sheet': ('museum-terrace', 0, 0, 2000, 666.6, 2000, [(.74, .62)], 60),
    'front-range-strip': ('museum-terrace', 42, 92, 1958, 485, 4600, [(.08, .88), (.29, .86), (.62, .86), (.86, .88)], 76),
    'front-range-tall': ('museum-terrace', 740, 322, 1240, 485, 1500, [(.16, .62)], 44),
    'front-range-true': ('museum-terrace', 740, 496, 1240, 551, 1500, [(.16, .74)], 30),
    'glasgow-sheet': ('glasgow-tower', 0, 0, 2000, 666.6, 2000, [(.5, .37), (.5, .8)], 60),
    'glasgow-north': ('glasgow-tower', 42, 34, 1958, 295, 4600, [(.1, .8), (.4, .8), (.68, .8), (.9, .8)], 70),
    'glasgow-south': ('glasgow-tower', 42, 299, 1958, 592, 4600, [(.1, .84), (.36, .8), (.66, .8), (.9, .84)], 70),
    'glasgow-clyde': ('glasgow-tower', 864, 299, 1309, 592, 1500, [(.5, .7)], 52),
    'glasgow-highlands': ('glasgow-tower', 652, 40, 984, 295, 1300, [(.5, .87)], 52),
    'glasgow-west-end': ('glasgow-tower', 1572, 36, 1958, 295, 1400, [(.42, .86)], 52),
    'breckenridge-sheet': ('breckenridge-boreas-road', 0, 0, 2000, 666.6, 2000, [(.31, .786)], 60),
    'breckenridge-strip': ('breckenridge-boreas-road', 42, 135, 1958, 588, 4600, [(.1, .84), (.36, .8), (.62, .84), (.88, .84)], 76),
    'breckenridge-peak-9': ('breckenridge-boreas-road', 540, 250, 880, 505, 1400, [(.5, .82)], 52),
    'breckenridge-quandary': ('breckenridge-boreas-road', 150, 150, 490, 405, 1400, [(.68, .93)], 44),
    'breckenridge-town': ('breckenridge-boreas-road', 1040, 390, 1300, 585, 1400, [(.42, .42)], 52),
    'breckenridge-true': ('breckenridge-boreas-road', 440, 300, 1330, 480, 2000, [(.16, .82), (.72, .8)], 44),
    'acadia-strip': ('acadia-cranberry', 42, 160, 1958, 579, 4600, [(.1, .76), (.36, .76), (.62, .76), (.88, .76)], 76),
    'acadia-penobscot': ('acadia-cranberry', 800, 165, 1140, 420, 1400, [(.18, .14)], 44),
    'acadia-cadillac': ('acadia-cranberry', 1000, 200, 1340, 455, 1400, [(.5, .93)], 44),
    'acadia-bunker-ledge': ('acadia-cranberry', 1480, 292, 1680, 442, 1400, [(.3, .45)], 52),
    'acadia-sheet': ('acadia-cranberry', 0, 0, 2000, 666.6, 2000, [(.5, .74)], 60),
}
# the Etsy listing's close-ups, already marked
CLOSE = {'front-range-downtown': '2-downtown-and-mount-blue-sky', 'front-range-longs-peak': '3-longs-peak-and-the-flatirons', 'front-range-windows': '4-downtown-windows'}

only = sys.argv[2:]      # names of pictures to make; all of them if there are none
pages = {}
for name, (sheet, left, top, right, bottom, width, marks, size) in PICTURES.items():
    if only and name not in only: continue
    page = pages.setdefault(sheet, pymupdf.open(f'{KIT}/{PLACE[sheet]}/prints/print-ready/{sheet}.pdf'))[0]
    box = pymupdf.Rect(*(v * UNIT * 72 for v in (left, top, right, bottom)))
    zoom = width / box.width
    p = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), clip=box)
    im = Image.frombytes('RGB', (p.width, p.height), p.samples)
    if name == 'glasgow-north':  # the print's title sits in this sky, and would be cut in half as the drawing scrolls
        im.paste(im.getpixel((im.width // 2, 2)), (0, 0, round(im.width * .21), round(im.height * .19)))
    mask = Image.new('L', im.size, 0)
    for x, y in marks:
        ImageDraw.Draw(mask).text((im.width * x, im.height * y), 'Kelvin & Platte Press', fill=115, font=ImageFont.truetype(FACE, size), anchor='mm')
    im.paste((44, 63, 80) if name.startswith('acadia') else (245, 242, 232), (0, 0), mask)  # the sea is pale, so its mark is dark
    im.save(f'{OUT}/{name}.webp', quality=80, method=5)
    print(name, im.size)
for name, source in CLOSE.items():
    if only and name not in only: continue
    im = Image.open(f'{KIT}/denver/prints/etsy/{source}.jpg')
    im.resize((1400, 1050), Image.LANCZOS).save(f'{OUT}/{name}.webp', quality=80, method=5)
