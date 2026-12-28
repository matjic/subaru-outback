# CAN message inventory

[Specification](../README.md) · [Encoding and coverage](README.md) · [Network relationships](relationships.md)

## Coverage

The inventory covers six captures from one U.S. Outback, spanning 95 recording segments and 10,947,584 valid receive observations below 0x700. Before filtering duplicate observation points, all 10,336,642 samples for the 49 identifiers marked A matched the [integrity rule](README.md#integrity).

Every observed arbitration ID below 0x700 on the camera networks is listed. IDs are hexadecimal, standard format, DLC 8. Unassigned means the payload has no supported interpretation here. The threshold is a scope boundary, not a protocol classification. It excludes diagnostic traffic and any other traffic above the cutoff.

**Rate** is the reciprocal of median spacing, in Hz. **p50** and **p95** are receive intervals in milliseconds. Small timing differences include logger batching. **Sets** counts captures containing the ID. **A** means every included frame matched the common [integrity profile](README.md#integrity). **Breaks** counts consecutive counter pairs outside the expected progression within a capture. A break can reflect a missed sample, duplicate or restart. A dash means no supported interpretation or too little data.

The AS rows use the side with more observations for each ID. The first and second AS tables are two directions on the same vehicle network. Counts exclude the short intervals when an ID was also visible on the other side. PU1 is a separate network. The counts across networks include shared information and should not be summed as independent vehicle events.

## Advanced Safety camera side

| ID | Function | Sets | Frames | Rate | p50 | p95 | Profile | Breaks |
|---|---|---:|---:|---:|---:|---:|---|---:|
| 0x121 | [Assistance status](eyesight.md#0x121) | 6 | 273,254 | 50.1 | 19.9 | 20.8 | A | 5 |
| 0x122 | [Lateral request report](eyesight.md#0x122) | 6 | 273,254 | 50.1 | 19.9 | 20.8 | A | 5 |
| 0x22A | [High beam assist](eyesight.md#0x22a) | 6 | 109,298 | 20.0 | 50.0 | 50.8 | A | 4 |
| 0x24B | Unassigned | 5 | 15 | — | — | — | — | — |
| 0x321 | [Cruise display](eyesight.md#0x321) | 6 | 54,971 | 10.0 | 100.0 | 100.7 | A | 1 |
| 0x322 | [Lane display and settings](eyesight.md#0x322) | 6 | 54,873 | 10.0 | 100.0 | 100.7 | A | 1 |
| 0x323 | [Center warnings and settings](eyesight.md#0x323) | 6 | 54,657 | 10.0 | 100.0 | 100.7 | A | 1 |
| 0x325 | [Sonar and reverse braking](eyesight.md#0x325) | 6 | 54,693 | 10.0 | 100.0 | 100.7 | A | 2 |
| 0x6B6 | Unassigned | 5 | 5 | — | — | — | — | — |

## Advanced Safety vehicle side

| ID | Function | Sets | Frames | Rate | p50 | p95 | Profile | Breaks |
|---|---|---:|---:|---:|---:|---:|---|---:|
| 0x002 | [Steering angle A](motion.md#0x002) | 6 | 546,305 | 100.6 | 9.9 | 10.9 | — | — |
| 0x040 | [Engine and pedal demand](motion.md#0x040) | 6 | 546,422 | 100.6 | 9.9 | 10.9 | A | 29 |
| 0x048 | [Range and shaft speed](motion.md#0x048) | 6 | 546,268 | 100.6 | 9.9 | 10.9 | A | 29 |
| 0x110 | Unassigned | 6 | 273,220 | 50.1 | 19.9 | 20.8 | A | 21 |
| 0x111 | Unassigned | 6 | 109,287 | 20.0 | 50.0 | 50.8 | A | 8 |
| 0x112 | Unassigned | 6 | 54,692 | 10.0 | 100.0 | 100.8 | A | 4 |
| 0x118 | [Steering feedback B](motion.md#0x118) | 6 | 273,239 | 50.1 | 19.9 | 20.8 | A | 18 |
| 0x119 | [Steering feedback A](motion.md#0x119) | 6 | 273,234 | 50.1 | 19.9 | 20.8 | A | 20 |
| 0x11A | [Fine steering angle](motion.md#0x11a) | 6 | 273,232 | 50.1 | 19.9 | 20.8 | A | 22 |
| 0x138 | [Angle and brake channels](motion.md#0x138) | 6 | 273,224 | 50.1 | 19.9 | 20.8 | A | 23 |
| 0x139 | [Pedal and speed](motion.md#0x139) | 6 | 273,224 | 50.1 | 19.9 | 20.8 | A | 23 |
| 0x174 | [Stop/start state](motion.md#0x174) | 6 | 273,135 | 50.1 | 19.9 | 20.9 | A | 21 |
| 0x228 | [Adjacent and approaching traffic](body.md#0x228) | 6 | 91,033 | 16.7 | 60.0 | 69.5 | A | 8 |
| 0x328 | Unassigned | 6 | 54,649 | 10.0 | 100.0 | 100.8 | A | 3 |
| 0x32B | [Parking brake and AVH candidates](cruise.md#0x32b) | 6 | 55,072 | 10.0 | 100.0 | 100.8 | A | 40 |
| 0x390 | [Instrument indicators](body.md#0x390) | 6 | 58,455 | 10.0 | 99.9 | 109.5 | A | 1 |
| 0x393 | Unassigned | 6 | 54,659 | 10.0 | 100.0 | 109.6 | A | 3 |
| 0x3AC | [Openings and lighting](body.md#0x3ac) | 6 | 61,121 | 10.0 | 99.9 | 100.7 | A | 5 |
| 0x3AD | Unassigned | 6 | 54,761 | 10.0 | 100.0 | 100.8 | A | 5 |
| 0x546 | Unassigned | 6 | 5,466 | 1.0 | 1000.0 | 1000.8 | — | — |
| 0x551 | Unassigned | 6 | 5,468 | 1.0 | 1000.0 | 1000.7 | — | — |
| 0x651 | Unassigned | 6 | 4,559 | 0.8 | 1200.0 | 1200.7 | A | 1 |
| 0x660 | Unassigned | 6 | 10,927 | 2.0 | 500.0 | 500.8 | — | — |
| 0x68D | [Secondary units report](body.md#0x68d) | 6 | 4,574 | 0.8 | 1200.0 | 1200.9 | A | 0 |
| 0x6B1 | Unassigned | 6 | 4,557 | 0.8 | 1200.0 | 1200.8 | A | 0 |
| 0x6BB | Unassigned | 6 | 4,664 | 0.8 | 1200.0 | 1200.7 | A | 2 |

## Power Unit 1

| ID | Function | Sets | Frames | Rate | p50 | p95 | Profile | Breaks |
|---|---|---:|---:|---:|---:|---:|---|---:|
| 0x040 | [Engine and pedal demand](motion.md#0x040) | 6 | 545,220 | 100.6 | 9.9 | 10.9 | A | 22 |
| 0x041 | Unassigned | 6 | 545,220 | 100.6 | 9.9 | 10.9 | A | 22 |
| 0x048 | [Range and shaft speed](motion.md#0x048) | 6 | 545,063 | 100.6 | 9.9 | 10.9 | A | 24 |
| 0x049 | [CVT report](motion.md#0x049) | 6 | 545,064 | 100.6 | 9.9 | 10.9 | A | 23 |
| 0x118 | [Steering feedback B](motion.md#0x118) | 6 | 272,590 | 50.1 | 19.9 | 20.8 | A | 15 |
| 0x138 | [Angle and brake channels](motion.md#0x138) | 6 | 272,579 | 50.1 | 19.9 | 20.8 | A | 13 |
| 0x139 | [Pedal and speed](motion.md#0x139) | 6 | 272,579 | 50.1 | 19.9 | 20.8 | A | 13 |
| 0x13A | [Individual wheel speeds](motion.md#0x13a) | 6 | 272,580 | 50.1 | 19.9 | 20.8 | A | 12 |
| 0x13B | [Acceleration](motion.md#0x13b) | 6 | 272,579 | 50.1 | 19.9 | 20.8 | A | 13 |
| 0x13C | [Brake indications](motion.md#0x13c) | 6 | 272,579 | 50.1 | 19.9 | 20.8 | A | 13 |
| 0x146 | [Cruise switch report](cruise.md#0x146) | 6 | 272,610 | 50.1 | 19.9 | 20.8 | A | 15 |
| 0x174 | [Stop/start state](motion.md#0x174) | 6 | 272,533 | 50.1 | 19.9 | 20.8 | A | 16 |
| 0x220 | [EyeSight brake status](cruise.md#0x220) | 6 | 109,037 | 20.0 | 50.0 | 50.8 | A | 10 |
| 0x221 | [Following and switch data](cruise.md#0x221) | 6 | 109,036 | 20.0 | 50.0 | 50.8 | A | 10 |
| 0x222 | [Cruise and hold feedback](cruise.md#0x222) | 6 | 109,036 | 20.0 | 50.0 | 50.8 | A | 10 |
| 0x22D | Unassigned | 6 | 109,034 | 20.0 | 50.0 | 59.2 | A | 10 |
| 0x240 | [Cruise availability](cruise.md#0x240) | 6 | 109,045 | 20.0 | 50.0 | 50.8 | A | 11 |
| 0x241 | [Cruise target and state](cruise.md#0x241) | 6 | 109,045 | 20.0 | 50.0 | 50.8 | A | 11 |
| 0x2D2 | [Air conditioning](body.md#0x2d2) | 6 | 181,725 | 33.3 | 30.0 | 30.8 | A | 14 |
| 0x328 | Unassigned | 6 | 54,519 | 10.0 | 100.0 | 100.7 | A | 10 |
| 0x32B | [Parking brake and AVH candidates](cruise.md#0x32b) | 6 | 54,947 | 10.0 | 100.0 | 100.8 | A | 48 |
| 0x33A | Unassigned | 6 | 45,407 | 8.3 | 120.0 | 120.8 | A | 10 |
| 0x345 | Unassigned | 6 | 54,523 | 10.0 | 100.0 | 100.8 | A | 10 |
| 0x346 | Unassigned | 6 | 54,523 | 10.0 | 100.0 | 100.8 | A | 10 |
| 0x347 | Unassigned | 6 | 45,437 | 8.3 | 120.0 | 120.9 | A | 10 |
| 0x34A | Unassigned | 6 | 54,507 | 10.0 | 100.0 | 100.8 | A | 11 |
| 0x390 | [Instrument indicators](body.md#0x390) | 6 | 58,340 | 10.0 | 99.9 | 109.6 | A | 13 |
| 0x393 | Unassigned | 6 | 54,539 | 10.0 | 100.0 | 109.7 | A | 11 |
| 0x3AB | Unassigned | 6 | 58,294 | 10.0 | 99.9 | 109.5 | A | 11 |
| 0x3AC | [Openings and lighting](body.md#0x3ac) | 6 | 60,990 | 10.0 | 99.9 | 100.7 | A | 18 |
| 0x500 | Unassigned | 6 | 10,906 | 2.0 | 500.0 | 500.8 | — | — |
| 0x501 | Unassigned | 6 | 10,902 | 2.0 | 500.0 | 500.7 | — | — |
| 0x54F | Unassigned | 6 | 5,451 | 1.0 | 1000.0 | 1000.8 | — | — |
| 0x660 | Unassigned | 6 | 10,906 | 2.0 | 500.0 | 500.8 | — | — |
| 0x66D | Unassigned | 6 | 5,443 | 1.0 | 1000.1 | 1010.2 | A | 5 |
| 0x68D | [Secondary units report](body.md#0x68d) | 6 | 4,562 | 0.8 | 1200.0 | 1200.9 | A | 5 |
| 0x6BB | Unassigned | 6 | 4,653 | 0.8 | 1200.0 | 1200.8 | A | 6 |

0x24B and 0x6B6 were sparse. Their presence does not establish a periodic factory source. The angle-request definition 0x124 found in other Subaru references was absent here. A shared platform name alone is insufficient to select a decoder.
