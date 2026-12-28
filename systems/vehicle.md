# Chassis, driveline and installation envelope

[Vehicle reference](../README.md) · [Motion signals](../can/motion.md) · [Audio hardware](../hardware/audio.md)

**Application** — U.S. 2022 Outback Limited, naturally aspirated 2.5 L, all-wheel drive. Subaru identifies this body as BT and this U.S. powertrain group as U5. Limited XT and Wilderness use different drivetrain specifications. Dimensions below are factory nominal values. Conversions and calculations are marked separately.

Use the [identification tables](identification.md) to select the correct factory branch. Detailed references cover the [engine](engine.md), [CVT and AWD](driveline.md), [suspension and steering](suspension.md), [brakes](brakes.md) and [body structure](body.md).

## Geometry and mass

[![Wheel centers and nominal tire envelopes](../cad/mechanical/wheel-layout.svg)](../cad/mechanical/wheel-layout.svg)

[OB-M-01 FreeCAD](../cad/mechanical/wheel-layout.FCStd) · [STEP](../cad/mechanical/wheel-layout.step) · [Model assumptions](../cad/mechanical/README.md)

| Parameter | Factory value | Engineering use |
|---|---:|---|
| Wheelbase | 2,745 mm | Front to rear axle centerline distance. Use the metric specification directly to avoid rounding the inch equivalent twice. |
| Front track | 1,570 mm | Left to right front wheel centerline spacing |
| Rear track | 1,595 mm | Rear wheel centers are 25 mm farther apart than the front pair. |
| Body length × width | 4,860 × 1,855 mm | Body envelope excluding mirror span |
| Mirror span | 82.0 in | Approximately 2,083 mm converted |
| Height at curb weight | 1,680 mm | Roof rails included. The U.S. specification gives 66.4 in with crossbars deployed. |
| Minimum road clearance | 220 mm | Curb-weight specification. Payload and suspension travel affect clearance. |
| Front / rear overhang | 39.7 / 43.6 in | Rounded catalog values. No precision mounting datum is established. |
| Limited base curb weight | 3,730 lb | Approximately 1,692 kg converted. Installed options, occupants and cargo change operating mass. |

**Derived axle coordinates.** For a planar model with the origin at the midpoint of the rear axle, positive x forward and positive y left, the nominal wheel centers in metres are as follows.

| Axle | Left (x, y) | Right (x, y) |
|---|---|---|
| Front | (2.745, +0.785) | (2.745, −0.785) |
| Rear | (0, +0.7975) | (0, −0.7975) |

These coordinates provide a reference for wheel-speed and turning calculations. The wheelbase and curb mass alone do not determine the center of gravity, axle loads, yaw inertia, tire cornering stiffness or the position and orientation of any sensor. No calibrated values for those parameters are established here.

## Steering, suspension and wheels

| Item | Factory specification | Interpretation |
|---|---|---|
| Steering | Electric assist, variable-ratio rack and pinion, published ratio 13.5:1 | Nominal steering-wheel to road-wheel ratio. The ratio varies with rack position. No measured ratio curve is available here. |
| Steering travel | 2.7 turns lock to lock | Total handwheel travel. A CAN angle limit or a centered zero cannot be inferred from this alone. |
| Turning circle | 36.1 ft curb to curb | Approximately 11.0 m diameter. Half this diameter describes a different path from the rear axle midpoint. |
| Suspension | Front struts, rear double wishbones, coil springs and stabilizer bars | Independent wheel travel at both axles |
| Running wheels | 18 × 7 in alloy, 225/60 R18 100H | Limited factory configuration. Base and Premium list 17 × 7 in and 225/65 R17 102H. Those are other trim specifications, not a fitment approval. |
| Spare | T155/80 D17 temporary spare | Preserve spare-well and floor-panel access when planning cargo hardware. |
| Brake rotors | 12.4 in front, 11.8 in rear, ventilated | Rotor diameter alone cannot establish wheel barrel or caliper clearance. |

