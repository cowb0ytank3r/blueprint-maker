#!/usr/bin/env python3
"""Build the fictional example that ships with Blueprint Maker.

Writes:
  examples/sample-plot-plan.png    a made-up plot plan, drawn like a survey
  examples/example-project.json    a finished project traced over that plan

The plan is drawn at 1 pixel = 1 inch, so the project's scale is exactly 1.
Nothing here describes a real property.

Usage:  python3 tools/make_example.py      (needs Pillow: pip install pillow)
"""
import base64
import io
import json
import math
import os
from datetime import datetime, timezone

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, 'examples')
W, H = 1800, 1400           # pixels = inches
S = 2                       # draw at 2x, then shrink for smooth lines
NORTH = 345                 # north arrow, degrees clockwise from straight up
INK = (24, 24, 24)

LOT = [(180, 170), (1640, 150), (1700, 1180), (140, 1220)]

# Buildings in their own coordinates (inches): x runs along wall 1->2, y goes inside.
COTTAGE = dict(id='house', name='Cottage', t=6, site=(560, 430, 20),
               pts=[(0, 0), (384, 0), (384, 312), (168, 312), (168, 408), (0, 408)])
GARAGE = dict(id='garage', name='Garage', t=6, site=(1024.73, 556.58, 20),
              pts=[(0, 0), (288, 0), (288, 264), (0, 264)])


def place(b, p):
    x, y, r = b['site']
    a = math.radians(r)
    return (x + p[0] * math.cos(a) - p[1] * math.sin(a), y + p[0] * math.sin(a) + p[1] * math.cos(a))


def font(size):
    for name in ('/System/Library/Fonts/Supplemental/Arial Narrow.ttf',
                 '/System/Library/Fonts/Supplemental/Arial.ttf',
                 '/Library/Fonts/Arial.ttf',
                 '/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed.ttf',
                 '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
                 'C:/Windows/Fonts/arialn.ttf', 'C:/Windows/Fonts/arial.ttf'):
        if os.path.exists(name):
            return ImageFont.truetype(name, size * S)
    return ImageFont.load_default(size * S)


def sc(p):
    return (p[0] * S, p[1] * S)


def line(d, a, b, w=2, dash=None):
    a, b = sc(a), sc(b)
    if not dash:
        d.line([a, b], fill=INK, width=w * S)
        return
    L = math.dist(a, b)
    on, off = dash[0] * S, dash[1] * S
    t = 0
    while t < L:
        t1 = min(L, t + on)
        p = (a[0] + (b[0] - a[0]) * t / L, a[1] + (b[1] - a[1]) * t / L)
        q = (a[0] + (b[0] - a[0]) * t1 / L, a[1] + (b[1] - a[1]) * t1 / L)
        d.line([p, q], fill=INK, width=w * S)
        t = t1 + off


def text(img, xy, s, size, angle=0, anchor='mm'):
    """Text centered on xy, turned `angle` degrees clockwise."""
    f = font(size)
    box = f.getbbox(s)
    tw, th = box[2] - box[0] + 8 * S, box[3] - box[1] + 8 * S
    layer = Image.new('L', (tw, th), 0)
    ImageDraw.Draw(layer).text((tw / 2, th / 2), s, font=f, fill=255, anchor=anchor)
    layer = layer.rotate(-angle, resample=Image.BICUBIC, expand=True)
    ink = Image.new('RGB', layer.size, INK)
    x, y = sc(xy)
    img.paste(ink, (int(x - layer.width / 2), int(y - layer.height / 2)), layer)


def edge_label(img, a, b, s, size, off):
    """Label along segment a-b, pushed `off` px to its left (outside for a clockwise outline)."""
    ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    if ang > 90 or ang <= -90:
        ang += 180
    L = math.dist(a, b)
    nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L
    m = ((a[0] + b[0]) / 2 + nx * off, (a[1] + b[1]) / 2 + ny * off)
    text(img, m, s, size, ang)


