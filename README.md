# 2022 Subaru Outback mechanical, electrical and CAN reference

Independent technical reference for the **U.S. Outback Limited 2.5 L CVT** with EyeSight, Denso CP1 HIGH navigation, Harman Kardon audio and telematics. Connector assignments use the non-Wilderness configuration. Optional equipment and variant differences are called out where known.

**[Mechanical systems](#mechanical-systems)** · **[CAN message index](can/inventory.md)** · **[Connector index](#connector-index)** · **[Signal values](can/values.md)** · **[Sources and applicability](sources.md)**

[Excel workbook](data/outback-2022.xlsx) · [CSV tables](data/README.md) · [Drawing register](diagrams/README.md) · [Print set](diagrams/outback-drawings.pdf) · [CAN bit maps](diagrams/bits/README.md) · [FreeCAD and STEP](cad/README.md)

## Mechanical systems

| System | Reference | Related data |
|---|---|---|
| Vehicle identification | [VIN, model code, engine and CVT markings](systems/identification.md) | [Model-year changes and publication numbers](sources.md#mechanical-publications) |
| FB25 engine | [Rotating assembly, valve timing, lubrication, cooling and fuel delivery](systems/engine.md) | [Engine speed and pedal](can/motion.md#0x040) |
| TR580 and AWD | [Converter, chain drive, transfer clutch and differentials](systems/driveline.md) | [Manual ratios](systems/vehicle.md#manual-mode-speed-ratios) · [Rear differential marks](systems/identification.md#rear-differential-identification) |
| Suspension and steering | [Axle geometry, steering gear, hubs and wheels](systems/suspension.md) | [Wheel coordinates and tire calculations](systems/vehicle.md#geometry-and-mass) |
| Brakes | [Rotors, calipers, hydraulics, stability control and parking brake](systems/brakes.md) | [Brake and hold signals](can/relationships.md#brake-and-hold) |
| Body structure | [Panel materials, body datums and openings](systems/body.md) | [Cargo dimensions](systems/vehicle.md#cargo-installation-envelope) · [Installation clearances](hardware/fitment.md) |

[Mechanical specifications by component and source year](data/mechanical.csv) · [Vehicle dimensions and mass](systems/vehicle.md) · [All engineering tables](data/README.md)

## Integration guides

| Task | Start here | Check against |
|---|---|---|
| Build a vehicle state reader | [Signal selection, units and validity](can/vehicle-state.md) | [Decoder tests](can/README.md#isolated-decoding-examples) · [Startup and receive gaps](can/inventory.md#receive-interval-tails) |
| Interpret driver inputs | [SET, RES, target memory and hold](can/cruise-states.md) | [Switch voltages](hardware/camera.md#passive-switch-voltages) · [Following range](can/relationships.md#following-range) |
| Configure a vehicle model | [Geometry, mass, steering and tires](systems/vehicle.md) | [Motion and signed feedback](can/motion.md) |
| Replace the factory amplifier | [Harness revisions, channel assignments and retained functions](hardware/audio-integration.md) | [Factory output terminals](hardware/audio.md#amplifier-outputs) · [Power distribution](hardware/power.md) |
| Select speakers and an enclosure | [Mounting and clearance checks](hardware/fitment.md) | [Speaker service ranges](hardware/audio.md#amplifier-outputs) · [Cargo dimensions](systems/vehicle.md#cargo-installation-envelope) |
| Integrate cabin accessories | [Fuses, sockets and ground locations](hardware/power.md) | [Climate sensors and seat heating](hardware/climate.md) · [Cockpit interfaces](hardware/cockpit.md) |

## Connector index

| Interface | Connector identifiers | Reference |
|---|---|---|
| Network gateway and diagnostic port | i88, i221 | [Vehicle networks, high/low pairs and module terminals](hardware/networks.md) |
| EyeSight stereo camera | Rf21, Rf1, Rf2, i51, i52 | [Power, CAN pairs and analog switch inputs](hardware/camera.md) |
| Steering-wheel controls | Sg21, i95 | [Cruise and lane buttons](hardware/camera.md#steering-switch-connections) · [Media, phone and voice](hardware/cockpit.md) |
| Cockpit electronics | i101, i102, i103 | [Power, network, camera and peripheral interfaces](hardware/cockpit.md) |
| Instrument cluster and center screen | i97, Ad16, Ad11, Ad12 | [Physical links](hardware/cockpit.md#display-and-instrument-cluster) · [Display data](systems/displays.md) |
| Amplifier and speakers | R81, R82 | [Input pairs, mute, output polarity and speaker resistance](hardware/audio.md) |
| Telematics and microphones | i105, i106, Ad18 | [Audio and emergency voice paths](hardware/audio.md#dcm-and-microphone-paths) |
| Console media port | i223, Ad51 | [USB and auxiliary audio](hardware/cockpit.md#instrument-panel-media-port) |
| Rear camera | Db37, B79 if fitted | [Camera variants](hardware/cockpit.md#rear-camera-variants) |

## CAN data

Look up the **network and arbitration ID** together in the [message inventory](can/inventory.md). The same ID can carry different data on different networks. Each decoded entry links to its field definitions. For unassigned IDs, the inventory gives the observed timing and network. See the [receive specification](can/README.md) for bit numbering, scaling and integrity checks.

| Data required | Primary report | Related references |
|---|---|---|
| Vehicle motion | [0x13A wheel speeds](can/motion.md#0x13a) | [0x139 pedal and speed](can/motion.md#0x139) |
| Steering angle and torque | [0x119 feedback](can/motion.md#0x119) | [0x11A fine angle](can/motion.md#0x11a) · [Startup exception](can/relationships.md#steering) |
| Gear and engine speed | [0x048 range](can/motion.md#0x048) | [0x040 engine and pedal](can/motion.md#0x040) |
| Cruise switches and state | [0x146 buttons](can/cruise.md#0x146) · [0x240 state](can/cruise.md#0x240) | [0x241 target](can/cruise.md#0x241) · [0x321 presentation](can/eyesight.md#0x321) |
| Brake and hold indications | [0x32B candidates](can/cruise.md#0x32b) | [AVH, electronic parking brake and cruise hold](can/relationships.md#brake-and-hold) |
| Lane and warning data | [0x322 lane state](can/eyesight.md#0x322) · [0x323 center display](can/eyesight.md#0x323) | [Event and preference codes](can/values.md) |
| Lighting, openings, climate and blind spots | [Body signals](can/body.md) | [Shared IDs](can/relationships.md#shared-identifiers) |
| Navigation speed limit | [Internal display path](systems/displays.md#posted-speed-limit) | No confirmed numerical limit on the camera networks |

## Compatibility

| Property | Specification |
|---|---|
| Platform | Sixth-generation Outback, model year 2022, U.S. market |
| Powertrain | Naturally aspirated FB 2.5 L, continuously variable transmission |
| Chassis | [Outback dimensions and mass definitions](systems/vehicle.md#geometry-and-mass). The related Legacy sedan has different geometry. |
| Camera networks | Advanced Safety and Power Unit 1 · [Receiver settings](can/README.md) |
| Center display | 11.6-inch CP1 HIGH with built-in navigation. [Software identification](systems/firmware.md) |
| Audio | [External amplifier](hardware/audio.md) with a separate local communication pair |
| Reference limits | Mechanical design, received signals and hardware integration data. Use current service information for repairs. No validated actuation protocol, firmware files or executable software. |

Pin numbers identify connector cavities, independent of viewing direction. Confirm the connector key, side and equipment variant before relying on a terminal assignment. A voltage listed for a service check does not establish safe accessory loading. Unverified CAN fields and timing statistics are unsuitable as sole inputs to safety decisions.

This is an independent reference. Subaru and the equipment manufacturers have not approved or certified it.
