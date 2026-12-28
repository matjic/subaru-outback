# Suspension, steering and wheel ends

[Vehicle dimensions](vehicle.md) · [Steering and motion signals](../can/motion.md) · [Source index](../sources.md)

**Application** — U.S. 2022 Outback Limited 2.5 L. The 2022 *New Car Information* foreword points to the 2020 and 2021 volumes for unchanged sections. The construction details and alignment values below come from the **2020 Outback baseline**. The [2022 Wilderness changes](#wilderness-differences) have separate specifications.

## Suspension geometry

| Parameter | Front | Rear |
|---|---:|---:|
| Independent suspension | Strut | Double wishbone |
| Stabilizer diameter | 24.0 mm | 18.0 mm |
| Toe-in | 0 mm | 0 mm |
| Camber | 0° | −1°00′ |
| Caster, reference | 5°25′ | — |
| Kingpin inclination, reference | 11°17′ | — |
| Thrust angle | — | 0° |

U2570BE §§5.1.3, 5.2.1 and 5.3.1, printed pages 5-3, 5-7 and 5-10, **OUTBACK** column. Dashes mark entries absent from that axle’s table. These are nominal design values. The tables omit service tolerances, loading conditions and measurement procedures. The sedan has different angles, and the hollow stabilizer descriptions in these sections apply to the sedan.

**Model inputs.** The prime denotes arcminutes. For example, front caster is 5 + 25/60 ≈ 5.417°. The bar diameters alone do not determine roll stiffness. A model also needs the bar cross section, material, effective torsion length, lever arms and suspension motion ratios.

## Spring and damper load paths

- **Front.** The aluminum lower arm locates the wheel through a ball joint. A support crossmember limits lateral deflection of the main crossmember under steering loads. The coil shape controls side loading on the strut, reducing sliding friction. At the upper mount, the spring bears directly on the body while the damper rod and helper transmit force through rubber.
- **Rear.** The double-wishbone assembly uses an aluminum upper arm and housing. Subaru separates the coil spring load from the damper rod and helper loads here too. The rear damper mounting angle and bushing torsional compliance help limit friction as the suspension moves.
- **Rear roll reaction.** The stabilizer mounts directly to the body. The rear subframe has its own compliant mounts. Subaru aligns their elastic center with the roll center to reduce the moment acting on the subframe. A model that routes all stabilizer forces through the subframe bushings misses this separate load path.

U2570BE §§5.1–5.3, pp. 5-3–5-13. See NC-01841 and NC-03885 for the two mount sections, NC-03271 and NC-03273 for the assemblies, and NC-03274 and NC-03275 for the rear reaction paths.

## Steering gear and assist

| Stage | Construction and interpretation |
|---|---|
| Handwheel and column | 370 mm wheel diameter. The column provides 54 mm of tilt adjustment and 55 mm of telescopic adjustment. Subaru expresses tilt travel as a linear distance. |
| Torque sensing | A torsion bar connects the input and pinion shafts. Steering effort twists the bar. A Hall sensor measures the magnetic change associated with the relative shaft angle. |
| Electric assist | The motor and control module form one assembly at the steering gear. The module uses torque feedback to control assist. The system diagram also identifies steering angle, vehicle speed, motor angle and motor current. |
| Rack and tie rods | The rack tooth geometry gives a normal ratio around center and a quicker response farther from center. The rack moves the tie rods and their outer ends. |

The [published 13.5:1 ratio](vehicle.md#steering-suspension-and-wheels) is useful for a first approximation. A constant divisor cannot reproduce the full rack travel curve. Gear ratio determines displacement per handwheel rotation. Assist changes the effort required. The torque sensor and EPS output fields in [0x119](../can/motion.md#0x119) describe different quantities and lack a verified conversion to N·m. Check [angle validity at startup](../can/relationships.md#steering) before fitting a steering model.

U2570BE §§8.2 and 8.3, pp. 8-3–8-4 and 8-7–8-14. See NC-03942 for rack teeth, PS-10106 for the control inputs and NC-03943 for the shaft cross section.

## Hubs and wheel speed

Both axles use sealed hub units with double-row angular-contact ball bearings. The hub incorporates one of the inner raceways. Subaru illustrates separate front and rear assemblies in U2570BE §4.7.2, pp. 4-268–4-269, NC-03500 and NC-03506.

A magnetic ring in the hub presents alternating north and south poles to an active semiconductor sensor. The sensor sends pulses to the wheel-speed electronics. With ignition on, the factory waveform shows periodic output even at standstill. **Pulse presence alone cannot establish motion.** The [four 0x13A channels](../can/motion.md#0x13a) report linear wheel speed. Their scaling does not identify the encoder pole count or the electrical pulse format.

U2570BE §7.3.2, pp. 7-17–7-18, NC-03974 and NC-03975.

## Wheels and tire pressure

The [2022 Limited wheel and tire specification](vehicle.md#steering-suspension-and-wheels) pairs an 18 × 7 in alloy wheel with a 225/60 R18 100H tire. The 2020 Outback wheel table gives the rim designation **18 × 7J**. The same chapter lists **18 × 7½J** for the sedan. Its separate Outback spare entries cover multiple grades. The U.S. Limited uses the T155/80 D17 temporary spare.

The tire pressure monitoring system (TPMS) receives radio reports from pressure transmitters at the wheels. The controller uses transmission timing and ABS wheel-speed counts to identify wheel position. The combination meter displays the result. A wheel-speed report alone supplies no measured pressure. The factory diagram shows both a combined keyless-entry/TPMS controller and a separate TPMS controller as equipment alternatives.

U2570BE §6.1, pp. 6-3–6-10, especially NC-03432 and NC-03433. U2600BE §6.1, p. 6-2, describes a wheel finish change for selected sedans.

## Wilderness differences

| 2022 factory dimension | Outback except Wilderness | Wilderness |
|---|---:|---:|
| Height at curb weight | 1,680 mm | 1,700 mm |
| Minimum road clearance | 220 mm | 241 mm |
| Front track | 1,570 mm | 1,575 mm |
| Rear track | 1,595 mm | 1,600 mm |

Wilderness has distinct geometry, front struts, rear dampers, springs at both axles and steering assist tuning. Its 17-inch all-terrain package uses a 48 mm wheel offset. The change notice compares this with 55 mm on the prior configuration without identifying the Limited’s 18-inch wheel by part number.

**Geometry check.** With fixed hub faces, reducing offset by 7 mm per side would add 14 mm to track. The factory dimensions differ by only 5 mm per axle. Use the published tracks for each chassis. The offset comparison alone cannot reconstruct the Wilderness geometry or establish wheel interchangeability.

U2610BE §§1.1.2, 5.1–5.3, 6.1 and 8.2, PDF pages 5, 24–26, 28–29 and 33. The dimension table separates overall height from road clearance.
