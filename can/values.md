# Value tables

[CAN reference](README.md) · [Cruise signals](cruise.md) · [EyeSight fields](eyesight.md) · [Signal relationships](relationships.md)

Codes are decimal unless marked otherwise. Observed sets in the signal tables refer to traffic at the named network interface. Additional meanings from cockpit interpretation or the community database may exist without an example in that traffic. Preserve unknown values. Identical numbers in different fields have unrelated meanings.

## Transmission

| 0x048 B3 | Range | Support |
|---|---|---|
| 0 | Unclassified | Present |
| 2 / 3 / 4 | Neutral / reverse / park | Present |
| 121 | Drive | Present |
| 137 / 145 / 153 | Manual ratios 1 / 2 / 3 | Database only |
| 161 / 169 / 177 | Manual ratios 4 / 5 / 6 | Database only |

The vehicle is a CVT. Numbered ratios are reported selections. Codes above sixth are unspecified here. The independent 0x049 field does not use this table.

## Parking brake and hold

| PU1 field | Code | Candidate meaning |
|---|---|---|
| 0x32B bits 24–26 | 1 | Released |
| Same | 3 | Applying |
| Same | 2 | Applied |
| Same | 4 | Releasing |
| 0x32B bit 35 | 1 | Applied indication, possible lag relative to phase |
| 0x32B bit 45 | 1 | AVH enabled indication |
| 0x32B bit 46 | 1 | AVH operation indication |
| 0x139 bits 61–63 | 6 | Correlates with the AVH operation indication |
| 0x222 bit 31 | 1 | Adaptive cruise hold, a separate controller state |

The observed phase orders are 1 → 3 → 2 and 2 → 4 → 1. The physical EPB switch position and lamp identity remain unresolved. See [cockpit labels for bits 45–47](../systems/firmware.md#auto-vehicle-hold-indicators) and [agreement and exceptions](relationships.md#brake-and-hold).

## Cruise display

| AS 0x321 field | Codes | Interpretation |
|---|---|---|
| Bits 60–63 | 0 / 1 / 2 / 3 | Ordinary / hold with driver braking / ready / hold, per community definition |
| Bits 28–30 | 0 / 2 / 3 / 4 observed | Selected following gap. This is an ordinal setting, separate from measured distance. |
| Bits 56–59 | 0 through 15 observed | Coarse lead range. No verified no-lead sentinel or saturation threshold. |
| Bits 20–22 | 0 / 2 / 3 observed | No lane message / steering deactivation reminder / lane assistance off |
| Bits 20–22 | 1 / 4 / 5 | Curve / below speed range / above speed range, database only |
| Bits 25–26 | 1 / 2 | Visibility-related / consult manual, database only |
| Bits 16–19 | 2 / 3 / 9 / 10 | Eco / Comfort / Standard / Dynamic announcement, database only |
| Bits 16–19 | 1 / 4 / 5 | Grade-related disengagement / unspecified reason / cruise off, database only |
| Bits 16–19 | 6 / 7 / 8 / 11 | Setting unavailable / braking / EyeSight unavailable / grade prevents setting, database only |

### Acceleration preference

| Profile | 0x322 B7 bits 0–1 | Cabin display level | 0x321 announcement code |
|---|---:|---:|---:|
| Eco | 0 | 1 | 2 |
| Comfort | 1 | 2 | 3 |
| Standard | 2 | 3 | 9 |
| Dynamic | 3 | 4 | 10 |

Comfort and Eco have vehicle-side confirmation including a cockpit selection change. Only Comfort appears in the [CAN captures](inventory.md#coverage). Standard and Dynamic follow the cockpit settings definitions. The announcement column describes an event field that stayed zero in those captures. It cannot replace the retained preference. No acceleration curve or following-distance calibration is specified by these numbers.

## Lane and alert fields

| AS 0x322 field | Codes | Interpretation and limits |
|---|---|---|
| Bits 18–19 | 0 / 1 / 2 | Off / ready / active display state. Code 3 is unresolved. |
| Bits 12–14 | 0 / 1 / 7 | No message / steering reminder / reminder associated with deactivation |
| Bits 12–14 | 6 | Pre-collision braking message, database only |
| Bits 24–25, 26–27 | 0 / 1 observed per side | Candidate lane mode. Generic definitions call the low bit enable and high bit blink. |
| Bits 28–29, 30–31 | 0 / 1 / 2 / 3 | Generic labels off / white / green / orange. Only 0 and 1 observed. Physical colors depend on the rendering path. |

The five-bit alert at bits 32–36 is separate from the three-bit lane message. Sound descriptions are decoder labels. They do not establish sounder location, volume, or that a sound played.

| Alert | Proposed function | Present in camera samples |
|---|---|---|
| 0 | No event | Yes |
| 1 / 2 | Forward collision warning variants | No |
| 3 / 4 / 5 | Throttle management and pre-collision intervention | No |
| 8 / 9 | Traffic light indication / brake-to-hold prompt | No |
| 11 / 12 | Right / left lane departure | No |
| 13 / 14 / 18 | Attention / lead departure / steering attention | No |
| 24 / 26 | General tone / cruise disengagement | No |
| 25 | Lead vehicle change | Yes, 66 frames |
| 27 | Lane assistance deactivation | Yes, 18 frames |
| 28 | Paired chime | Yes, 50 frames |
| 30 | Repeated warning associated with second-stage inactivity | Yes, [second-stage warning](relationships.md#lane-and-warning-status) |

## Center display

| AS 0x323 B2 | Value | Meaning |
|---|---|---|
| Bits 0–1 | 0 / 1 / 3 | Lane departure functions off / warning only / warning plus prevention. Code 2 unresolved. |
| Bit 2 | 1 observed | Pre-collision preference. Active polarity is not established from the constant value. |
| Bits 4–7 | 0 | Default warning dispatch |
| Bits 4–7 | 1 / 2 | First / second pre-collision stage |
| Bits 4–7 | 3 / 4 | First / second driver inactivity stage |
| Bits 4–7 | 5–15 | Same dispatch branch as zero in the two examined cockpit versions. Meaning on other vehicles is unknown. |

A raw nibble of 10 is distinct from code 2 even though their three low bits match. Keep all four bits when interpreting a received value. The internal combination-meter warning field has a different range. See [display behavior](../systems/displays.md).

## Body and climate

| Signal | Values | Interpretation |
|---|---|---|
| 0x390 bit 24 | 0 / 1 | Metric / imperial. Only 1 observed. Wheel and pedal speed remain metric. |
| 0x68D bits 29–31 | 1 | Constant in this configuration. No independent unit transition. |
| 0x390 bits 32–33 | 0 / 1 / 2 / 3 | Unresolved / indicator / warning / off per tentative community labels. Do not infer ambient temperature. |
| 0x2D2 bits 24–25 | 0 / 3 | Both observed. Control selection versus physical A/C operation unresolved. |
| 0x2D2 bits 37–39 | 0 through 6 | Mode values. Outlet assignments are unconfirmed. |
| 0x174 bits 38–39 | 2 / 3 | Stop/start candidate. Code 2 appeared in nine samples only. Engine running state cannot be inferred from this alone. |
