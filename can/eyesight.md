# EyeSight and instrument data

[CAN reference](README.md) · [Timing](inventory.md) · [Cross-checks](relationships.md) · [Value tables](values.md)

Zero-based payload bits. U = unsigned, S = signed. Width is in bits. Little-endian unless marked BE. Scale multiplies the raw integer. Observed values are raw decimal codes, or the number of distinct values for wider fields. D = community definition, F = cockpit interpretation, C = candidate. [Definitions and limits](README.md#signal-notation).

## 0x121

**Assistance status** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Cruise fault indication | 18 | 1 | U | 1 | 0 | D |

## 0x122

**Lateral request report** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Steering request magnitude, signed counts | 16–28 | 13 | S | -1 | 3,760 distinct | D |
| Request present | 29 | 1 | U | 1 | 0, 1 | D |

## 0x22A

**High beam assist** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| High beam assist available | 13 | 1 | U | 1 | 0, 1 | D |

## 0x321

**Cruise display** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Pre-collision braking off | 12 | 1 | U | 1 | 0, 1 | D+F |
| Lane departure warning off | 13 | 1 | U | 1 | 0, 1 | D |
| Cruise message | 16–19 | 4 | U | 1 | 0 | D |
| Lane system message | 20–22 | 3 | U | 1 | 0, 2, 3 | D |
| Temporary suspension | 24 | 1 | U | 1 | 0 | D |
| Cruise status reason | 25–26 | 2 | U | 1 | 0 | D |
| Following gap selection | 28–30 | 3 | U | 1 | 0, 2, 3, 4 | D |
| Conventional cruise | 32 | 1 | U | 1 | 0 | D |
| Inactive target display | 35 | 1 | U | 1 | 0, 1 | D |
| Active target display | 36 | 1 | U | 1 | 0, 1 | D |
| Cruise target, display units | 40–47 | 8 | U | 1 | 23 distinct | D |
| EyeSight failure indication | 48 | 1 | U | 1 | 0 | D+F |
| Main enabled | 49 | 1 | U | 1 | 0, 1 | D |
| Own vehicle symbol | 50 | 1 | U | 1 | 1 | D |
| Brake lamps | 51 | 1 | U | 1 | 0, 1 | D |
| Following indication | 52 | 1 | U | 1 | 0, 1 | D |
| Far range bin | 56–59 | 4 | U | 1 | 0–15 | D |
| Cruise display state | 60–63 | 4 | U | 1 | 0, 1, 2, 3 | D |

The following-gap setting and far range are different fields. A 5 m step is suggested by the generic range definition, but the published bins leave a gap and have uncertain endpoints. Preserve the raw bin. The button preference at 0x322 and the event message here use different code spaces. [Cruise display states](values.md#cruise-display).

## 0x322

**Lane display and settings** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Lane warning message | 12–14 | 3 | U | 1 | 0, 1, 7 | D |
| Lane display flag | 17 | 1 | U | 1 | 0, 1 | D |
| Lane centering state | 18–19 | 2 | U | 1 | 0, 1, 2 | D |
| Reverse speed menu candidate | 23 | 1 | U | 1 | 0 | D |
| Left mode low bit | 24 | 1 | U | 1 | 0, 1 | D |
| Left mode high bit | 25 | 1 | U | 1 | 0 | D |
| Right mode low bit | 26 | 1 | U | 1 | 0, 1 | D |
| Right mode high bit | 27 | 1 | U | 1 | 0 | D |
| Left appearance | 28–29 | 2 | U | 1 | 0, 1 | D |
| Right appearance | 30–31 | 2 | U | 1 | 0, 1 | D |
| Alert event | 32–36 | 5 | U | 1 | 0, 25, 27, 28, 30 | D |
| Start-related preference | 48–49 | 2 | U | 1 | 0 | F |
| Lane-related preference | 51 | 1 | U | 1 | 0 | F |
| ACC response preference | 56–57 | 2 | U | 1 | 1 | F |

The low and high mode bits are conventionally interpreted as enable and blink. The two-bit grouping is an alternative supported by the instrument renderer. The high bits did not change in these samples. Neither interpretation establishes a displayed color. See [lane codes](values.md#lane-and-alert-fields) and [display interfaces](../systems/displays.md).

## 0x323

**Center warnings and settings** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Lane color modifier candidate | 12–15 | 4 | U | 1 | 0 | D |
| Departure preference | 16–17 | 2 | U | 1 | 1, 3 | F |
| Pre-collision preference | 18 | 1 | U | 1 | 1 | F |
| Center display warning | 20–23 | 4 | U | 1 | 0, 3, 4 | F |

B2 contains separate fields. Preserve all four high bits for the [center warning](values.md#center-display). Bit 23 was clear in every sample, so traffic alone cannot distinguish a three-bit decoder. The four-bit interpretation comes from the two cockpit builds. The modifier in B1 stayed zero.

## 0x325

**Sonar and reverse braking** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Automatic brake preference | 12 | 1 | U | 1 | 1 | F |
| Sonar preference | 13 | 1 | U | 1 | 1 | F |
| Reverse automatic braking off | 16 | 1 | U | 1 | 0, 1 | F |
| Sonar suspension | 18–19 | 2 | U | 1 | 0 | F |
| Sonar failure (two aliases) | 20–21 | 2 | U | 1 | 0 | F |

The cockpit uses two names for the same two failure bits. There is only one wire field at bits 20–21. The reverse automatic braking off indication was high in 103 frames. The other listed fields were constant. An off indication is distinct from a sonar fault.
