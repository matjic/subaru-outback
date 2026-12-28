"""Use build123d 0.15 to project the three STEP assemblies onto A4."""
from html import escape
from build123d import import_step
from dimensions import HERE, wheelbase, front, rear, wheels, mounts, ratios, radii, spacing

ink, blue, grey = '#152f42', '#006f80', '#526a78'


def text(x, y, label, size=3.3, anchor='start', bold=False, color=ink, angle=0):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
               f'font-weight="{700 if bold else 400}" fill="{color}" '
               f'transform="rotate({angle} {x} {y})">{escape(str(label))}</text>')


def line(x, y, a, b, color=ink, weight=.3, dash='none'):
    svg.append(f'<path d="M{x:g} {y:g} L{a:g} {b:g}" fill="none" stroke="{color}" '
               f'stroke-width="{weight}" stroke-dasharray="{dash}"/>')


def cross(x, y, r=2.6):
    line(x-r, y, x+r, y, blue, .23)
    line(x, y-r, x, y+r, blue, .23)


def dimension(x, y, end, label, vertical=False):
    svg.append(f'<g transform="translate({x} {y}) rotate({90 if vertical else 0})">')
    d = end - (y if vertical else x)
    line(0, 0, d, 0, blue)
    for u, sign in [(0, 1), (d, -1)]:
        line(u, -1.8, u, 1.8, blue)
        svg.append(f'<path fill="{blue}" d="M{u} 0 l{3*sign} -.65 v1.3 Z"/>')
    text(d/2, -2, label, 3.5, 'middle', True, blue)
    svg.append('</g>')


def project(model, x, y, scale, eye=(0, 0, 1), up=(0, 1, 0), reverse=False):
    visible, _ = model.drawing_view(eye, up, (0, 0, 0))
    for edge in visible:
        pts = edge.positions(deflection=.015 * scale)
        coords = ' '.join(f'{x + (-p.X if reverse else p.X)/scale:.3f},'
                          f'{y + (p.Y if reverse else -p.Y)/scale:.3f}' for p in pts)
        svg.append(f'<polyline points="{coords}" stroke="{ink}" stroke-width=".48" fill="none"/>')


def start(name, number, title, subtitle, scale, source, note, count):
    global svg
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" '
           'viewBox="0 0 297 210">', f'<title>{title}</title><desc>{subtitle}</desc>',
           '<rect width="297" height="210" fill="white"/>',
           '<g font-family="Arial, Helvetica, sans-serif">',
           f'<rect x="6" y="6" width="285" height="198" fill="none" stroke="{ink}" stroke-width=".45"/>']
    text(12, 16, title, 5.8, bold=True)
    text(12, 23, subtitle, 3.4, color=grey)
    text(285, 16, 'OB-M-0' + str(number), 5, 'end', True, blue)
    text(285, 23, 'OUTBACK   /   BT   •   U5', 3.3, 'end', True)
    for y in (27, 181):
        line(6, y, 291, y)
    line(203, 27, 203, 204)
    text(12, 190, source, 3.3, bold=True)
    text(12, 198, note)
    text(209, 190, 'MECHANICAL REFERENCE', 3.4, bold=True)
    text(209, 198, 'A4    /    mm    /    ' + scale, 3.3, color=blue)
    model = import_step(HERE / (name + '.step'))
    assert len(model.solids()) == count and model.is_valid
    return model


def save(name):
    (HERE / (name + '.svg')).write_text('\n'.join(svg + ['</g></svg>\n']), encoding='utf-8')


def block(y, title, *lines):
    text(209, y, title, 3.55, bold=True, color=blue)
    line(209, y+2.5, 285, y+2.5, grey, .18)
    for i, s in enumerate(lines):
        text(209, y+9+i*5.5, s)


