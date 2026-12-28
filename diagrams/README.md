# Outback mechanical and interface diagrams

[Vehicle specification](../README.md) · [Engineering tables](../data/README.md) · [CAN payload maps](bits/README.md)

[Mechanical STEP models and drawing conventions](../cad/mechanical/README.md)

The electrical schematics show electrical relationships and functional groups. Line lengths and component positions are schematic. Use the linked tables to check equipment options and terminal designations.

## Drawing register

[Bookmarked print set (PDF)](outback-drawings.pdf) · [CAD layers and plotting](../cad/drawings/README.md)

| Sheet | Drawing | Editable source | Primary reference |
|---|---|---|---|
| OB-M-01 | [Wheel centers and nominal tire envelopes](../cad/mechanical/wheel-layout.svg) | [FreeCAD](../cad/mechanical/wheel-layout.FCStd) | [Geometry and mass](../systems/vehicle.md#geometry-and-mass) |
| OB-M-02 | [Body reference points in plan and elevation](../cad/mechanical/body-datums.svg) | [FreeCAD](../cad/mechanical/body-datums.FCStd) | [Body mount coordinates](../systems/body.md#body-mount-coordinates) |
| OB-M-03 | [TR580 low and overdrive chain paths](../cad/mechanical/tr580.svg) | [FreeCAD](../cad/mechanical/tr580.FCStd) | [Ratio accounting](../systems/driveline.md#ratio-accounting) |
| E-01 | [Network topology](network-topology.svg) | [DXF](../cad/drawings/network-topology.dxf) | [Gateway and network terminals](../hardware/networks.md) |
| E-02 | [EyeSight interfaces](eyesight-interfaces.svg) | [DXF](../cad/drawings/eyesight-interfaces.dxf) | [Rf21 and switch levels](../hardware/camera.md) |
| E-03 | [Power distribution](power.svg) | [DXF](../cad/drawings/power.dxf) | [Fuses and grounds](../hardware/power.md) |
| A-01 | [Factory audio](factory-audio.svg) | [DXF](../cad/drawings/factory-audio.dxf) | [Signal pairs and terminals](../hardware/audio.md) |
| A-02 | [Replacement amplifier](amplifier-replacement.svg) | [DXF](../cad/drawings/amplifier-replacement.dxf) | [Example channel allocation](../hardware/audio-integration.md) |
| A-03 | [Speaker locations](speaker-placement.svg) | [DXF](../cad/drawings/speaker-placement.dxf) | [Speaker specifications](../hardware/audio.md#mechanical-and-acoustic-reference) |
| A-04 | [R81 terminal schedule](r81.svg) | [DXF](../cad/drawings/r81.dxf) | [Output polarity](../hardware/audio.md#amplifier-outputs) |
| A-05 | [R82 terminal schedule](r82.svg) | [DXF](../cad/drawings/r82.dxf) | [Inputs and control](../hardware/audio.md#cockpit-to-amplifier) |
| C-01 | [Cruise transitions](cruise.svg) | [DXF](../cad/drawings/cruise.dxf) | [Observed state combinations](../can/cruise-states.md) |
| OB-AUD-01 | [Amplifier envelope](../cad/audison-af-m8-14-bit-envelope.svg) | [FreeCAD](../cad/audison-af-m8-14-bit-envelope.FCStd) | [STEP and clearance limits](../cad/README.md) |
| CAN | [Payload maps by network and ID](bits/README.md) | [DXF directory](../cad/drawings/bits/) | [Bit numbering and scaling](../can/README.md) |

## Audio

[![Factory audio signal paths including the telematics module](factory-audio.svg)](factory-audio.svg)

R81 and R82 show logical pin order. Verify the keyed face before locating a physical cavity. The [speaker map](speaker-placement.svg) identifies the left and right sides from the perspective of someone facing forward.

## Networks and controls

[![Selected network connections and gateway terminals](network-topology.svg)](network-topology.svg)
