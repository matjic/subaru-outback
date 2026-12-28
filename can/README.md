# CAN receive specification

[Outback interfaces](../README.md) · [Message inventory](inventory.md) · [Signal relationships](relationships.md) · [Value tables](values.md)

| Interface | Network | High / low at stereo camera | Receiver configuration |
|---|---|---|---|
| AS | Advanced Safety | Rf21 1 / 2 | Classical CAN, 500 kbit/s |
| PU1 | Power Unit 1 | Rf21 10 / 9 | Classical CAN, 500 kbit/s |

The rates are working receiver settings supported by 54,658 controller status samples. CAN FD and bit-rate switching were disabled. This does not specify sample point, oscillator tolerance or the rates on the other [vehicle networks](../hardware/networks.md). The cockpit amplifier's local CAN link is a different interface.

## Message groups

| Reference | IDs with field definitions |
|---|---|
| [Powertrain, steering and motion](motion.md) | 002, 040, 048, 049, 118, 119, 11A, 138, 139, 13A, 13B, 13C, 174 |
| [Cruise and braking](cruise.md) | 146, 220, 221, 222, 240, 241, 32B |
| [EyeSight and instruments](eyesight.md) | 121, 122, 22A, 321, 322, 323, 325 |
| [Body, lighting and climate](body.md) | 228, 2D2, 390, 3AC, 68D |
| [Complete observed inventory](inventory.md) | Includes unassigned IDs, network, timing and integrity coverage |
| [Code meanings](values.md) | Gear, hold, cruise, warnings, lane appearance and driver settings |
| [Cross-signal relationships](relationships.md) | Shared data, exceptions, validity and differences between similar fields |

## Signal notation

| Property | Convention |
|---|---|
| Frame identity | Network plus arbitration ID. IDs are hexadecimal. Codes and pin numbers are decimal unless marked 0x. |
| Format | The listed traffic uses standard 11-bit identifiers, eight data bytes and no CAN FD fields. |
| Bytes | B0 is the first payload byte. B7 is the last. |
| Bits | Each byte uses least significant bit zero. Absolute bit 0 is B0 bit 0. Absolute bit 23 is B2 bit 7. Ranges include both ends. |
| Little-endian | A field starts at the lowest listed bit. Sign extension uses the field width, before applying scale. |
| BE | The first listed byte or group is the most significant. The explicit group order overrides the normal range convention. |
| U / S | Unsigned / signed two's complement. All listed offsets are zero. A negative scale reverses sign. |
| Scale | Engineering value = raw integer × scale. A raw code, flag or bin has no implied physical unit. |
| Observed | A set of values seen at the named network observation point. A single value is neither a default nor a list of all legal values. |
| Basis D | Field definition from the [community database](../sources.md). Semantics can vary with model or equipment. |
| Basis F | The cockpit software interprets this field. The software versions examined are listed under [firmware](../systems/firmware.md). |
| Basis C | Candidate field inferred from timing or co-variation. Do not use to determine safe control state. |

## Integrity

**Profile A** applies only to marked rows in the [inventory](inventory.md). B0 is the low eight bits of the sum of the two numerical ID bytes and B1 through B7. This is a payload check separate from the CAN link CRC. The low nibble of B1 generally advances modulo 16. Its upper nibble may contain application data. The integrity byte matched in all 10,336,642 samples across 49 identifiers with this profile, including observations on both sides of the camera link. Counter continuity is measured separately.

**0x002** uses an alternate layout. Its three-bit counter occupies B3 bits 1–3. The normal B0 rule would discard valid angle samples. Other unmarked IDs have no integrity convention established here.

## Timing and validity

The timing reference includes six captures from one U.S. vehicle, 95 recording segments and 10,947,584 valid receive observations below 0x700. Transmit records, software echoes and rejection reports are excluded. The car had an inline recorder. Advanced Safety vehicle-side and camera-side labels identify observation points, not additional vehicle networks. PU1 was shared. Traffic visible at a receiver is not in itself proof of the sending ECU or unmodified factory behavior.

The signal tables select one observation point per ID. Comparisons between networks preserve both. Intervals never cross a capture boundary. Startup and counter breaks are retained. Receive batching and scheduling affect sub-millisecond ordering. A median period is not a manufacturer timeout. Keep the last valid timestamp separate from a numeric zero, and identify stale or missing data explicitly.

This reference describes received traffic. It provides no vehicle transmit procedure, diagnostic access sequence or safe operating authority. Reserved fields, unobserved states and arbitration between controllers remain unspecified.

## Functional endpoints

The table associates messages with vehicle functions. The arbitration ID does not contain a source address. Physical ECU ownership and the gateway routing policy are unresolved unless independently indicated.

| Reports | Functional domain | Data consumer or related interface |
|---|---|---|
| 0x040, 0x048, 0x049 | Engine and CVT | Powertrain status and gear presentation |
| 0x002, 0x118, 0x119, 0x11A | Steering angle and electric power steering | Vehicle motion and steering state |
| 0x138–0x13C | Dynamics, brake and wheel measurements | Vehicle motion and driver input state |
| 0x146, 0x221 | Cruise switch processing | Related to the two analog EyeSight steering-wheel channels |
| 0x220–0x222, 0x240–0x241 | Adaptive cruise and powertrain | Longitudinal state, hold and target presentation |
| 0x228 | Blind-spot and rear cross-traffic system | Left and right proximity indications |
| 0x321–0x323, 0x325 | Driver assistance | Cockpit settings and warning interpretation. Exact meter translation is unresolved. |
| 0x390, 0x3AC | Instrument and body electronics | Units, openings, lights and wipers |

## Isolated decoding examples

Examples use individual fields rather than complete frames. They illustrate representation only. The rest of the message, source, integrity and freshness must be evaluated separately.

| Field | Input | Result |
|---|---|---|
| 0x002 angle | B0 = 0xFF, B1 = 0x9C | Big-endian signed −100, scaled to −10° |
| 0x11A angle | Bits 24–40 contain 0x1FC18 | Signed 17-bit −1,000, scaled to +10° |
| 0x13A right front | Extracted unsigned value 1,000 | 57 km/h, approximately 15.83 m/s |
| 0x241 target | Low nibble of B6 = 0, B7 = 0x19 | 25 in display units. Flags in B6 do not contribute to the number. |
| 0x321 presentation | B5 = 0x19 with bit 35 set and bit 36 clear | Retained 25, no active presentation. Check 0x240 independently. |
| 0x323 warning | B2 = 0x34 | Warning 3, pre-collision preference bit set, departure preference 0 |
