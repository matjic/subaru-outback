"""Model inputs in mm. See systems/vehicle.md, body.md and driveline.md."""
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def table(name):
    with (ROOT / 'data' / (name + '.csv')).open(encoding='utf-8') as source:
        return list(csv.DictReader(source))


geometry = {r['Parameter']: r['Factory value'] for r in table('geometry')}
spec = {r['Measurement']: float(r['Value']) for r in table('mechanical')}


def mm(key):
    return float(geometry[key].removesuffix(' mm').replace(',', ''))


wheelbase = mm('Wheelbase')
front, rear = mm('Front track'), mm('Rear track')
width = 225
radius = 18 * 25.4 / 2 + width * 0.60
wheels = [(axle + side, x, sign * track / 2)
          for axle, x, track in [('Front', wheelbase, front), ('Rear', 0, rear)]
          for side, sign in [('Left', 1), ('Right', -1)]]

mounts = {}
body = (ROOT / 'systems/body.md').read_text(encoding='utf-8')
for row in body.split('## Body mount coordinates')[1].split('##')[0].splitlines():
    if row.startswith('| ') and row[2].isdigit():
        key, _, x, span, z = [s.strip() for s in row.split('|')[1:-1]]
        mounts[key] = tuple(int(s.replace(',', '').replace('−', '-')) for s in (x, span, z))
        assert spec[f'Point {key} L–R span'] == mounts[key][1]
assert len(mounts) == 8

spacing = spec['Pulley center spacing']
ratios = [spec['Pulley low'], spec['Pulley overdrive']]


def radii(ratio):
    """Solve an illustrative open chain with identical path length in both states."""
    lo, hi = 0, spacing / (1 + ratio)
    for _ in range(60):
        r = (lo + hi) / 2
        delta = r * (ratio - 1)
        length = (2 * math.sqrt(spacing**2 - delta**2) + math.pi * r * (1 + ratio)
                  + 2 * delta * math.asin(delta / spacing))
        if length < 600:  # illustration assumption, not a Subaru chain specification
            lo = r
        else:
            hi = r
    assert abs(length - 600) < 1e-6
    return r, r * ratio
