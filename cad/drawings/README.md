# CAD drawing exchange

[Drawing register](../../diagrams/README.md) · [CAN drawing index](../../diagrams/bits/README.md) · [Mechanical model](../README.md)

The electrical, audio and CAN drawings use DXF model space in millimetres. Each editable drawing has a matching SVG with the same base name. Geometry comes from build123d. The SVG combines the exported edges with the text positions and labels from the DXF. The mechanical sheet uses projections of the amplifier envelope.

## Drawing conventions

| Layer | Content | Line weight |
|---|---|---|
| FRAME | Drawing border and title block | 0.50 mm |
| SYMBOL | Device outlines, terminals and symbols | 0.50 mm |
| WIRE | Circuit lines and state transitions | 0.35 mm |
| BUS | Network trunks or heavy field boundaries where used | 0.70 mm |
| RULE | Table rulings and construction detail | 0.18 mm |
| ANNOTATION | Editable text, including pin numbers | Arial and Arial Bold |

A location such as B3 refers to the lettered band at the left and numbered column across the top. The codes B0 through B7 inside a CAN grid refer to payload bytes. Select CAN drawings by both network observation point and hexadecimal ID.

Plot the 400 × 275 mm drawing area from the origin in landscape orientation. Center on A3 or fit to the printable area of another sheet. Use monochrome with layer line weights. If a viewer substitutes fonts or omits text, compare the [PDF](../../diagrams/outback-drawings.pdf) before relying on a terminal label.

**NTS** means not to scale. Terminal rectangles identify logical functions. Do not derive footprints, mating-face orientation, wire lengths or mounting holes from these drawings. The [dimensioned clearance model](../README.md) has separate scale and print conventions.
