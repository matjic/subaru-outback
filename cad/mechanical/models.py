"""Run with FreeCAD's Python. Generate native parametric primitives and STEP."""
import FreeCAD as App
import Part
from tempfile import TemporaryDirectory
from dimensions import HERE, wheels, width, radius, mounts, radii, ratios, spacing

V = App.Vector


def primitive(name, center, r, depth=None, axis=(0, 0, 1)):
    kind = 'Part::Cylinder' if depth else 'Part::Sphere'
    obj = App.ActiveDocument.addObject(kind, name)
    obj.Radius = r
    base = V(*center)
    if depth:
        obj.Height = depth
        base -= V(*axis) * (depth / 2)
    obj.Placement = App.Placement(base, App.Rotation(V(0, 0, 1), V(*axis)))


def save(name):
    doc = App.ActiveDocument
    doc.recompute()
    assert all(o.Shape.isValid() for o in doc.Objects)
    with TemporaryDirectory(dir=HERE) as folder:
        path = HERE / folder / (name + '.FCStd')
        doc.saveAs(str(path))
        path.replace(HERE / path.name)
    Part.export(doc.Objects, str(HERE / (name + '.step')))
    count = len(doc.Objects)
    App.closeDocument(doc.Name)
    check = App.openDocument(str(HERE / (name + '.FCStd')))
    assert len(check.Objects) == count and all(o.Shape.isValid() for o in check.Objects)
    App.closeDocument(check.Name)


App.newDocument('WheelLayout')
for name, x, y in wheels:
    primitive(name, (x, y, radius), radius, width, (0, 1, 0))
save('wheel-layout')

App.newDocument('BodyDatums')
for key, (x, span, z) in mounts.items():
    for side, sign in [('L', 1), ('R', -1)]:
        primitive('Point' + key + side, (x, sign * span / 2, z), 24)
save('body-datums')

App.newDocument('PulleyStates')
for i, ratio in enumerate(ratios):
    for j, r in enumerate(radii(ratio)):
        label = ('Low', 'Overdrive')[i] + ('Primary', 'Secondary')[j]
        primitive(label, (j * spacing, -i * 200, 0), r, 8)
save('tr580')
