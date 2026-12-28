# Outback mechanical drawings

[Vehicle reference](../../README.md) · [Drawing register](../../diagrams/README.md)

| Sheet | A4 drawing | Editable solid model | Exchange file |
|---|---|---|---|
| OB-M-01 | [Wheel layout](wheel-layout.svg) | [FreeCAD](wheel-layout.FCStd) | [STEP](wheel-layout.step) |
| OB-M-02 | [Body reference points](body-datums.svg) | [FreeCAD](body-datums.FCStd) | [STEP](body-datums.step) |
| OB-M-03 | [TR580 pulley states](tr580.svg) | [FreeCAD](tr580.FCStd) | [STEP](tr580.step) |

All coordinates are in millimetres. Use the labeled values if the page has been resized. Each FreeCAD document contains independently editable primitives. The STEP and SVG files are snapshots.

## Wheel layout

[![Plan, left elevation and isometric view of the Limited tire envelopes](wheel-layout.svg)](wheel-layout.svg)

The [2022 Limited wheel centers](../../systems/vehicle.md#geometry-and-mass) define four cylinders with their axes along Y. The center of each cylinder lies halfway along its height. Its FreeCAD Placement starts at the negative-Y face, 112.5 mm from the center. The origin lies below the rear axle midpoint on the nominal road plane. Positive X is forward, Y left and Z up.

## Body reference points

[![Plan and elevation of eight pairs of body reference holes](body-datums.svg)](body-datums.svg)

The 16 sphere **centers** reproduce the [2020 Outback coordinates](../../systems/body.md#body-mount-coordinates). The 24 mm marker radius only makes each point visible. Hide either 79a or 79b when inspecting a particular CVT configuration. Point 75 sets the longitudinal origin and line A sets the height datum. The sources give no transformation to the wheel layout.

## TR580 pulley states

[![Low and overdrive pitch circles with a constant length chain path](tr580.svg)](tr580.svg)

The [TR580 reference](../../systems/driveline.md#ratio-accounting) supplies the ratios. The [transmission code](../../systems/identification.md#component-markings) specifies the 158 mm center distance. The discs show effective chain radii, with an arbitrary 8 mm thickness. Low and overdrive are laid out 200 mm apart in the model for comparison. The drawing repositions the rows and adds the chain line.

For each ratio, the solver sets secondary radius divided by primary radius equal to the pulley ratio. It then varies the primary radius until the two straight tangents and wrapped arcs total **600 mm**, an assumed length used only to illustrate the change. These radii cannot establish sheave dimensions or replacement chain length.

## Rebuild on macOS

From this directory, run the following commands with FreeCAD and build123d 0.15 installed. The scripts overwrite the matching exports and native models. Preserve any hand edits separately.

```sh
fc=/Applications/FreeCAD.app/Contents/Resources
PYTHONPATH="$fc/lib" "$fc/bin/python" models.py
~/venv/bin/python sheets.py
```

[Model inputs](dimensions.py) read the geometry and mechanical CSVs and the body point table. [FreeCAD generation](models.py) creates the primitives, exports STEP and reopens each native document. [Sheet generation](sheets.py) projects the STEP geometry with build123d. Review dimensions, text and leader positions after changing any inputs.
