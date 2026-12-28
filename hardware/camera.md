# EyeSight stereo camera and steering-wheel inputs

[Vehicle reference](../README.md) · [Connector index](../README.md#connector-index) · [CAN reference](../can/README.md)

[EyeSight interface diagram](../diagrams/eyesight-interfaces.svg) · [Switch voltages](../data/cruise-inputs.csv)

| Interface | Scope |
|---|---|
| Vehicle | U.S. 2022 Outback Limited 2.5 with EyeSight |
| Camera | Roof harness connector Rf21, 16 positions, two rows of eight |
| Pin convention | Terminal numbers identify cavities. The camera receptacle and harness views in the service references use different orientations. Confirm the connector ID, mating face and key before interpreting a row. |
| Electrical scope | Factory service ranges for an intact system. These values do not specify available accessory power, input loading, transient protection or permitted drive voltages. |

## Camera network pairs

[![E-02. Rf21 camera wiring, steering wheel inputs and voltage bands](../diagrams/eyesight-interfaces.svg)](../diagrams/eyesight-interfaces.svg)

| Network | Rf21 high | Rf21 low | Matching cavities at Rf2 / i52, high and low | Central gateway i88, high and low |
|---|---|---|---|---|
| Advanced Safety CAN | 1, green | 2, brown | 17, 18 | 34, 33 |
| Power Unit 1 CAN (PU1) | 10, red | 9, blue | 7, 8 | 24, 23 |

| Relationship | Interface consequence |
|---|---|
| Pair order | The lower-numbered camera terminal is high on Advanced Safety and low on PU1. Wire colors in the table apply at Rf21 only. Colors change across harness junctions. |
| Network separation | Rf21 exposes two distinct differential pairs. A receiver must retain the network as well as the CAN identifier. |
| Resistance reference | The service criterion is at least 1 kΩ from each CAN conductor to chassis ground. This gives no value for differential termination across the pair. |
| Other nodes | Advanced Safety includes the steering controller and EyeSight assist monitor. PU1 includes the powertrain and vehicle dynamics controllers. Network membership alone does not identify the transmitter of a frame. |
| Gateway boundary | The combination meter connects to Body CAN. The cockpit control module connects to External Connection CAN. Neither network has a dedicated pair at Rf21. |

## Supply and return circuits

| Rf21 | Camera-side wire | Circuit | Intermediate connection | Electrical reference |
|---|---|---|---|---|
| 8 | Sky blue | Battery feed | Rf1 / i51 terminal 25, cabin fuse 22 | 9–16 V to chassis with ignition off or on |
| 6 | White | Ignition feed | Rf2 / i52 terminal 6, cabin fuse 11 | Below 1 V off, 9–16 V on, relative to chassis |
| 7 | Black | Camera ground | Rf2 / i52 terminal 19, junction i232, ground GB2 | Below 1 Ω to chassis |
| 15 | Beige | Steering switch return | Rf1 / i51 terminal 22 | Below 1 Ω to chassis. Common reference for both switch channels. |
| 3–5, 11–13 | — | No assignment shown for this configuration | — | No accessory function established |

## Steering switch connections

| Circuit | Rf21 at camera | Roof to instrument harness Rf1 / i51 | Fixed side of roll connector i95 | Wheel side Sg21 | Wheel controls |
|---|---|---|---|---|---|
| Input 1 | 14, yellow with black stripe | 20 | 12, blue | 4, white | Cruise Main and Lane Centering |
| Input 2 | 16, gray | 21 | 11, yellow | 3, green | Resume, Set and following distance |
| Common return | 15, beige | 22 | 4, gray | 9, gray | Both input groups |

## Passive switch voltages

| Voltage relative to Rf21 terminal 15 | Input 1 at terminal 14 | Input 2 at terminal 16 |
|---|---|---|
| 3.6–4.5 V | No button on this channel | No button on this channel |
| 2.6–3.5 V | Unassigned | RES/+ |
| 1.6–2.5 V | Lane Centering | Increase following distance |
| 0.6–1.5 V | Unassigned | SET/− |
| 0.0–0.5 V | Cruise Main | Decrease following distance |

| Interpretation | Limit |
|---|---|
| Single-button state | The channel without a pressed button remains in its idle band. Simultaneous presses and gaps between bands have no defined interpretation here. |
| Physical input versus vehicle report | The camera receives analog switch levels. PU1 frame 0x146 reports Main, Set and Resume states. A lane readiness change in Advanced Safety frame 0x322 does not identify a physical Lane Centering press. |
| Switch reference | The media controls use separate circuits. The camera switch return and the audio switch return have different terminal designations. |

## Source index

| [Subaru Technical Information System](https://techinfo.subaru.com/) · G2610BE, revision 037 | Locator |
|---|---|
| EyeSight diagnostics | Control module I/O, ADA11254 and continuation. Network overview ADA11242. |
| Wiring system, EyeSight | WI-89185, stereo camera and satellite switches |
| Wiring system, CAN communication | WI-89744 and WI-84453, camera and central gateway branches |