def hatch(img, poly, gap=10):
    """Survey-style diagonal hatching inside a polygon."""
    layer = Image.new('L', img.size, 0)
    ld = ImageDraw.Draw(layer)
    for c in range(-H * S, (W + H) * S, gap * S):
        ld.line([(c, 0), (c + H * S, H * S)], fill=255, width=S)
    mask = Image.new('L', img.size, 0)
    ImageDraw.Draw(mask).polygon([sc(p) for p in poly], fill=255)
    from PIL import ImageChops
    layer = ImageChops.multiply(layer, mask)
    img.paste(Image.new('RGB', img.size, INK), (0, 0), layer)


def feet(px):
    return f"{px / 12:.2f}'"


def bearing(a, b):
    az = (math.degrees(math.atan2(b[0] - a[0], -(b[1] - a[1]))) - NORTH) % 360
    if az <= 90:
        ns, ew, q = 'N', 'E', az
    elif az <= 180:
        ns, ew, q = 'S', 'E', 180 - az
    elif az <= 270:
        ns, ew, q = 'S', 'W', az - 180
    else:
        ns, ew, q = 'N', 'W', 360 - az
    deg = int(q)
    mins = int(round((q - deg) * 60))
    if mins == 60:
        deg, mins = deg + 1, 0
    return f"{ns} {deg:02d}°{mins:02d}' {ew}"


def tree(d, c, r):
    n = 9
    for i in range(n):
        a0, a1 = 360 * i / n, 360 * (i + 1) / n
        mx = c[0] + r * 0.8 * math.cos(math.radians((a0 + a1) / 2))
        my = c[1] + r * 0.8 * math.sin(math.radians((a0 + a1) / 2))
        rr = r * 0.32
        d.arc([sc((mx - rr, my - rr)), sc((mx + rr, my + rr))], a0 - 40, a1 + 40, fill=INK, width=2 * S)
    d.ellipse([sc((c[0] - 3, c[1] - 3)), sc((c[0] + 3, c[1] + 3))], fill=INK)


