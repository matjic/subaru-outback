# TR580, active torque split and axle assemblies

[Vehicle dimensions and ratios](vehicle.md) · [Motion signals](../can/motion.md) · [Source index](../sources.md)

**Application.** The U.S. 2022 Outback Limited 2.5 L is in the BT/U5 group with the TR580. The U4 turbo group, including Limited XT and Wilderness, uses the TR690. The Wilderness figures of 4.111 front, 1.081 transfer and 4.444 rear belong together on that variant.

Subaru's 2022 *Legacy/Outback New Car Information* (U2610BE, PDF pp. 4, 8–9, 16) identifies these groups and directs readers to the 2020 *Legacy New Car Information* (U2570BE) for other driveline specifications. **All page numbers below refer to PDF pages of that 2020 baseline unless marked otherwise.** Internal dimensions and control descriptions describe the factory design. The installed assembly suffix and controller calibration remain vehicle-specific.

## Power path

```text
Engine → torque converter → forward/reverse unit → primary pulley
                                                       ↓ chain
                                                 secondary pulley
                                                       ↓
                                                reduction gears
                                                 ├─ front final drive → front differential → half-shafts
                                                 └─ transfer gears → multi-plate clutch
                                                                          ↓
                                                                    propeller shaft
                                                                          ↓
                                                              rear final drive → R152 differential → half-shafts
```

The engine drives the impeller of a 236 mm torque converter. Fluid moves the turbine splined to the transmission input shaft. A one-way clutch supports the stator. The published stall torque ratio is 2.18. At full lock-up a clutch couples the cover to the turbine, eliminating converter slip. **Lock-up, direction selection and rear torque transfer each have their own friction elements.** Changing one does not establish the state of either of the others.

The double-pinion planetary unit sits upstream of the primary pulley. The manual valve routes pressure to the selected element and the forward/reverse solenoid regulates its application.

| Range | Wet forward clutch | Wet reverse brake | Mechanical result |
|---|---|---|---|
| D, including manual selections | Applied | Released | Drum drives the carrier and primary pulley in the input direction. |
| R | Released | Applied | The brake holds the internal ring gear. The sun drives the carrier in reverse through the pinions. |
| N | Released | Released | The input can rotate without driving the wheels. |
| P | Released | Released | A parking pawl additionally locks the reduction driven gear shaft. |

Sources include §4.1.2 p. 248 and §4.3.4 pp. 334–338, 344–361, especially the D and R diagrams NC-03250 and NC-03251.

## Ratio accounting

[![TR580 low and overdrive chain paths](../cad/mechanical/tr580.svg)](../cad/mechanical/tr580.svg)

[OB-M-03 FreeCAD](../cad/mechanical/tr580.FCStd) · [STEP](../cad/mechanical/tr580.step) · [Model assumptions](../cad/mechanical/README.md)

Each pulley has one fixed cone and one sliding sheave. Narrowing the groove moves the chain outward. The primary pulley uses two hydraulic pistons and the secondary uses one piston assisted by a spring. Rocker pin ends contact the cones while steel link plates carry tension. Low range uses a small primary contact radius and a large secondary radius. Overdrive reverses that relationship.

| Stage | Low | Overdrive | Meaning |
|---|---:|---:|---|
| Pulley pair | 2.893 | 0.358 | Primary speed divided by secondary speed |
| Fixed reduction | 1.405 | 1.405 | Downstream of the chain |
| Published forward transmission ratio | 4.066 | 0.503 | Already includes the fixed reduction |
| Outback final drive | 3.900 | 3.900 | Front and rear, with a 1.000 transfer ratio |
| Calculated input turns per mean front wheel turn | 15.857 | 1.962 | Forward clutch engaged, using published transmission ratios |

The published pulley coverage is 8.091. Component values are rounded, so multiplying or dividing the displayed numbers can differ slightly from Subaru's totals. Reverse has a 1.077 reversing stage and a published transmission ratio of 4.379 in magnitude. Apply the final drive once to get 17.078.

