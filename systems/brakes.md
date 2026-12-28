# Service brakes, stability control and parking brake

[Vehicle overview](vehicle.md) · [Wheel speeds](../can/motion.md#0x13a) · [Brake and hold observations](../can/relationships.md#brake-and-hold)

**Application** — U.S. 2022 Outback Limited 2.5 L. The 2022 specifications establish the rotor sizes, caliper types and control features. The component drawings and operating descriptions below come from Subaru's 2020 platform introduction, U2570BE. Its figure labels and internal dimensions describe the launch design. Confirm replacement parts and service limits against the vehicle's model-year service information.

## Service brake hardware

| Axle | 2022 ventilated disc diameter | 2022 caliper | 2020 component detail |
|---|---:|---|---|
| Front | 12.4 in | Two pistons per caliper | 40.4 mm cylinder bore, high-friction copper-free pads. The 42.8 mm bore mentioned in the same paragraph belongs to the preceding design. |
| Rear | 11.8 in | One piston per caliper | Integral electric parking brake actuator. A bracket on the disc cover supports the wheel-speed sensor harness. |

The “17-inch” designation in the 2020 brake chapter describes the brake package. The [Limited wheel](vehicle.md#steering-suspension-and-wheels) has an 18-inch bead-seat diameter. Neither dimension gives the rotor thickness, effective pad radius or clearance between the caliper and wheel spokes.

Sources include [Subaru of America, 2022 Outback specifications, p. 2](https://s3.amazonaws.com/subarumedia.iconicweb.com/mediasite/specs/2022_Outback_specs-FINAL.pdf#page=2) and [Subaru Technical Information System](https://techinfo.subaru.com/), U2570BE §7.2.2, pp. 7-8–7-9 (PDF 550–551), NC-03971 and NC-03972.

## Hydraulic unit

The pedal acts through a vacuum booster on the master cylinder. Its two hydraulic outputs feed the combined Vehicle Dynamics Control module and hydraulic unit (VDCCM & H/M). Four lines leave the unit for the wheel brakes. Subaru lists four ABS sensors, four control channels and electronic brake-force distribution for 2022.

| Figure NC-03280 | Connection | Direction at unit |
|---|---|---|
| a / b | Primary / secondary master-cylinder circuits | In |
| c / d | Right rear / left front calipers | Out |
| e / f | Right front / left rear calipers | Out |

These letters identify drawing callouts. The figure does not assign the wheel circuits to individual master-cylinder chambers or show internal valve states.

**FB25 vacuum supply.** The engine-driven pump and the intake manifold both supply vacuum to the booster. The FB25 drawing NC-03970 shows the manifold connection at **g**. The adjacent FA24 drawing uses a different layout. A relative-pressure sensor monitors booster vacuum. When vacuum falls, the hydraulic unit can add pressure to compensate. A reading at the booster therefore describes the available assist, a different quantity from brake fluid pressure at a wheel.

**Brake assist and override.** The launch description distinguishes low-vacuum compensation from brake assist based on pedal force and application speed. Brake override acts on engine output when the driver presses both pedals.

See U2570BE §§7.2–7.3, pp. 7-4–7-7, 7-10, 7-12 and 7-21 (PDF 546–549, 552, 554 and 563). NC-03741 shows the complete layout.

## Wheel speed and stability control

A magnetic ring inside each hub carries alternating poles. An active semiconductor sensor converts changes in the magnetic field into pulses. Subaru's NC-03975 shows periodic output even at standstill with ignition on. Pulse activity alone cannot establish motion. The [PU1 0x13A reports](../can/motion.md#0x13a) already express wheel speeds in linear units. Their update rate gives no encoder pole count.

The hydraulic unit houses yaw-rate and longitudinal and lateral acceleration sensors. In NC-03944 the wheel sensors, booster pressure sensor and fluid level switch feed the unit directly. Steering angle arrives over the chassis bus. The unit exchanges data with the stereo camera and powertrain controllers over the main CAN bus. These measurements support several distinct functions.

| Function | Mechanism in the 2020 description |
|---|---|
| Traction control | Combines engine control with selective braking to limit wheelspin. Subaru calls the brake intervention “brake LSD”. That term alone does not identify a mechanical limited-slip differential. |
| Active torque vectoring | The understeer example brakes the inside wheel and increases drive at the outside wheel. The oversteer example reverses those sides. These are cornering examples, insufficient to infer a fixed wheel command from steering angle. |
| Hill descent control | Under X-MODE, the controller uses vehicle speed feedback to modulate braking on a descent. Pedal input takes priority. The control description specifies speed feedback without requiring an incline estimate. |

U2570BE §§7.3.1–7.3.3, pp. 7-10, 7-12 and 7-17–7-22 (PDF 552, 554 and 559–564), covers these functions. **Variant boundary** — U2610BE, 2022 Legacy/Outback New Car Information §4.3.3, pp. 4-7–4-8 (PDF 21–22), assigns the revised Deep Snow/Mud mode transitions and stronger brake LSD tuning to the TR690 Wilderness. Those thresholds do not describe this TR580 Limited.

## Brake hold and parking

The [2022 Outback brochure, p. 9](https://www.subaru.com/content/dam/subaru/downloads/pdf/brochures/2022/outback/2022_Outback_Brochure.pdf#page=9) identifies both VDC and the electronic parking brake (EPB) in Auto Vehicle Hold (AVH). The launch diagrams explain how the two mechanisms differ.

| State | Physical action | Related Power Unit 1 observation |
|---|---|---|
| AVH standby | The function is selected. A separate indicator reports actual operation. | [0x32B](../can/cruise.md#0x32b) bit 45, candidate selection |
| AVH holding | After a qualifying stop, the hydraulic unit retains fluid pressure when the driver lifts off the pedal. | 0x32B bit 46, candidate hold. Compare [0x139](../can/motion.md#0x139) bits 61–63 equal to 6. |
| EPB applied | A motor in each rear caliper turns a screw that advances the nut and piston to press the pad against the disc. The rear service pads provide the friction interface. | 0x32B bits 24–26 and bit 35, separate [phase and applied candidates](../can/values.md#parking-brake-and-hold) |
| Cruise hold | The cruise controller reports a hold state. This field alone cannot identify which actuator carries the load. | [0x222](../can/cruise.md#0x222) bit 31. [0x221](../can/cruise.md#0x221) bit 38 is cruise-specific. |

The 2020 logic describes a transfer from active AVH to the EPB after a prolonged hold or events such as opening the driver's door. A falling AVH indication can therefore accompany a change in holding mechanism. In the [recorded comparisons](../can/relationships.md#brake-and-hold), 12,818 samples showed selection without active hold. None of the signals proves that the vehicle is secured.

Keep pedal, demand and measured pressure separate. [0x139](../can/motion.md#0x139) carries pedal counts and a lamp bit. [0x220](../can/cruise.md#0x220) carries EyeSight demand counts. The two [0x138](../can/motion.md#0x138) brake channels lack verified side assignments and pressure scales. The caliper geometry cannot convert these fields into wheel torque.

See U2570BE §§7.3.2–7.4.3, pp. 7-16 and 7-22–7-28 (PDF 558 and 564–570). NC-03448 shows the AVH indicators, NC-03807 compares applied and released calipers, and NC-03518 traces the EPB switch and controller connections.
