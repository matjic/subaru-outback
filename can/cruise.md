# Cruise and brake states

[CAN reference](README.md) · [Timing](inventory.md) · [Cross-checks](relationships.md) · [Value tables](values.md)

Zero-based payload bits. U = unsigned, S = signed. Width is in bits. Little-endian unless marked BE. Scale multiplies the raw integer. Observed values are raw decimal codes, or the number of distinct values for wider fields. D = community definition, F = cockpit interpretation, C = candidate. [Definitions and limits](README.md#signal-notation).

## 0x146

**Cruise switch report** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Main switch | 42 | 1 | U | 1 | 0, 1 | D |
| SET / decrease | 43 | 1 | U | 1 | 0, 1 | D |
| RES / increase | 44 | 1 | U | 1 | 0, 1 | D |

The Main switch is a momentary report. The retained cruise mode is on 0x240 and 0x241. A SET or RES report cannot distinguish a physical switch closure from a downstream report of the same function. The [camera switch inputs](../hardware/camera.md) are analog.

## 0x220

**EyeSight brake status** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Brake pressure demand, counts | 16–31 | 16 | U | 1 | 377 distinct | D |
| Emergency braking state | 32–35 | 4 | U | 1 | 0 | D |
| Cruise brake lamp indication | 36 | 1 | U | 1 | 0, 1 | D |
| Brake fault | 37 | 1 | U | 1 | 0 | D |
| Cruise braking | 38 | 1 | U | 1 | 0, 1 | D |
| Cruise engagement | 39 | 1 | U | 1 | 0, 1 | D |

Only emergency braking state 0 was present. The nonzero emergency-state labels in generic databases have no positive validation on this vehicle. No hydraulic pressure unit or actuation response is specified.

## 0x221

**Following and switch data** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Cruise fault | 15 | 1 | U | 1 | 0 | D |
| Longitudinal demand, counts | 16–28 | 13 | U | 1 | 1,743 distinct | D |
| Lead following | 32 | 1 | U | 1 | 0, 1 | D |
| Low-speed following flag | 33 | 1 | U | 1 | 0, 1 | D |
| Temporary disable candidate | 34 | 1 | U | 1 | 0, 1 | D |
| Braking indication | 36 | 1 | U | 1 | 0, 1 | D |
| Distance range change candidate | 37 | 1 | U | 1 | 0, 1 | D |
| Cruise-associated parking brake | 38 | 1 | U | 1 | 0, 1 | D |
| Near distance, m (nominal) | 40–47 | 8 | U | 0.019607 | 218 distinct | D |
| Cancel indication | 56 | 1 | U | 1 | 0, 1 | D |
| SET indication | 57 | 1 | U | 1 | 0, 1 | D |
| RES indication | 58 | 1 | U | 1 | 0, 1 | D |

The nominal near-distance scale is about 1/51 metre per count. Zero, saturation and absence of a lead vehicle need separate validity evidence. The flag at bit 38 can be clear with the parking brake applied. See [hold relationships](relationships.md#brake-and-hold). Button indications are a different report from 0x146.

## 0x222

**Cruise and hold feedback** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Cruise fault | 15 | 1 | U | 1 | 0 | D |
| Cruise speed demand, rpm-like | 16–28 | 13 | U | 1 | 2,657 distinct | D |
| Cruise engagement | 29 | 1 | U | 1 | 0, 1 | D |
| Brake lamp indication | 30 | 1 | U | 1 | 0, 1 | D |
| Cruise hold | 31 | 1 | U | 1 | 0, 1 | D |

## 0x240

**Cruise availability** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Main enabled | 40 | 1 | U | 1 | 0, 1 | D |
| Cruise engaged | 41 | 1 | U | 1 | 0, 1 | D |

Main enabled describes availability. Engaged describes cruise operation. Neither field reports physical switch closure, current steering assistance or a posted limit.

## 0x241

**Cruise target and state** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Clutch label, unverified on CVT | 47 | 1 | U | 1 | 0 | D |
| Cruise target, display units | 51…48 then 63…56 | 12 | U BE | 1 | 23 distinct | D |
| Main enabled | 54 | 1 | U | 1 | 0, 1 | D |
| Cruise engaged | 55 | 1 | U | 1 | 0, 1 | D |

**Big-endian target.** The low nibble of B6 supplies the upper four bits, followed by all of B7. The low nibble was zero in every sample. These data cannot distinguish the 12-bit community definition from an eight-bit value plus adjacent fields. Bits 54 and 55 are separate flags. The numeric display unit was mph on this configuration. See [cruise relationships](relationships.md#cruise).

## 0x32B

**Parking brake and AVH candidates** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Parking brake phase | 24–26 | 3 | U | 1 | 1, 2, 3, 4 | C |
| Applied indication | 35 | 1 | U | 1 | 0, 1 | C |
| AVH selected | 45 | 1 | U | 1 | 0, 1 | C |
| AVH holding | 46 | 1 | U | 1 | 0, 1 | C |

The phase, applied indication and AVH fields are **candidates** with independent support of varying strength. A dashboard lamp, a switch input and actual brake torque are different signals. Never infer a secure stop from these bits alone. See [phase meanings](values.md#parking-brake-and-hold).