**Derived tire geometry.** The Limited tire size gives a nominal sidewall height of 135 mm. With a 457.2 mm bead-seat diameter, the calculated unloaded diameter is 727.2 mm and the geometric circumference is about 2.285 m. The resulting 438 revolutions per kilometre is a dimensional estimate. For odometry, use the fitted tire's measured rolling circumference under the intended load. The [wheel-speed fields](../can/motion.md#0x13a) already report linear speed. Applying circumference to those values again would introduce a scale error.

See [steering-channel agreement and startup validity](../can/relationships.md#steering) before interpreting handwheel measurements.

## Powertrain

| Parameter | Specification |
|---|---|
| Engine | FB25, 2,498 cm³, naturally aspirated, direct injection |
| Rated output | 182 hp at 5,800 rpm, peak torque 176 lb-ft at 4,400 rpm |
| Transmission | TR580 continuously variable transmission with eight selectable manual-mode ratios |
| Final reduction | 3.900:1 |
| AWD | Variable transfer clutch with active torque split. Fixed front and rear torque fractions are unspecified. |

### Manual-mode speed ratios

| Selection | Published ratio | Nominal ratio including final reduction, calculated |
|---|---:|---:|
| 1 | 4.066 | 15.857 |
| 2 | 2.600 | 10.140 |
| 3 | 1.827 | 7.125 |
| 4 | 1.377 | 5.370 |
| 5 | 1.061 | 4.138 |
| 6 | 0.836 | 3.260 |
| 7 | 0.668 | 2.605 |
| 8 | 0.559 | 2.180 |
| Reverse, magnitude | 4.379 | 17.078 |

Eighth selection (0.559) and the TR580 continuous overdrive endpoint (0.503 in the 2020 design reference) describe different operating modes. See [ratio accounting](driveline.md#ratio-accounting) and [variable AWD distribution](driveline.md#active-torque-split).

The calculated column multiplies the published ratio by the final reduction. Torque-converter slip, changing CVT ratio and tire slip can prevent engine and wheel speed from following that relationship. A numbered selection is distinct from a [selector byte](../can/values.md#transmission). The existence of a physical ratio does not establish its wire encoding.

## Cargo installation envelope

| Constraint | U.S. catalog dimension | Approximate metric conversion |
|---|---:|---:|
| Rear opening, lower / maximum width | 44.1 / 45.2 in | 1,120 / 1,148 mm |
| Rear opening, height | 29.5 in | 749 mm |
| Clear width between wheel housings | 43.3 in | 1,100 mm |
| Maximum cargo length, seatbacks raised / folded | 42.0 / 75.0 in | 1,067 / 1,905 mm |
| Cargo area height | 32.1 in | 815 mm |
| Liftover height | 28.4 in | 721 mm |

The opening is narrower in some areas than its maximum width and shorter than the interior height. A rigid enclosure can fit the interior dimensions yet fail to clear the hatch. These figures do not establish the space behind the left cargo grille, the floor-panel removal arc or the amplifier clearance beneath a moving seat. See [speaker and enclosure locations](../hardware/audio.md#mechanical-and-acoustic-reference).

## Source locators

- [Subaru of America, 2022 Outback specifications](https://s3.amazonaws.com/subarumedia.iconicweb.com/mediasite/specs/2022_Outback_specs-FINAL.pdf). Page 1 covers engine and transmission ratios, page 2 covers chassis and tires, and pages 3–4 cover base curb weight, exterior dimensions and cargo openings.
- [Subaru Technical Information System](https://techinfo.subaru.com/), 2022 Legacy/Outback New Car Information, U2610BE, sections 1.1.1 and 1.1.2. Outback U5 transmission and direct metric dimensions for the non-Wilderness body.
- [2022 U.S. Outback brochure](https://www.subaru.com/content/dam/subaru/downloads/pdf/brochures/2022/outback/2022_Outback_Brochure.pdf#page=9), PDF pages 9 and 12. Wheel and tire application, trim-specific base curb weight and dimensional context.
