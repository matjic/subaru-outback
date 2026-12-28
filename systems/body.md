# Outback body structure and reference points

[Vehicle geometry](vehicle.md) · [Cargo woofer fit](../hardware/fitment.md#cargo-woofer-mounting) · [EyeSight interfaces](../hardware/camera.md)

**Application.** Subaru's 2022 New Car Information (U2610BE) documents the exterior comparison below. The remaining sections describe the **2020 Outback baseline** from the Legacy Body Repair Manual (L2570BE, version 3) and New Car Information (U2570BE). The shared manuals have separate sedan and Outback drawings. The 2022 introduction does not reissue the body point tables. Verify the applicable body drawing and the actual vehicle before using these dimensions for fabrication. All distances are in millimetres.

## Clearance and bumper geometry

| 2022 factory comparison | Base model | Wilderness |
|---|---:|---:|
| Minimum road clearance | 220 | 241 |
| Approach angle | 18.4° | 20.0° |
| Breakover angle | 19.4° | 21.2° |
| Departure angle | 21.7° | 23.6° |
| Tow hook bolt holes on each bumper beam | LH | LH and RH |

U2610BE, 9-3 and 9-5, figures NC-06485 and NC-06487 (PDF pp. 37, 39). Subaru labels the angle comparison column **Base model**. It gives no separate Limited angle measurement here. The LH holes are standard across models and the additional RH holes are Wilderness-specific. The Wilderness bumper profiles also differ, so scaling the angles by ride height alone would miss part of the change.

## Body mount coordinates

[![Body reference points in plan and elevation](../cad/mechanical/body-datums.svg)](../cad/mechanical/body-datums.svg)

[OB-M-02 FreeCAD](../cad/mechanical/body-datums.FCStd) · [STEP](../cad/mechanical/body-datums.step) · [Model assumptions](../cad/mechanical/README.md)

L2570BE, BS-58–59, BRM00759 (PDF pp. 59–60), shows the suspension and crossmember holes together. Profile C is the Outback. The table below converts the drawing into a **local body frame** for comparing mounting points. Its origin lies on the vehicle centerline at the longitudinal station of point 75, at the height of the side sill flange bend (line A). Positive x is forward, y left, z up.

| Point | Body hole | x, derived | L–R span | z |
|---|---|---:|---:|---:|
| 74 | Front crossmember, front | +144 | 876 | 222 |
| 75 | Front crossmember, rear | 0 | 851 | 222 |
| 10 | Front suspension, front | −49 | 1,200 | 666 |
| 79a | CVT crossmember upper, CFT-CVT drawing | −718 | 548 | 9 |
| 79b | CVT crossmember upper, HT-CVT drawing | −828 | 548 | 9 |
| 88 | Rear suspension crossmember, front | −2,504 | 1,096 | 120 |
| 57 | Rear suspension, front | −2,876 | 1,087 | 395 |
| 89 | Rear suspension crossmember, rear | −3,077 | 883 | 233 |

The span and height are factory dimensions. For each symmetrical pair, y is half the span on the left and its negative on the right. The x values use the longitudinal projections in the side view. For example, 57 is 372 behind 88, giving x = −(2,504 + 372). Points 79a and 79b are alternatives with the same span and a 110 mm longitudinal offset.

The projected separation of holes 10 and 57 is 2,827 mm. The [wheelbase](vehicle.md#geometry-and-mass) is 2,745 mm between axle centers. These endpoints differ, so the body table cannot be overlaid on the wheel model by assigning the suspension holes to axle centers. The sill datum also has no specified height above the road in this drawing.

For the hole locations, see BS-39–41 (lower surface), BS-44 (front suspension) and BS-48 (rear suspension). In BS-41, the diagonal from gauge hole 72R to front suspension arm plate hole 76L is **1,145 mm direct** and **1,135 mm projected**. The 149 mm height difference (209 − 60) explains the difference within rounding.

## Rear opening and quarter panels

L2570BE, BS-50–52, BRM00757 and details BRM00837–BRM00840 (PDF pp. 51–53). The Outback table gives straight-line distances between holes. L and R follow vehicle sides.

| Point pair | Endpoints | Distance |
|---|---|---:|
| 45R–51R | Rear seat striker to apron trim | 991 |
| 46R–50R | C-pillar trim to remote lever bracket | 1,068 |
| 44R–51R | Airbag sensor to apron trim, right | 1,330 |
| 44L–51L | Airbag sensor to apron trim, left | 1,335 |
| 59R–59L | C-pillar trim | 1,210 |
| 60R–60L | Lower rear gate stay holes | 1,206 |
| 61R–61L | Upper rear combination lamp holes | 1,252 |
| 62R–62L | Rear bumper brackets | 1,612 |
| 63R–63L | Rear bumper beam | 889 |

Point 44 is explicitly asymmetric. Mirroring a template referenced to that point alone would miss the published 5 mm difference to point 51. Even a symmetric span such as 60R–60L measures body holes. Use the [finished opening dimensions](vehicle.md#cargo-installation-envelope) for cargo access. The holes have no accessory load rating in this table.

For the left quarter, U2570BE, 9-33, NC-03644 distinguishes the back of the apron trim with a woofer (k) from the version without one (l). The two views describe different soundproofing layouts. Neither gives the [woofer mounting depth](../hardware/fitment.md#cargo-woofer-mounting).

## EyeSight camera plate

L2570BE, BS-56–57, BRM01393, BRM01394 and BRM01409 (PDF pp. 57–58). The front roof rail carries a pair of forward plate holes (66L/R) and a rear centerline hole (67). All seven distances below are direct.

| Plate hole | Reference hole | Distance |
|---|---|---:|
| 66L | 10L, front suspension, front | 1,323 |
| 66L | 11L, front suspension, rear outer | 1,272 |
| 66L | 65L, front suspension, rear inner | 1,220 |
| 66L | 33L, gauge hole | 580 |
| 67 | 33L, gauge hole | 610 |
| 67 | 56R, rear suspension, rear | 2,091 |
| 67 | 57R, rear suspension, front | 1,973 |

The distances locate mechanical attachment features. Converting them into a camera pose would also require the lens positions and optical axes relative to the installed plate. These data provide no EyeSight calibration targets.

## Panel materials and joints

The Outback overview in U2570BE, 9-39, NC-03881 maps steel strengths and groups hot-pressed parts separately. For individual layers, L2570BE, BS-28, BRM01111 (PDF p. 29) identifies the following **outer side panel reinforcements**.

| BRM01111 key | Tensile class | Numbered parts |
|---|---:|---|
| a | 440–590 MPa | Front pillar gusset (1), lower front pillar reinforcement (2), rear side rail reinforcement (6) |
| b | 980 MPa | Side rail (5), outer side sill (9), rear quarter catch (11) |
| c | 1,180 MPa | Outer sill reinforcement (10) |
| d | 1,500 MPa | Side rail (3), center pillar reinforcement (4) |

The center pillar outer panel (13) and the reinforcement behind it (4) have separate callouts. The 1,500 MPa class applies to part 4. This figure leaves part 13 unclassified. For galvanizing, use the separate Outback map NC-03990 on 9-42. The material legend carries no sheet thickness or allowable attachment load.

Three details help interpret the assembled structure in U2570BE §9.3.1.

- **Sill to rear frame.** NC-03638 on 9-11 shows how the joint maintains a continuous ridge across the flange transition.
- **Rear gate opening.** NC-03634 on 9-13 shows the Outback framework behind the rear suspension mount tied into the gate surround. Four local resin reinforcements stiffen the opening against twist. The sedan drawing on 9-12 uses different members.
- **Sheet joints.** Pages 9-15–16 describe 33 m of structural adhesive distributed between spot welds to reduce local deflection and vibration. The floor damping coatings mapped separately in NC-03642 on 9-30 address panel vibration.