def draw_plan():
    img = Image.new('RGB', (W * S, H * S), 'white')
    d = ImageDraw.Draw(img)

    # Road along the front of the lot.
    rt = [(0, 1268), (W, 1222)]
    rb = [(0, 1372), (W, 1326)]
    line(d, *rt, w=2)
    line(d, *rb, w=2)
    line(d, (0, 1320), (W, 1274), w=1, dash=(30, 22))
    text(img, (520, 1281), 'EXAMPLE ROAD', 20, math.degrees(math.atan2(-46, W)))

    # Lot lines with bearings and distances.
    for i, a in enumerate(LOT):
        b = LOT[(i + 1) % len(LOT)]
        line(d, a, b, w=3)
        edge_label(img, a, b, bearing(a, b) + '   ' + feet(math.dist(a, b)), 15, 22)
    for p in LOT:
        d.ellipse([sc((p[0] - 7, p[1] - 7)), sc((p[0] + 7, p[1] + 7))], outline=INK, width=2 * S)

    # Driveway from the garage door to the road, and a walk to the front steps.
    gdoor = place(GARAGE, (144, 264))
    u = (-math.sin(math.radians(20)), math.cos(math.radians(20)))
    side = (math.cos(math.radians(20)), math.sin(math.radians(20)))
    for s in (-1, 1):
        a = (gdoor[0] + side[0] * s * 120, gdoor[1] + side[1] * s * 120)
        line(d, a, (a[0] + u[0] * 380, a[1] + u[1] * 380), w=2)
    text(img, (gdoor[0] + u[0] * 190, gdoor[1] + u[1] * 190), 'GRAVEL DRIVE', 15, 110 - 180)
    step = place(COTTAGE, (300, 354))
    for s in (-1, 1):
        a = (step[0] + side[0] * s * 24, step[1] + side[1] * s * 24)
        line(d, a, (a[0] + u[0] * 360, a[1] + u[1] * 360), w=1)
    text(img, (step[0] + u[0] * 170 + side[0] * 60, step[1] + u[1] * 170 + side[1] * 60), 'WALK', 13, 110 - 180)

    # Buildings: outline, hatching, and their overall sizes.
    # The cottage's short front wall carries the stoop, so its length sits below it.
    for b, label, offs in ((COTTAGE, '1 STORY FRAME\nCOTTAGE', {2: 66}), (GARAGE, 'FRAME\nGARAGE', {})):
        P = [place(b, p) for p in b['pts']]
        hatch(img, P)
        for i, a in enumerate(P):
            c = P[(i + 1) % len(P)]
            line(d, a, c, w=3)
            L = math.dist(a, c)
            if L > 150:
                edge_label(img, a, c, f"{L / 12:.1f}'", 15, offs.get(i, 18))
        cx = sum(p[0] for p in P) / len(P)
        cy = sum(p[1] for p in P) / len(P)
        f = font(16)
        tw = max(f.getbbox(t)[2] for t in label.split('\n')) / S + 18
        box = [sc((cx - tw / 2, cy - 26)), sc((cx + tw / 2, cy + 26))]
        d.rectangle(box, fill='white')
        for k, t in enumerate(label.split('\n')):
            text(img, (cx, cy - 10 + k * 21), t, 16)
    stoop = [place(COTTAGE, p) for p in ((252, 312), (348, 312), (348, 354), (252, 354))]
    d.polygon([sc(p) for p in stoop], outline=INK, width=2 * S)
    text(img, place(COTTAGE, (300, 333)), 'STOOP', 11, 20)

    # Site features.
    for c, r in (((360, 300), 46), ((1460, 470), 58), ((1540, 820), 40), ((300, 980), 50)):
        tree(d, c, r)
    d.ellipse([sc((318, 478)), sc((342, 502))], outline=INK, width=2 * S)
    text(img, (330, 520), 'WELL', 12)
    sep = [(250, 640), (390, 640), (390, 720), (250, 720)]
    for i, a in enumerate(sep):
        line(d, a, sep[(i + 1) % 4], w=1, dash=(10, 8))
    text(img, (320, 680), 'SEPTIC', 13)
    line(d, (395, 680), (place(COTTAGE, (0, 300))[0], 680), w=1, dash=(10, 8))

    # North arrow.
    cx, cy = 1530, 300
    a = math.radians(NORTH)
    along = lambda k, s=0: (cx + math.sin(a) * k + math.cos(a) * s, cy - math.cos(a) * k + math.sin(a) * s)
    line(d, along(-70), along(30), w=2)
    d.polygon([sc(along(70)), sc(along(22, 16)), sc(along(30)), sc(along(22, -16))], fill=INK)
    text(img, (cx + math.sin(a) * 98, cy - math.cos(a) * 98), 'N', 22)

    # Scale bar: 30 feet.
    x0, y0 = 230, 1110
    for k in range(3):
        box = [sc((x0 + k * 120, y0 - 6)), sc((x0 + (k + 1) * 120, y0 + 6))]
        d.rectangle(box, outline=INK, width=2 * S, fill=INK if k % 2 == 0 else 'white')
    for k, lab in enumerate(('0', '10', '20', "30 FT")):
        text(img, (x0 + k * 120, y0 - 24), lab, 13)
    text(img, (x0 + 180, y0 + 26), 'SCALE  1 PX = 1 IN', 11)

    # Title and notes.
    text(img, (W / 2, 52), 'SAMPLE PLOT PLAN  ·  FICTIONAL  ·  NOT A REAL PROPERTY', 24)
    text(img, (W / 2, 92), 'LOT 7  ·  EXAMPLE SUBDIVISION  ·  MADE FOR THE BLUEPRINT MAKER EXAMPLE', 14)
    area = abs(sum(LOT[i][0] * LOT[(i + 1) % 4][1] - LOT[(i + 1) % 4][0] * LOT[i][1] for i in range(4))) / 2 / 144
    text(img, (1420, 1040), f'AREA = {area:,.0f} SQ FT', 15)

    return img.resize((W, H), Image.LANCZOS).convert('L')