model = start('wheel-layout', 1, 'Wheel centers and nominal tire envelopes',
              '2022 Limited 2.5 L   /   225/60 R18   /   Front faces left in both views', '1:20',
              'U2610BE  1-3   /   2022 U.S. Outback specifications, p. 2',
              'Unloaded geometry. The cylinders omit tread, deflection, steering sweep and suspension movement.', 4)
a, b = 105-wheelbase/40, 105+wheelbase/40
project(model, b, 76, 20, reverse=True)
project(model, b, 167, 20, (0, 1, 0), (0, 0, 1))
for left, right in [(12, 61), (149, 197)]:
    line(left, 76, right, 76, grey, .2, '6 1 1 1')
for x, track, dx in [(a, front, 11), (b, rear, 196)]:
    line(x, 52, x, 103, grey, .2, '6 1 1 1')
    for sign in [-1, 1]:
        y = 76 + sign*track/40
        line(x, y, dx, y, grey, .2)
        cross(x, y)
    dimension(dx, 76-track/40, 76+track/40, f'{track:g}', True)
    cross(x, 148.82, 5)
dimension(a, 45, b, f'{wheelbase:g} wheelbase')
for name, x, y in wheels:
    text(b-x/20, 76+y/20+(14 if y < 0 else -9), name[0]+('L' if y > 0 else 'R'), 3.4, 'middle', True)
text(105, 54, 'PLAN   /   RH above centerline', 3.4, 'middle', True)
project(model, 118.9, 71, 70, (1, 1, 1), (0, 0, 1))
text(105, 101, 'ISOMETRIC   /   1:70', 3, 'middle', True)
text(105, 112, '←   +X forward       +Y left   ↓', 3.4, 'middle', color=blue)
line(13, 167, 191, 167, grey)
dimension(194, 130.64, 167, 'Ø727.2', True)
text(105, 150, 'LEFT ELEVATION', 3.4, 'middle', True)
text(105, 174, 'Nominal ground plane   /   z = 0', 3.3, 'middle')
block(37, 'WHEEL CENTERS   /   x, y', 'FL       2745,   +785', 'FR       2745,   −785',
      'RL             0,   +797.5', 'RR             0,   −797.5', 'All centers at z = 363.6.')
block(81, 'TIRE GEOMETRY', 'Section width     225', 'Sidewall     225 × 0.60 = 135',
      'Bead seat     18 × 25.4 = 457.2', 'Diameter     457.2 + 270 = 727.2')
block(121, 'MODEL ORIGIN', 'The origin is on the ground under', 'the rear axle midpoint. The rear',
      'track extends 12.5 farther per side.', '', 'Body hole coordinates use a', 'separate origin on sheet M-02.')
save('wheel-layout')

model = start('body-datums', 2, 'Suspension and crossmember reference points',
              '2020 Outback body baseline   /   Profile C   /   Front faces left', '1:20',
              'L2570BE v3   /   BS-58–59   /   BRM00759   /   Derived longitudinal coordinates',
              'Markers identify hole centers only. Confirm the applicable body drawing before fabrication.', 16)
project(model, 32, 76, 20, reverse=True)
project(model, 32, 163, 20, (0, 1, 0), (0, 0, 1))
line(12, 76, 198, 76, grey, .2, '6 1 1 1')
line(12, 163, 198, 163, grey)
text(12, 35, 'PLAN    /    RH', 3.3, bold=True)
text(12, 117, 'LH', 3.3, bold=True)
text(75, 126, 'LEFT ELEVATION    /    L and R coincide', 3.3, bold=True)
text(105, 174, 'Line A   /   sill flange bend   /   z = 0', 3.3, 'middle')
text(209, 37, 'BODY COORDINATES', 3.55, bold=True, color=blue)
for x, label in zip([216, 240, 263, 284], ['ID', 'x', 'Span', 'z']):
    text(x, 46, label, 3.4, 'end', True)
