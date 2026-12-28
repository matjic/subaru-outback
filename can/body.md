# Body, lighting and climate

[CAN reference](README.md) · [Timing](inventory.md) · [Cross-checks](relationships.md) · [Value tables](values.md)

Zero-based payload bits. U = unsigned, S = signed. Width is in bits. Little-endian unless marked BE. Scale multiplies the raw integer. Observed values are raw decimal codes, or the number of distinct values for wider fields. D = community definition, F = cockpit interpretation, C = candidate. [Definitions and limits](README.md#signal-notation).

## 0x228

**Adjacent and approaching traffic** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side) · DBC **BSD_RCTA**

[![0x228 Adjacent and approaching traffic payload layout on advanced safety vehicle side](../diagrams/bits/as-vehicle-0x228.svg)](../diagrams/bits/as-vehicle-0x228.svg)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
|---|---|---:|---|---:|---|---|---|
| Adjacent right | 48 | 1 | U | 1 | 0, 1 | D | R_ADJACENT |
| Adjacent left | 49 | 1 | U | 1 | 0, 1 | D | L_ADJACENT |
| Approaching right | 58 | 1 | U | 1 | 0, 1 | D | R_APPROACHING |
| Approaching left | 59 | 1 | U | 1 | 0, 1 | D | L_APPROACHING |

## 0x2D2

**Air conditioning** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1) · DBC **AC_State**

[![0x2D2 Air conditioning payload layout on power unit 1](../diagrams/bits/pu1-0x2D2.svg)](../diagrams/bits/pu1-0x2D2.svg)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
|---|---|---:|---|---:|---|---|---|
| A/C field | 24–25 | 2 | U | 1 | 0, 3 | D | AC_ON |
| Climate mode code | 37–39 | 3 | U | 1 | 0, 1, 2, 3, 4, 5, 6 | D | AC_Mode |

The A/C field is two bits wide. Both bits changed together. Codes 1 and 2 remain unclassified. Neither the mode code nor the A/C field confirms compressor operation, cabin temperature or blower speed.

## 0x390

**Instrument indicators** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side) · DBC **Dashlights**

[![0x390 Instrument indicators payload layout on advanced safety vehicle side](../diagrams/bits/as-vehicle-0x390.svg)](../diagrams/bits/as-vehicle-0x390.svg)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
|---|---|---:|---|---:|---|---|---|
| Display units | 24 | 1 | U | 1 | 1 | D | UNITS |
| Ice indicator candidate | 32–33 | 2 | U | 1 | 0, 1, 2, 3 | D | ICY_ROAD |
| Front left belt indication | 48 | 1 | U | 1 | 0, 1 | D | SEATBELT_FL |
| Left indicator | 50 | 1 | U | 1 | 0, 1 | D | LEFT_BLINKER |
| Right indicator | 51 | 1 | U | 1 | 0, 1 | D | RIGHT_BLINKER |
| Stop/start indicator | 54 | 1 | U | 1 | 0 | D | STOP_START |

Units code 1 coincides with mph. The ice field used all four encodings. Code 0 is unresolved and the proposed other three labels require independent confirmation. The two indicator fields describe reported flashes rather than the position of the lever.

## 0x3AC

**Openings and lighting** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side) · DBC **BodyInfo**

[![0x3AC Openings and lighting payload layout on advanced safety vehicle side](../diagrams/bits/as-vehicle-0x3AC.svg)](../diagrams/bits/as-vehicle-0x3AC.svg)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
|---|---|---:|---|---:|---|---|---|
| Front left door open | 32 | 1 | U | 1 | 0 | D | DOOR_OPEN_FL |
| Front right door open | 33 | 1 | U | 1 | 0 | D | DOOR_OPEN_FR |
| Rear left door open | 34 | 1 | U | 1 | 0 | D | DOOR_OPEN_RL |
| Rear right door open | 35 | 1 | U | 1 | 0 | D | DOOR_OPEN_RR |
| Liftgate open | 36 | 1 | U | 1 | 0 | D | DOOR_OPEN_TRUNK |
| Body brake indication | 54 | 1 | U | 1 | 0, 1 | D | BRAKE |
| Instrument button lighting | 56 | 1 | U | 1 | 0, 1 | D | DASH_BTN_LIGHTS |
| Low beams | 57 | 1 | U | 1 | 0, 1 | D | LOWBEAM |
| High beams | 58 | 1 | U | 1 | 0 | D | HIGHBEAM |
| Fog lamps | 60 | 1 | U | 1 | 0 | D | FOG_LIGHTS |
| Wiper indication | 62 | 1 | U | 1 | 0, 1 | D | WIPERS |

All five opening bits stayed clear. The independent door mappings and liftgate polarity therefore remain database assignments. Wiper and lamp indications do not encode switch detents or wipe intervals here.

## 0x68D

**Secondary units report** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side) · DBC **Dash_State**

[![0x68D Secondary units report payload layout on advanced safety vehicle side](../diagrams/bits/as-vehicle-0x68D.svg)](../diagrams/bits/as-vehicle-0x68D.svg)

| Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
|---|---|---:|---|---:|---|---|---|
| Units candidate | 29–31 | 3 | U | 1 | 1 | D | Units |
