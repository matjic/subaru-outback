# FB25 engine and supporting systems

[Vehicle specifications](vehicle.md#powertrain) · [TR580 and AWD](driveline.md) · [Engine speed and pedal demand](../can/motion.md#0x040) · [Source index](../sources.md)

## 2022 specifications

The U.S. Outback **2.5i-Limited** is in the BT / U5 group with the naturally aspirated FB25 and TR580 CVT. Limited XT and Wilderness use the turbocharged 2.4 L engine. The two engines share a 94 mm bore, so bore alone cannot distinguish them.

| Parameter | 2022 Limited |
|---|---|
| Construction | Horizontally opposed four-cylinder, aluminum block and heads |
| Bore × stroke | 94 × 90 mm |
| Displacement | 2,498 cm³ |
| Geometric compression ratio | 12.0:1 |
| Valve drive | Chain-driven double overhead cams, variable intake and exhaust timing |
| Mixture and ignition | Direct gasoline injection, electronic throttle, direct ignition |
| Fuel | Regular gasoline, 87 AKI minimum |
| Rated output | 182 hp at 5,800 rpm |
| Peak torque | 176 lb-ft at 4,400 rpm |

Sources are [Subaru of America, 2022 Outback specifications, p. 1](https://s3.amazonaws.com/subarumedia.iconicweb.com/mediasite/specs/2022_Outback_specs-FINAL.pdf#page=1) and [Subaru New Car Information](https://techinfo.subaru.com/) U2610BE, pp. 1-2 and 1-6. In the factory **example** `FB25DXZHGA`, `D` identifies the naturally aspirated direct-injection DOHC configuration with left-hand steering, `X` the North American emissions group, `Z` dual cam phasing, tumble valves and exhaust gas recirculation, and `H` the CVT. The final two characters identify parts-catalog variants. The example does not establish the suffix fitted to a particular vehicle.

**Evidence for the sections below.** Page numbers refer to the printed FB25 chapter of Subaru’s 2020 New Car Information, U2570BE. This is the mechanical baseline for the generation. The 2021 supplement U2600BE (p. 3-2) describes diagnostic changes. The 2022 supplement U2610BE (p. 3-2) identifies changes to the engine control module (ECM) for onboard diagnostics and to the emissions label. Neither supplement independently confirms every component revision or gives 2022 service limits.

## Block and rotating assembly

| Assembly | Construction and function | U2570BE |
|---|---|---|
| Block | Gray cast iron liners, 1.5 mm thick in the design drawing. A contoured interface improves contact with the aluminum casting. The thermo-control valve takes over liner temperature management from the previous water jacket spacer. | 3-6 to 3-7 |
| Crankshaft and rods | Forged, surface-hardened crankshaft with four crankpins and five main journals. Molybdenum-coated main bearings and diagonally split connecting rod big ends. | 3-8, 3-16 |
| Pistons | Aluminum alloy, convex crown with an air guide, treated top ring groove, two compression rings and an oil ring. The crown and intake port work together to direct charge motion. | 3-14 to 3-15 |
| Cylinder heads | Pent-roof chambers with a 27° valve angle and near-central spark plug. A partition in each intake port works with the manifold tumble valve. | 3-9 to 3-10 |
| Upper oil pan | X-shaped reinforcing rib and an internal coolant passage. The cooling schematic includes the upper pan in the engine circuit. | 3-13, 3-64 |

**Calculated checks.** Four cylinders of bore 94 mm and stroke 90 mm give `4 × π/4 × 94² × 90 / 1000 ≈ 2,498.3 cm³`. At rated power, the mean piston speed is `2 × 0.090 × 5800 / 60 = 17.4 m/s`. Each piston travels twice the stroke per crank revolution.

## Cam drive and valve timing

The timing chain drives the cam sprockets. Roller rockers transmit cam motion to the valves, and shims set clearance. The chain tensioner uses a ratchet mechanism. Subaru shows a return spring specifically on the **right intake** sprocket. Hollow sodium-filled exhaust valves carry heat away from the valve head. See pp. 3-4 and 3-19 to 3-22.

The Active Valve Control System (AVCS) changes camshaft phase relative to the chain-driven sprocket. The ECM compares crank position with the intake and exhaust cam positions on each bank. A spool valve routes engine oil between chambers in each phaser. See pp. 3-77 to 3-78 and 3-86 to 3-90.

| State | Inside the phaser |
|---|---|
| Advance | Oil moves from the delay chamber through the advance check valve. The cam rotor moves ahead relative to the sprocket. |
| Delay | Oil moves in the opposite direction through the delay check valve. |
| Hold | The centered spool and check valves isolate the passages to maintain the current phase. |
| Intermediate lock | At ignition off, the detent passage allows the rotor to reach the lock pin position for the next start. |

Both cams on each bank complete one revolution per two crank revolutions. A steady 4,400 engine rpm therefore corresponds to 2,200 cam rpm. This relationship alone gives no information about valve overlap.

## Oil circuit

The crankshaft drives a trochoid oil pump in the front timing chain cover. Oil passes from the pan through the strainer, pump and full-flow filter to galleries in the cover. A bypass routes pump relief flow away from a direct discharge into the pan. The cover serves as both the pump housing and a distribution manifold (pp. 3-68 to 3-71, figures NC-00031 and NC-00017).

| Branch | Consumers shown in the oil schematic |
|---|---|
| Crankshaft | Main journals → crankpins → connecting rods |
| Timing drive | Separate left and right chain tensioner feeds |
| Heads and cam carriers | Rocker pivots and oil jets, cam journals and AVCS |
| Right cam carrier | Vacuum pump through its oil pipe |
| Left cam carrier | High-pressure fuel pump lifter |

The oil **level** switch checks with the engine stopped in this design. Oil **pressure** switch and oil **temperature** sensor inputs appear separately in the ECM diagram (pp. 3-69 and 3-85). A switch state cannot supply a continuous pressure reading.

## Fuel delivery and combustion

The plastic 70 L (18.5 U.S. gal) tank straddles the propeller shaft. At low levels the two sides can hold separate pools of fuel. The in-tank regulator sends local return flow through a venturi, drawing fuel from chamber B into chamber A where the supply pump sits. This explains how a jet pump can use return flow in a system with no return line from the engine bay. The combination meter uses both level senders and ECM injection information to estimate the remaining fuel (pp. 3-24 to 3-27, 3-31 to 3-32 and 3-37).

| Stage | Location and operation | U2570BE |
|---|---|---|
| Low-pressure feed | In-tank pump module with filter, regulator and level sender supplies the engine-mounted pump. | 3-27 |
| High-pressure pump | A lobe at the front of the left intake cam drives a single plunger through a roller lifter. Earlier spill valve closure increases the effective pumping stroke. | 3-29 to 3-30 |
| Distribution | The pump outlet check valve feeds the delivery pipes. The high-pressure sensor sits on the **right** pipe, across the engine from the pump. | 3-29, 3-33 |
| Injection | Multi-hole injectors spray into the cylinders. Injection can occur during intake and compression, with multiple injections at fast idle. | 3-34 to 3-35 |
| Ignition | Each plug has its own coil and igniter. A knock sensor monitors each side of the block. | 3-83, 3-92 to 3-94 |

**Pressure discrepancy.** The tank regulator is labeled 400 kPa in the jet pump drawing NC-03843 (p. 3-31) and 343 kPa in the returnless system drawing NC-03845 (p. 3-37). The publication does not reconcile them. Neither value establishes a 2022 test specification. The 23.6 MPa label on NC-01328 concerns the high-pressure relief valve, a separate component.

### Intake and exhaust paths

- **Air** passes the dry paper filter and airflow meter, the intake boot and motorized throttle, then the manifold. Closing a tumble generator valve (TGV) restricts one of the divided intake passages, increasing air velocity in the other during conditions such as cold start and idle (pp. 3-36 and 3-52 to 3-58).
- **Exhaust** flows through a stainless 4-2-1 manifold. Three-way catalysts sit at the collector and beside the transmission. The front air/fuel sensor and rear oxygen sensor described on p. 3-57 bracket the **collector** catalyst. The upstream sensor provides mixture feedback over a range, while the downstream sensor indicates rich or lean relative to stoichiometric combustion (pp. 3-81 to 3-82).
- **Recirculated gases** enter through distinct paths. The EGR cooler and valve handle exhaust gas, the PCV valve handles crankcase blow-by, and the purge solenoid meters fuel vapor from the charcoal canister behind the tank (pp. 3-41 to 3-45, 3-84 and 3-90).

## Cooling circuit

The ECM drives a rotary thermo-control valve through a DC motor and worm gear. A magnetic position sensor reports rotor position. The assembly controls radiator, bottom bypass and heater passages and maintains a separate throttle anti-icing path. The circuit also includes the EGR cooler, [CVT fluid warmer](driveline.md#hydraulics-and-cooling) and a sub-thermostat. See pp. 3-59 to 3-64, especially the port drawing NC-00064 and circuit NC-01859.

| Condition | Control intent in the factory description, pp. 3-65 to 3-67 |
|---|---|
| Warm-up | Restrict external circulation to retain heat in the engine. Turning on the A/C system maintains heater core flow. |
| Low load | A higher coolant temperature reduces viscosity-related mechanical losses. |
| Medium to high load | A lower temperature improves knock resistance and gives more latitude for ignition timing. |
| Elevated temperature with overheating risk | The valve opens the radiator path fully. |

Fan speed also depends on A/C load and vehicle acceleration or deceleration (p. 3-61). A temperature reading alone cannot identify the valve angle, radiator flow or fan speed.

## Engine signals

On [Advanced Safety vehicle-side 0x040](../can/motion.md#0x040), F01 reports crankshaft speed in rpm. F03–F05 report pedal, cruise and combined demand in counts. The accelerator pedal and throttle body have separate position sensors, and the ECM chooses the motorized throttle opening using operating conditions (pp. 3-58 and 3-79 to 3-80). The demand bytes therefore do not establish throttle plate angle, injection duration or delivered crankshaft torque.

The baseline places Auto Start-Stop control in the transmission control module, with restart coordination between that module and the ECM (pp. 3-101 and 3-103). A valid zero-rpm sample alone cannot distinguish an automatic stop from another stationary engine state. Check [receive continuity](../can/inventory.md#receive-interval-tails) before treating any last reported value as current.