for i, (key, (x, span, z)) in enumerate(mounts.items()):
    u, v, w = 32-x/20, span/40, 163-z/20
    line(u, 76-v, u, 76+v, grey, .18, '2 1')
    for y in [76-v, 76+v, w]:
        cross(u, y, 2)
    tx, ty = [(18, 49), (37, 65), (42, 41), (58, 53), (81, 53),
              (151, 40), (171, 40), (192, 44)][i]
    for yy, dy in [(76-v, ty), (w, w-6 if key == '10' else w-10 if key != '75' else w+7)]:
        line(u, yy, tx, dy+(-2 if dy>yy else 1), blue, .22)
        text(tx, dy+(-3 if dy<yy else 2), key, 3.25, 'middle', True, blue)
    line(209, 48+i*7, 285, 48+i*7, grey, .14)
    for col, label in zip([216, 240, 263, 284], [key, x, span, z]):
        text(col, 53+i*7, label, 3.25, 'end', col == 216)
block(111, 'LOCAL FRAME', 'x = 0 at point 75. Forward is positive.', 'Left y = span / 2. Right y = −span / 2.',
      'Height z increases above line A.')
block(142, 'ALTERNATE CVT MOUNTS', '79a    CFT-CVT      79b    HT-CVT', 'Choose the matching drawing.',
      'The two stations differ by 110.')
dimension(32+49/20, 114, 32+2876/20, '2827   /   10 to 57, projected along x')
save('body-datums')

model = start('tr580', 3, 'TR580 pulley ratios and chain path',
              'FB25   /   Forward drive   /   Two operating states of one pulley pair', '1:2 center spacing',
              'U2610BE  1-6   /   U2570BE  4-4   /   TR580 design baseline',
              'Only center spacing is dimensional. The two rows represent separate states. Disc thickness is symbolic.', 4)
for i, ratio in enumerate(ratios):
    y = 64 + 80*i
    a, b = radii(ratio)
    x1, x2 = 65, 65+spacing/2
    s = (a-b)/spacing
    for sign in [-1, 1]:
        t = sign*(1-s*s)**.5
        line(x1+a*s/2, y+a*t/2, x2+b*s/2, y+b*t/2, blue, .7)
    line(21, y, 188, y, grey, .18, '5 1 1 1')
    for x, r, label in [(x1, a, 'P'), (x2, b, 'S')]:
        cross(x, y)
        text(x, y-4, label, 3.7, 'middle', True)
    text(12, y-29, ['LOW', 'OVERDRIVE'][i], 3.5, bold=True, color=blue)
    text([22, 172][i], y+25, f'{ratio:.3f}', 4, bold=True)
    for solid in model.solids():
        if abs(solid.center().Y + 200*i) < .01:
            project(solid, x1, y-100*i, 2)
    # Wrap the outside arcs between the two external tangents.
    for center, r, sweep in [(x1, a/2, 0), (x2, b/2, 1)]:
        large = int(s > 0) if not sweep else int(s < 0)
        svg.append(f'<path d="M{center+r*s} {y-r*t} a{r} {r} 0 {large} {sweep} 0 {2*r*t}" '
                   f'fill="none" stroke="{blue}" stroke-width=".7"/>')
dimension(65, 104, 144, '158   /   centers')
block(37, 'P   PRIMARY     /     S   SECONDARY', 'The chain runs at the same linear', 'speed on both pitch circles.',
      'P rpm / S rpm = S radius / P radius.', 'A larger primary radius raises', 'secondary speed at fixed input rpm.')
block(82, 'FORWARD RATIOS', 'Pulley pair × reduction (1.405)', 'Low                         4.066',
      'Overdrive                0.503', 'The 3.900 final drive follows.', 'Manual step 8 uses 0.559.')
block(128, 'ILLUSTRATIVE GEOMETRY', 'Both states use an assumed 600 mm', 'path. Teal traces the chain pitch line.',
      'Pitch radii follow the published ratios.', 'Actual chain length and sheave', 'diameters are unspecified here.')
save('tr580')
