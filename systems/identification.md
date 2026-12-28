# Identifying the 2022 Outback Limited 2.5 L

[Vehicle dimensions](vehicle.md) · [Factory publication index](../sources.md#mechanical-publications) · [Mechanical data](../data/mechanical.csv)

Start with **BT / U5 / 2.5i-Limited** in the vehicle composition table. BT selects the Outback body, U5 selects the U.S. naturally aspirated 2.5 L group and the grade selects the Limited equipment. Subaru pairs this branch with the TR580. The U.S. Limited XT shares the body and much of the grade name but belongs to U4 and uses the TR690.

## VIN and model code

The VIN and seven-character vehicle model code use different positions for the same attributes. For example, the year is `N` in the VIN and `C` in the model code. The following lookup uses U2610BE §§1.1.1–1.1.3, printed pages 1-2 and 1-4 to 1-5.

| VIN position | Match | Meaning |
|---|---|---|
| 1–3 | 4S4 | North American Outback multipurpose vehicle |
| 4–5 | BT | Legacy/Outback line, Outback body. BW selects the sedan. |
| 6 | A | 2.5 L naturally aspirated U5. G selects the U4 turbo. |
| 7 | M, N or R | Limited grade family. N lists moonroof, navigation and Harman Kardon. R lists navigation and Harman Kardon. M lists Limited without those qualifiers. |
| 10 | N | Model year 2022 |
| 11 | 3 | SIA production, AWD CVT. Both transmission families share this field. |

**Derived model code** — `BT9CYDL` combines BT body, 9 for 2.5 L naturally aspirated AWD, C for 2022, Y for the destination group, D for Outback 2.5i-Limited and L for naturally aspirated direct injection with CVT. Y spans several markets. Check the destination separately. This is a reconstruction from the classification table, independent of any individual vehicle serial number.

## Component markings

U2610BE §1.1.3, printed page 1-6, gives example identifiers. Read the complete marking on the installed component before using a parts catalog. The examples illustrate the code structure and do not identify the assemblies installed on a particular vehicle.

| Example | Positions | Decoding |
|---|---|---|
| `FB25DXZHGA` | 1–4 | FB four-cylinder gasoline family, 2.5 L |
| | 5–6 | D for left-hand steering, DOHC, direct injection and natural aspiration. X for North American Tier 3/LEV III. |
| | 7–8 | Z for intake and exhaust AVCS, tumble generator valves and exhaust gas recirculation. H for CVT. See [engine systems](engine.md). |
| | 9–10 | GA is the example detail suffix for parts lookup. |
| `TR580DHTAA` | 1–5 | T for transmission, R for full-time AWD CVT, 58 for **158 mm** pulley center spacing, 0 for CVT series. The TR690 uses 169 mm. |
| | 6 | D and R both include Auto Start-Stop and a CVT fluid cooler with a warmer function. R adds an air cooler. D omits that additional cooler. |
| | 7 | H for 2.5 L naturally aspirated, 6 for 2.4 L turbo |
| | 8–10 | TAA is the example detail suffix for parts lookup. |

## Rear differential identification

The same page lists the following marks across the Legacy/Outback range. All five are listed without a limited-slip differential. The [transfer clutch](driveline.md#active-torque-split) manages front-to-rear torque separately.

| Mark | Reduction | Matches the Limited 2.5 L nominal 3.900 ratio? |
|---|---:|---|
| 42 | 3.700 | No |
| 43 | 3.900 | Yes |
| 46 | 4.444 | No |
| 49 | 3.900 | Yes |
| E2 | 4.111 | No |

Both **43 and 49** pass the ratio check. A ratio alone cannot identify the case, flanges or part number. Use the unit mark and catalog application together. See [ratio accounting](driveline.md#ratio-accounting) for the relationship between the CVT and the axle reductions.
