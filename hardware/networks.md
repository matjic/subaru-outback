# CAN networks and gateway terminals

[Vehicle reference](../README.md) · U.S. 2022 Outback Limited · FB 2.5 L · CVT

The central gateway connects seven CAN networks. The diagnostic socket, stereo camera, instrument cluster and infotainment controller each expose a different subset. Keep **network and message identifier** together as the lookup key. An identifier alone does not uniquely specify its data across the vehicle.

## Central gateway

[![E-01. Central gateway CAN pairs and connected modules](../diagrams/network-topology.svg)](../diagrams/network-topology.svg)

The gateway uses the 40-position **i88** connector. Terminal numbers are decimal cavity IDs. The high column always precedes the low column here, even where the physical pin numbers decrease. The tables describe connectivity, independent of connector viewing direction.

| Network | Subaru label | i88 high | i88 low | Selected connected systems |
|---|---|---:|---:|---|
| Advanced Safety | H, A/S | 34 | 33 | Stereo camera, electric power steering, EyeSight Assist Monitor, optional parking and radar equipment |
| Power Unit 1 | P/U1, PU1 | 24 | 23 | Stereo camera, engine, transmission, vehicle dynamics, optional reverse automatic braking |
| Power Unit 2 | I, P/U2, PU2 | 7 | 8 | Engine and transmission |
| Chassis | G, C | 26 | 25 | Electric power steering, steering angle, vehicle dynamics, tire pressure monitoring, airbag controller |
| Body | B | 5 | 6 | Combination meter, climate, body electronics, lighting and comfort modules |
| Vehicle External Connection | J, E/C | 36 | 35 | Cockpit controller, optional telematics and remote start |
| E/C termination pair | J, E/C T | 12 | 13 | Same electrical network as i88 36 and 35 |
| Diagnostic | DIAG | 16 | 17 | Data link connector |

The E/C harness joins the high conductors at i88 pins 36 and 12 and the low conductors at pins 35 and 13. These are two connections to a single network. The gateway specification gives **120.8 Ω per listed pair for the individual module**. That value does not describe resistance across a complete, connected vehicle network.

| i88 terminal | Function | Vehicle circuit | Service reference |
|---|---|---|---|
| 1 | Battery supply | Fuse box 38 | 8–16 V |
| 2 | Accessory supply | Fuse box 9 | 8–16 V with ACC on |
| 19 | Ignition supply | Fuse box 5 | 8–16 V with ignition on |
| 18, 22 | Ground returns | GB1 | At most 1 Ω to chassis |

Supply values are service checks at the gateway. They do not establish available accessory current, transient ratings or design limits.

## Powertrain and driver assistance

Each row identifies two terminals on **one connector**. A controller with two rows has two network interfaces. The pairs are electrically separate. A controller's presence on two networks does not identify which messages it originates or forwards.

| Controller | Connector | Network | High pin | Low pin |
|---|---|---|---:|---:|
| EyeSight stereo camera | Rf21 | Advanced Safety | 1 | 2 |
| EyeSight stereo camera | Rf21 | PU1 | 10 | 9 |
| Engine control module, FB | B62 | PU1 | 3 | 14 |
| Engine control module, FB | B62 | PU2 | 4 | 15 |
| Transmission control module, FB | T21 | PU1 | 43 | 44 |
| Transmission control module, FB | T21 | PU2 | 9 | 10 |
| Vehicle dynamics control | B66 | PU1 | 5 | 19 |
| Vehicle dynamics control | B66 | Chassis | 11 | 25 |
| Electric power steering | B77 | Chassis | 6 | 5 |
| Electric power steering | B77 | Advanced Safety | 2 | 3 |
| Steering angle sensor | i151 | Chassis | 3 | 2 |
| Tire pressure monitoring, push-button start | L83 | Chassis | 2 | 1 |
| EyeSight Assist Monitor | i86 | Advanced Safety | 4 | 5 |
| Reverse automatic braking, if fitted | L81 | Advanced Safety | 2 | 1 |
| Reverse automatic braking, if fitted | L82 | PU1 | 3 | 2 |
| Left master radar, blind spot / rear cross-traffic system | L107 | Advanced Safety | 2 | 7 |
| Front view camera controller, if fitted | B79 | Advanced Safety | 20 | 40 |

