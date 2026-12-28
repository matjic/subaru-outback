# Body, lighting and climate

[CAN reference](README.md) · [Timing](inventory.md) · [Cross-checks](relationships.md) · [Value tables](values.md)

Zero-based payload bits. U = unsigned, S = signed. Width is in bits. Little-endian unless marked BE. Scale multiplies the raw integer. Observed values are raw decimal codes, or the number of distinct values for wider fields. D = community definition, F = cockpit interpretation, C = candidate. [Definitions and limits](README.md#signal-notation).

## 0x228

**Adjacent and approaching traffic** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Adjacent right | 48 | 1 | U | 1 | 0, 1 | D |
| Adjacent left | 49 | 1 | U | 1 | 0, 1 | D |
| Approaching right | 58 | 1 | U | 1 | 0, 1 | D |
| Approaching left | 59 | 1 | U | 1 | 0, 1 | D |

## 0x2D2

**Air conditioning** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| A/C field | 24–25 | 2 | U | 1 | 0, 3 | D |
| Climate mode code | 37–39 | 3 | U | 1 | 0, 1, 2, 3, 4, 5, 6 | D |

The A/C field is two bits wide. Both bits changed together. Codes 1 and 2 remain unclassified. Neither the mode code nor the A/C field confirms compressor operation, cabin temperature or blower speed.

## 0x390

**Instrument indicators** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Display units | 24 | 1 | U | 1 | 1 | D |
| Ice indicator candidate | 32–33 | 2 | U | 1 | 0, 1, 2, 3 | D |
| Front left belt indication | 48 | 1 | U | 1 | 0, 1 | D |
| Left indicator | 50 | 1 | U | 1 | 0, 1 | D |
| Right indicator | 51 | 1 | U | 1 | 0, 1 | D |
| Stop/start indicator | 54 | 1 | U | 1 | 0 | D |

Units code 1 coincides with mph. The ice field used all four encodings. Code 0 is unresolved and the proposed other three labels require independent confirmation. The two indicator fields describe reported flashes rather than the position of the lever.

## 0x3AC

**Openings and lighting** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Front left door open | 32 | 1 | U | 1 | 0 | D |
| Front right door open | 33 | 1 | U | 1 | 0 | D |
| Rear left door open | 34 | 1 | U | 1 | 0 | D |
| Rear right door open | 35 | 1 | U | 1 | 0 | D |
| Liftgate open | 36 | 1 | U | 1 | 0 | D |
| Body brake indication | 54 | 1 | U | 1 | 0, 1 | D |
| Instrument button lighting | 56 | 1 | U | 1 | 0, 1 | D |
| Low beams | 57 | 1 | U | 1 | 0, 1 | D |
| High beams | 58 | 1 | U | 1 | 0 | D |
| Fog lamps | 60 | 1 | U | 1 | 0 | D |
| Wiper indication | 62 | 1 | U | 1 | 0, 1 | D |

All five opening bits stayed clear. The independent door mappings and liftgate polarity therefore remain database assignments. Wiper and lamp indications do not encode switch detents or wipe intervals here.

## 0x68D

**Secondary units report** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis |
|---|---|---:|---|---:|---|---|
| Units candidate | 29–31 | 3 | U | 1 | 1 | D |
