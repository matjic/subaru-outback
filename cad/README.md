[Drawing register](../diagrams/README.md) · [Editable electrical and CAN drawings](drawings/README.md)

# CAD models

[Mechanical drawings, FreeCAD and STEP](mechanical/README.md)

## Amplifier clearance model

[Audison AF M8.14 bit envelope (STEP)](audison-af-m8-14-bit-envelope.step) represents the amplifier as a single rectangular solid for equipment packaging. The [manufacturer dimensions](https://audison.com/product/af-m8-14-bit/) define the overall size. No installation location is specified. Subaru warns against aftermarket amplifiers under the passenger seat. See [front seat restrictions](../hardware/fitment.md#front-seat-equipment).

[Editable FreeCAD model](audison-af-m8-14-bit-envelope.FCStd) · [Dimensioned A4 drawing](audison-af-m8-14-bit-envelope.svg)

![Third-angle projections and isometric view of the Audison housing](audison-af-m8-14-bit-envelope.svg)

The FreeCAD document contains one parametric box. Its Length, Width and Height properties follow the X, Y and Z axes. The STEP solid uses the same origin. The SVG uses visible edges from build123d projections of that solid. The orthographic views use 1:2 scale on A4 and the isometric inset uses 1:3. Use the labeled dimensions regardless of print scaling. Editing the FreeCAD model leaves the exported files unchanged.

| Model axis | Extent, mm | Reference |
|---|---:|---|
| X | 0 to 240 | Long side |
| Y | 0 to 156 | Short side |
| Z | 0 to 47 | Height above the base plane |

Import the STEP file in millimetres. The origin is a lower corner. Place the base plane at the proposed support height, including plate and standoff thickness.

The model omits mounting features and cable geometry. Reserve additional room for ventilation, connector insertion, wire bends and service access. Check floor ducts, occupant sensors and restraint wiring separately. Vehicle clearance remains unverified.

[Cabin packaging](../hardware/fitment.md#cabin-packaging) · [Audio integration](../hardware/audio-integration.md)
