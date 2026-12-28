# Signal relationships and validity

[CAN reference](README.md) · [Code meanings](values.md) · [Timing](inventory.md)

For cross-message counts, the nearest second observation within 60 ms on the same capture is paired with each first observation. Matching can look ahead or back, and two first observations can share a second observation. This is a descriptive comparison. It does not define receiver timeouts, imply causation or establish a live update order.

## Cruise

| First signal | Comparison | Equal / paired | Interpretation |
|---|---|---:|---|
| PU1 0x240 bit 40 | PU1 0x241 bit 54 | 109,037 / 109,045 | Cruise Main availability |
| PU1 0x240 bit 41 | PU1 0x241 bit 55 | 109,039 / 109,045 | Engagement |
| AS 0x321 bit 49 | PU1 0x240 bit 40 | 54,818 / 54,847 | Main indication on the dash |
| AS 0x321 bit 36 | PU1 0x240 bit 41 | 52,813 / 54,847 | Active presentation can clear with cruise still engaged |
| AS 0x321 B5 | PU1 0x241 B7 | 54,774 / 54,847 | Numeric target, including zeros |
| AS 0x321 bit 51 | PU1 0x139 bit 34 | 54,697 / 54,848 | Brake lamp reports |

For 2,013 pairs the engagement bit was high and the active presentation bit was low. A consumer that uses presentation to infer engagement will misclassify some states. The PU1 target report also updates more frequently than the AS report. See [message timing](inventory.md). Neither is a posted speed limit.

| AS 0x321 bits 36,35 (high bit first) | Zero target | Positive target | Meaning supported by the combination |
|---|---:|---:|---|
| 00 | 19,725 | 0 | No target displayed by this interpretation |
| 01 | 16,455 | 8,712 | Inactive presentation can retain a number |
| 10 | 0 | 10,079 | Active presentation with positive target |
| 11 | 0 | 0 | Unobserved |

SET and RES are contextual. While moving with active adaptive cruise on the mph configuration, short adjustments generally select the next five-mph boundary. A held switch can step in one-mph increments. Re-engagement, minimum speed and hold can produce different outcomes. A switch report does not guarantee a numerical change. For 87 matched SET/RES transitions the 0x221 report preceded 0x146 by 9.2–40.6 ms. This describes receive timing, not physical switch latency.

## Following range