**Manual eighth is 0.559.** The [eight manual steps](vehicle.md#manual-mode-speed-ratios) are selected operating points. The full forward range reaches 0.503. In D, greater accelerator demand can prompt automatic steps, and paddles can invoke temporary manual operation. An engine-speed step alone cannot identify a paddle event.

Sources include §4.1.2 p. 248, §4.3.3 pp. 313–316 and §4.3.4 pp. 339–343, 354–356. For the 2022 manual steps see the [vehicle sources](vehicle.md#source-locators).

## Active torque split

The transmission control module (TCM) varies hydraulic pressure on the multi-plate transfer clutch through the AWD solenoid. The **60% front / 40% rear** figure is the baseline for the control description. Actual torque distribution varies with load, steering and grip. The controller uses steering angle, yaw rate, lateral acceleration and ABS activity from vehicle dynamics control (VDC).

| Condition | Transfer clutch response |
|---|---|
| Normal driving | Front-biased distribution |
| Uphill launch or full acceleration | Stronger coupling approaches direct connection |
| Low-speed steering | More clutch slip accommodates different front and rear wheel paths |
| Front slip above the control threshold | Increased torque transfer to the rear |
| ABS active | Reduced coupling allows independent wheel braking |

X-MODE coordinates engine response, ratio selection, converter lock-up, AWD and braking. Subaru gives approximately 25% more clutch engagement force in the baseline X-MODE description. That percentage describes clutch loading. It cannot be added to the rear torque fraction.

Sources include §4.3.3 pp. 325–330 and §4.3.4 pp. 357–358. U2610BE pp. 19–22 describe separate Wilderness changes.

## Differentials and shafts

The front hypoid ring gear drives the differential case. On straight travel with equal wheel speeds the bevel pinions orbit with the case. In a turn they also spin on their shaft, allowing the splined side gears to rotate at different speeds. The rear **R152 (VA1)** uses the same principle with a nominal 152 mm hypoid gear and a pinion shaft supported by three bearings. The rear axle has no limited-slip unit. Front-to-rear coupling occurs at the transmission.

| R152 reference dimension | Factory value |
|---|---:|
| Differential side gear to bevel pinion backlash | 0.05–0.15 mm |
| Hypoid gear set backlash | 0.10–0.15 mm |
| Hypoid driven gear back face runout limit | 0.05 mm |
| Companion flange mating face and inner surface runout limits | 0.08 mm each |

The 2.5 L sedan also uses R152 but has 3.700 gearing. The [2022 rear differential identification table](identification.md#rear-differential-identification) lists **both 43 and 49** as 3.900 without limited slip. Ratio alone cannot establish the identification code.

| FB Outback shaft | Published dimensions | Joint arrangement |
|---|---|---|
| Front half-shaft | 375.2 mm long, 22 mm diameter | Inboard pillow tripod (PTJ), outboard compact fixed ball joint (EBJ) |
| Rear half-shaft | 429.3 mm long, 22 mm diameter | Inboard double offset (DOJ), outboard fixed ball joint (BJ) |
| Propeller shaft | Front / rear joint spans 675.5 / 828 mm. Tube outside diameters 63.5 and 57.5 mm | Cross joints at the ends, compact double offset joint (EDJ) between sections, center bearing |

The half-shaft figures are Subaru's shaft lengths. The table does not specify overall compressed CV assembly length. The front PTJ uses three needle-bearing rollers and the rear DOJ uses six balls in axial grooves to accommodate suspension travel. The wheel ends accommodate articulation with eight balls in the front EBJ and six in the rear BJ. Both hubs use double-row angular contact ball bearings with one inner race integrated into the hub.

The propeller shaft sleeve yoke slides on splines. The center bearing limits deflection and the intermediate joint takes up length and angular changes. Subaru separately illustrates a spline collapse mechanism for collision travel.

Sources include §4.1.2 pp. 250–252, §4.3.4 pp. 362–363, §4.5 pp. 492–495, §4.7 pp. 506–517 and U2610BE p. 8. Drawings NC-03502 and NC-03504 identify the applicable front and rear joint pairs.

## Hydraulics and cooling

A chain from the converter drives the main vane pump while the engine rotates. Both ports can feed line pressure, or one can supply lower-pressure lubrication. A separate electric pump at the back of the transmission feeds the forward clutch circuit during Auto Start-Stop. The valve body sits above the transmission case. Separate pressure controls handle line supply, secondary chain clamping and primary upshifts and downshifts.

The coolant heat exchanger warms cold CVT fluid and removes heat when hot. The Outback baseline also shows an air cooler ahead of the radiator. In the 2022 transmission code, positions 3–4 identify the 158 mm pulley spacing (`58`), position 6 identifies the additional air cooler (`R` with, `D` without), and position 7 identifies the naturally aspirated 2.5 L (`H`). The example code in the publication illustrates the format.

| Circuit | Baseline fluid designation | Published volume |
|---|---|---:|
| TR580 with oil cooler | Subaru CVT Fluid Lineartronic III | 11.44–11.94 L |
| Front final drive | Subaru Gear Oil Extra MT | 1.22–1.30 L |
| R152 rear differential | Subaru Gear Oil Extra MT, 75W-80 | 0.8 L |

These are separate system volumes. A drain and refill can exchange a different quantity. Sources include §4.1.2 pp. 248, 250, §4.3 pp. 275, 300–302, 308, 319–324, 364–368, 382–384, §4.5 p. 494 and U2610BE p. 8.

## Relating shaft speed to CAN

Subaru identifies three distinct speed pickups on the left side of the TR580 case. Each uses a magnetoresistive element and supplies a rectangular waveform to the TCM (§4.3.4 pp. 375–377).

| Pickup | Rotating target | Interpretation |
|---|---|---|
| Turbine | Forward clutch drum | Can differ from crankshaft speed with the converter unlocked |
| Primary | Primary pulley | Can track turbine speed in steady forward drive |
| Secondary | Reduction drive gear | Follows front differential case speed through fixed gearing |

**Calculated example.** At 500 rpm mean front wheel speed, the expected secondary speed is approximately `500 × 3.900 × 1.405 = 2,740 rpm`. The primary speed varies with the pulley ratio. To estimate wheel rpm from [0x13A](../can/motion.md#0x13a), convert each front speed from km/h using `rpm = km/h × 1000 / (60 × rolling circumference in metres)`, then average the two values. This estimate depends on the circumference assumed in the speed signal.

Agreement with [0x040 engine rpm](../can/motion.md#0x040) during lock-up cannot distinguish the turbine from the primary in steady forward drive. The shaft behind [0x048 F02](../can/motion.md#0x048) remains unresolved. [0x049](../can/motion.md#0x049) has no verified conversion to a physical ratio.