The front view monitor and the EyeSight stereo camera are distinct devices. The FB controller pin assignments above do not apply to the turbocharged FA configuration.

## Reverse automatic braking controller

The [driver-side floor controller](fitment.md#front-seat-equipment) connects to Advanced Safety on L81 and PU1 on L82. The rear bumper sensors have individual communication lines and shared supply and return. Connector positions refer to the U.S. Outback with RAB.

| L81 cavity | Function | Endpoint |
|---|---|---|
| 3 | Controller ground | GB4 |
| 14 | Ignition supply | Cabin fuse 16, FB-26 |
| 4 | Right corner sonar | L111 pin 2 |
| 5 | Right inner sonar | L113 pin 2 |
| 6 | Left inner sonar | L114 pin 2 |
| 7 | Left corner sonar | L112 pin 2 |
| 9 | Sonar return | Pin 1 on each sensor |
| 22 | Sonar supply | Pin 3 on each sensor |

Source — G2610BE revision 037, Reverse Automatic Braking Diagnostics, terminal table ADA11264 and individual sensor circuit checks, and wiring diagram WI-84624.

## Cabin, displays and diagnostic socket

| Endpoint | Connector | Network | High pin | Low pin |
|---|---|---|---:|---:|
| Data link connector | i221 | Diagnostic | 6 | 14 |
| Cockpit control module | i101 | E/C | 30 | 31 |
| Telematics data communication module, if fitted | i105 | E/C | 17 | 7 |
| Remote-start option connector | i109 | E/C | 9 | 3 |
| Combination meter | i97 | Body | 6 | 7 |
| Climate controller | i107 | Body | 2 | 3 |
| Body integrated unit | B73 | Body | 17 | 19 |
| Front relay controller | B68 | Body | 8 | 9 |
| Automatic headlight leveling, if fitted | B78 | Body | 15 | 16 |
| Driver monitoring, if fitted | i87 | Body | 3 | 4 |
| Power liftgate, if fitted | L84 | Body | 10 | 2 |
| Seat memory, if fitted | St42 | Body | 16 | 15 |
| Left mirror, with seat memory | Df22 | Body | 3 | 4 |
| Right mirror, with seat memory | Df24 | Body | 3 | 4 |

The cockpit's E/C pair is separate from its local amplifier communication pair. The combination meter and cockpit also share dedicated serial and display links. A displayed value can arrive over those links without appearing on either CAN pair at Rf21.

## Interface boundaries

| Observation point | Direct network coverage | What remains undetermined |
|---|---|---|
| Rf21 | Advanced Safety and PU1 | Body, chassis, E/C and PU2 traffic beyond what other modules relay |
| i221 | Diagnostic | The set of messages available on any other segment |
| i97 pins 6 and 7 | Body | Content of the separate meter serial and video links |
| i101 pins 30 and 31 | E/C | Protocols of the amplifier and display links |

Advanced Safety and PU1 support the [documented receiver configuration](../can/README.md). Traffic period and wire bit rate are different quantities. The gateway terminal specifications cited here establish neither per-bus bit timing nor an identifier forwarding matrix. Connector population depends on installed options. A terminal with no listed function here should not be treated as available for use.

## Documentation

[Subaru Technical Information System](https://techinfo.subaru.com/) · 2022 Legacy/Outback service publication G2610BE, revision 037.

| Subject | Reference |
|---|---|
| Network membership and option branches | LAN System Diagnostics, CAN bus check, LAN13737 and the power unit / Advanced Safety network view |
| i88 assignments and module resistance | Central Gateway Diagnostics, Control Module I/O Signal, LAN13629 and associated tables |
| Harness continuity and connector polarity | Wiring System, CAN Communication System, sheets a–i. FB engine and transmission endpoints are on WI-84452. E/C is on WI-89164. |