These counts compare fields **within each frame**. The lead indication in [PU1 0x221](cruise.md#0x221) varies independently enough that it cannot substitute for bit 37 when interpreting B5.

| Bit 37 | B5 raw | Lead bit 32 clear | Lead bit 32 set |
|---|---|---:|---:|
| 0 | 255 only | 78,024 | 14,184 |
| 1 | 38 through 254 | 9,030 | 7,798 |

Treat 255 as an unresolved range indication. Applying the nominal scale would display about five metres even when the field may be saturated or unavailable. No zero occurred. The pairing supports a candidate range flag but leaves physical accuracy, saturation behavior and the meaning of zero unresolved.

In [AS 0x321](eyesight.md#0x321), far bin 15 appeared in 22,969 reports, all with following bit 52 clear. Bin 0 appeared with bit 52 clear in 2,720 reports and set in 444. Preserve range bin, following indication and [driver gap selection](cruise-states.md#following-distance) separately. The two networks do not establish a continuous distance scale.

## Brake and hold

| Same-frame comparison | Observations | Receiver implication |
|---|---|---|
| [PU1 0x13C](motion.md#0x13c) assistance bit 58 and switch bit 62 | Neither 177,990 · assistance only 27,562 · switch only 66,479 · both 548 | Allow simultaneous indications. Keep driver switch and assistance separate. |
| [PU1 0x220](cruise.md#0x220) bit 38 and nonzero pressure demand | Both true 11,241 · both false 97,796 · no disagreement | Demand counts do not measure hydraulic pressure. Emergency braking state stayed zero. |
| [AS 0x321](eyesight.md#0x321) pre-collision and departure warning off bits 12 and 13 | Both clear 54,795 · both set 176 | These observations cannot verify the two off indications independently. |


| Relationship | Agreement or coverage | Limit |
|---|---:|---|
| 0x32B bit 35 versus phase 2 in bits 24–26 | 54,933 / 54,947 | Fourteen same-frame differences. Keep the two fields distinct. |
| 0x32B bit 46 versus 0x139 bits 61–63 equal to 6 | 54,911 / 54,938 | 847 pairs both positive, 13 first only and 14 second only |
| 0x32B bit 46 high with bit 45 high | 860 / 860 | Another 12,818 samples have selection without active hold. |
| 0x32B bit 46 high with 0x222 bit 31 high | 0 / 860 | No overlap observed. No universal exclusion rule established. |
| 0x222 bit 31 high versus 0x321 cruise state | 3,365 in state 3, 295 in state 1, 113 in state 0 | State 3 alone misses some hold reports. |

**AVH operation.** Across six captures on one vehicle, 0x139 bits 61–63 read 6 in **847 of 860** paired PU1 samples with 0x32B bit 46 set (98.5%). The 99.95% overall agreement includes 54,064 pairs where both indications were absent. Only two captures contained positive samples. These counts compare repeated frames, so they cannot establish how reliably the signals identify individual stops. The [cockpit labels](../systems/firmware.md#auto-vehicle-hold-indicators) also distinguish selection from operation.

**Manual parking brake.** During a driver-reported release and reapplication in Park with cruise Main off, PU1 0x32B bits 24–26 followed 2 → 4 → 1 and then 1 → 3 → 2. Bit 35 fell and rose about 10 ms after the phase left and reentered state 2, respectively. The cruise-associated 0x221 bit 38 stayed clear in all 300 frames during that 15-second interval. It can miss manual application. None of these fields establishes physical braking force.

## Steering

| Channels | Relationship |
|---|---|
| AS 0x119 and 0x11A | Among 273,234 nearest matches within 20 ms the median absolute angle difference was 0.010° and the 95th percentile was 0.335°. |
| AS 0x119 startup | The [raw 0x8000 angle samples](motion.md#0x119) all coincided with 0° on 0x11A. Treat as a candidate unavailable value. |
| AS 0x002 and 0x138 | Median absolute angle difference 3.4°. Offset and reference may differ. |
| AS 0x118 and 0x119 | Torque channels correlate but the magnitudes differ. No calibrated conversion to N·m is established. |
| PU1 0x139 and wheel mean from 0x13A | Mean absolute speed difference 0.113 m/s in a 111,998-pair subset. Zero occurred only on 0x139 in 307 pairs and only on the wheel mean in two. |

## Lane and warning status

**0x322 bit 17 is an unreliable active-steering indicator.** It was high in 1,892 frames, all with lane state 0. All 5,581 frames with lane state 2 had bit 17 clear. The flag instead matched whether 0x323 departure preference was 3 rather than 1 in all 54,873 paired samples. Preference 3 appeared in only two short captures. That association cannot establish a general definition or separate it from another setting.

| 0x322 byte 3 | Frames | Left / right mode | Left / right appearance |
|---|---:|---|---|
| 0x00 | 49,342 | 0 / 0 | 0 / 0 |
| 0x05 | 1,892 | 1 / 1 | 0 / 0 |
| 0x11 | 47 | 1 / 0 | 1 / 0 |
| 0x55 | 3,592 | 1 / 1 | 1 / 1 |

The lane modes can be nonzero while both appearance fields are zero. No observed pair establishes the final screen color. For the center display, all 300 camera reports of 0x323 warning 3 coincided with 0x322 message 7. All 1,331 reports of warning 4 coincided with 0x321 lane message 2 and 0x322 alert 30. These are repeated samples in three warning sequences. See [instrument and center display paths](../systems/displays.md).

## Shared identifiers

Here the comparison is stricter. Each PU1 observation is checked for an identical eight-byte payload on the vehicle side of AS within ±30 ms. Matches are nonexclusive. For the periodic IDs below the window covers the relevant neighboring samples. A match is consistent with shared information. It does not establish a forwarding direction or source address.

| ID | Identical AS payload / PU1 frames | ID | Identical AS payload / PU1 frames |
|---|---:|---|---:|
| 0x040 | 545,123 / 545,220 | 0x048 | 544,968 / 545,063 |
| 0x118 | 272,587 / 272,590 | 0x138 | 272,575 / 272,579 |
| 0x139 | 272,574 / 272,579 | 0x174 | 272,485 / 272,533 |
| 0x328 | 54,518 / 54,519 | 0x32B | 54,934 / 54,947 |
| 0x390 | 58,325 / 58,340 | 0x393 | 54,527 / 54,539 |
| 0x3AC | 60,945 / 60,990 | 0x660 | **0 / 10,906** |
| 0x68D | 4,560 / 4,562 | 0x6BB | 4,647 / 4,653 |

**0x660 is the exception.** Both networks show a period near 500 ms, yet there are no identical payload matches by this criterion. Preserve network identity even when both arbitration ID and nominal rate agree.
