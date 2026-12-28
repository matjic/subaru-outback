# CAN payload maps

[Vehicle reference](../../README.md) · [Receiver conventions](../../can/README.md) · [Network inventory](../../can/inventory.md) · [Code values](../../can/values.md)

Each map applies to the listed network and observation point. Select an ID for its bit layout or a report name for its signal definitions and interpretation limits.

The first row is the first payload byte. Columns follow bit 7 through bit 0 from left to right. Small numerals give the absolute bit position. Matching keys such as **F01** identify all the bits of a single signal, including fields that span bytes. Keys restart for each report. Diagonally marked cells have no assigned meaning here and may carry live data.

**SUM** marks the additive checksum byte on reports with inventory profile A. **CTR** marks the rolling counter. In 0x002, **?** marks the proposed integrity byte with an unresolved rule. For example, in [0x321](as-camera-0x321.svg), B0 holds SUM, bits 8–11 hold CTR and bit 12 is F01, the pre-collision braking off indication.

The key lists signedness and the multiplier applied after extraction. **BE** lists the high group first. Other fields start at the least significant bit of the listed range. A candidate interpretation can remain uncertain even when its bit position is known. See [signal basis](../../can/README.md#signal-notation) and [integrity profiles](../../can/README.md#integrity) for details.

## Advanced Safety camera side

| Payload map | Editable drawing | Field definitions |
|---|---|---|
| [0x121](as-camera-0x121.svg) | [DXF](../../cad/drawings/bits/as-camera-0x121.dxf) | [Assistance status](../../can/eyesight.md#0x121) |
| [0x122](as-camera-0x122.svg) | [DXF](../../cad/drawings/bits/as-camera-0x122.dxf) | [Lateral request report](../../can/eyesight.md#0x122) |
| [0x22A](as-camera-0x22A.svg) | [DXF](../../cad/drawings/bits/as-camera-0x22A.dxf) | [High beam assist](../../can/eyesight.md#0x22a) |
| [0x321](as-camera-0x321.svg) | [DXF](../../cad/drawings/bits/as-camera-0x321.dxf) | [Cruise display](../../can/eyesight.md#0x321) |
| [0x322](as-camera-0x322.svg) | [DXF](../../cad/drawings/bits/as-camera-0x322.dxf) | [Lane display and settings](../../can/eyesight.md#0x322) |
| [0x323](as-camera-0x323.svg) | [DXF](../../cad/drawings/bits/as-camera-0x323.dxf) | [Center warnings and settings](../../can/eyesight.md#0x323) |
| [0x325](as-camera-0x325.svg) | [DXF](../../cad/drawings/bits/as-camera-0x325.dxf) | [Sonar and reverse braking](../../can/eyesight.md#0x325) |

## Advanced Safety vehicle side

| Payload map | Editable drawing | Field definitions |
|---|---|---|
| [0x002](as-vehicle-0x002.svg) | [DXF](../../cad/drawings/bits/as-vehicle-0x002.dxf) | [Steering angle A](../../can/motion.md#0x002) |
| [0x040](as-vehicle-0x040.svg) | [DXF](../../cad/drawings/bits/as-vehicle-0x040.dxf) | [Engine and pedal demand](../../can/motion.md#0x040) |
| [0x048](as-vehicle-0x048.svg) | [DXF](../../cad/drawings/bits/as-vehicle-0x048.dxf) | [Range and shaft speed](../../can/motion.md#0x048) |
| [0x119](as-vehicle-0x119.svg) | [DXF](../../cad/drawings/bits/as-vehicle-0x119.dxf) | [Steering feedback A](../../can/motion.md#0x119) |
| [0x11A](as-vehicle-0x11A.svg) | [DXF](../../cad/drawings/bits/as-vehicle-0x11A.dxf) | [Fine steering angle](../../can/motion.md#0x11a) |
| [0x174](as-vehicle-0x174.svg) | [DXF](../../cad/drawings/bits/as-vehicle-0x174.dxf) | [Stop/start state](../../can/motion.md#0x174) |
| [0x228](as-vehicle-0x228.svg) | [DXF](../../cad/drawings/bits/as-vehicle-0x228.dxf) | [Adjacent and approaching traffic](../../can/body.md#0x228) |
| [0x390](as-vehicle-0x390.svg) | [DXF](../../cad/drawings/bits/as-vehicle-0x390.dxf) | [Instrument indicators](../../can/body.md#0x390) |
| [0x3AC](as-vehicle-0x3AC.svg) | [DXF](../../cad/drawings/bits/as-vehicle-0x3AC.dxf) | [Openings and lighting](../../can/body.md#0x3ac) |
| [0x68D](as-vehicle-0x68D.svg) | [DXF](../../cad/drawings/bits/as-vehicle-0x68D.dxf) | [Secondary units report](../../can/body.md#0x68d) |

## Power Unit 1

| Payload map | Editable drawing | Field definitions |
|---|---|---|
| [0x049](pu1-0x049.svg) | [DXF](../../cad/drawings/bits/pu1-0x049.dxf) | [CVT report](../../can/motion.md#0x049) |
| [0x118](pu1-0x118.svg) | [DXF](../../cad/drawings/bits/pu1-0x118.dxf) | [Steering feedback B](../../can/motion.md#0x118) |
| [0x138](pu1-0x138.svg) | [DXF](../../cad/drawings/bits/pu1-0x138.dxf) | [Angle and brake channels](../../can/motion.md#0x138) |
| [0x139](pu1-0x139.svg) | [DXF](../../cad/drawings/bits/pu1-0x139.dxf) | [Pedal and speed](../../can/motion.md#0x139) |
| [0x13A](pu1-0x13A.svg) | [DXF](../../cad/drawings/bits/pu1-0x13A.dxf) | [Individual wheel speeds](../../can/motion.md#0x13a) |
| [0x13B](pu1-0x13B.svg) | [DXF](../../cad/drawings/bits/pu1-0x13B.dxf) | [Acceleration](../../can/motion.md#0x13b) |
| [0x13C](pu1-0x13C.svg) | [DXF](../../cad/drawings/bits/pu1-0x13C.dxf) | [Brake indications](../../can/motion.md#0x13c) |
| [0x146](pu1-0x146.svg) | [DXF](../../cad/drawings/bits/pu1-0x146.dxf) | [Cruise switch report](../../can/cruise.md#0x146) |
| [0x220](pu1-0x220.svg) | [DXF](../../cad/drawings/bits/pu1-0x220.dxf) | [EyeSight brake status](../../can/cruise.md#0x220) |
| [0x221](pu1-0x221.svg) | [DXF](../../cad/drawings/bits/pu1-0x221.dxf) | [Following and switch data](../../can/cruise.md#0x221) |
| [0x222](pu1-0x222.svg) | [DXF](../../cad/drawings/bits/pu1-0x222.dxf) | [Cruise and hold feedback](../../can/cruise.md#0x222) |
| [0x240](pu1-0x240.svg) | [DXF](../../cad/drawings/bits/pu1-0x240.dxf) | [Cruise availability](../../can/cruise.md#0x240) |
| [0x241](pu1-0x241.svg) | [DXF](../../cad/drawings/bits/pu1-0x241.dxf) | [Cruise target and state](../../can/cruise.md#0x241) |
| [0x2D2](pu1-0x2D2.svg) | [DXF](../../cad/drawings/bits/pu1-0x2D2.dxf) | [Air conditioning](../../can/body.md#0x2d2) |
| [0x32B](pu1-0x32B.svg) | [DXF](../../cad/drawings/bits/pu1-0x32B.dxf) | [Parking brake and AVH candidates](../../can/cruise.md#0x32b) |