def project(png_bytes):
    n = [0]

    def nid():
        n[0] += 1
        return f'e{n[0]}'

    def wall(x1, y1, x2, y2):
        return dict(id=nid(), type='wall', x1=x1, y1=y1, x2=x2, y2=y2, t=4.5)

    def door(x, y, rot, w, kind='single', t=6):
        return dict(id=nid(), type='door', kind=kind, w=w, x=x, y=y, rot=rot, t=t, hinge=False, swing=False)

    def win(x, y, rot, w):
        return dict(id=nid(), type='window', w=w, x=x, y=y, rot=rot, t=6)

    sizes = dict(bed=(60, 80), toilet=(20, 28), vanity=(30, 21), tub=(60, 30), fridge=(36, 30), counter=(96, 25),
                 ksink=(33, 22), dw=(24, 24), range=(30, 26), table=(60, 36), sofa=(84, 36), panel=(14, 4),
                 waterheater=(22, 22), steps=(96, 42), car=(74, 190), bench=(72, 30))

    def fix(kind, x, y, rot=0):
        w, h = sizes[kind]
        return dict(id=nid(), type='fix', kind=kind, x=x, y=y, rot=rot, w=w, h=h)

    def label(s, x, y, size=8):
        return dict(id=nid(), type='text', text=s, x=x, y=y, size=size, rot=0)

    cottage_items = [
        wall(240, 6, 240, 306), wall(6, 156, 240, 156), wall(150, 6, 150, 156),
        door(300, 309, 180, 36), door(381, 50, 90, 32), door(100, 156, 180, 30, t=4.5), door(195, 156, 180, 28, t=4.5),
        door(240, 230, 90, 48, 'opening', 4.5),
        win(78, 3, 0, 36), win(196, 3, 0, 24), win(330, 3, 0, 36), win(381, 150, 90, 36), win(381, 250, 90, 36),
        win(3, 80, 270, 36), win(3, 240, 270, 36), win(3, 360, 270, 36), win(84, 405, 180, 48),
        fix('bed', 78, 46), fix('toilet', 226, 20), fix('vanity', 168, 16.5), fix('tub', 182.25, 138.75),
        fix('fridge', 260.25, 21), fix('counter', 326.25, 18.5), fix('ksink', 330, 17.5), fix('dw', 294, 18),
        fix('range', 255.25, 110, 90), fix('table', 315, 230), fix('sofa', 84, 384, 180), fix('panel', 8, 200, 90),
        fix('waterheater', 17, 169.25), fix('steps', 300, 333),
        label('BEDROOM', 78, 110), label('BATH', 196, 80), label('KITCHEN', 318, 75), label('LIVING', 318, 175),
        label('FAMILY', 120, 235), label('DEN', 84, 345),
        dict(id=nid(), type='dim', x1=242.25, y1=288, x2=378, y2=288, off=0),
    ]
    garage_items = [
        door(144, 261, 180, 192, 'overhead'), door(3, 60, 270, 32), win(285, 132, 90, 36),
        fix('car', 100, 134), fix('bench', 220, 21), label('GARAGE', 210, 150, 10),
    ]

    def bld(b, items):
        x, y, r = b['site']
        return dict(id=b['id'], name=b['name'], t=b['t'], pts=[dict(x=p[0], y=p[1]) for p in b['pts']],
                    site=dict(x=x, y=y, rot=r), items=items)

    doc = dict(app='blueprint-maker', v=2, name='Example cottage', units='imperial', north=NORTH,
               plan=dict(id='img_sample', name='sample-plot-plan.png', w=W, h=H, scale=1, x=0, y=0, rot=0, calibrated=True),
               refs=[], buildings=[bld(COTTAGE, cottage_items), bld(GARAGE, garage_items)])
    data = 'data:image/png;base64,' + base64.b64encode(png_bytes).decode('ascii')
    return dict(app='blueprint-maker', v=2, saved=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
                doc=doc, view=dict(sheet='site', mode='drawn'), images={'img_sample': data})


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    img = draw_plan()
    buf = io.BytesIO()
    img.save(buf, 'PNG', optimize=True)
    png = buf.getvalue()
    with open(os.path.join(OUT_DIR, 'sample-plot-plan.png'), 'wb') as f:
        f.write(png)
    with open(os.path.join(OUT_DIR, 'example-project.json'), 'w') as f:
        json.dump(project(png), f, separators=(',', ':'))
    print(f'wrote examples/sample-plot-plan.png ({len(png) // 1024} KB) and examples/example-project.json')


if __name__ == '__main__':
    main()
