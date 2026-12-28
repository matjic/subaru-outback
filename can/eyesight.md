# EyeSight and instrument data

[CAN reference](README.md) · [Timing](inventory.md) · [Cross-checks](relationships.md) · [Value tables](values.md)

Zero-based payload bits. U = unsigned, S = signed. Width is in bits. Little-endian unless marked BE. Scale multiplies the raw integer. Observed values are raw decimal codes, or the number of distinct values for wider fields. D = community definition, F = cockpit interpretation, C = candidate. [Definitions and limits](README.md#signal-notation).

**Map key** — F01, F02 and subsequent labels identify fields within one report. SUM marks the checksum and CTR the rolling counter. See [integrity rules and exceptions](README.md#integrity).

## 0x121

**Assistance status** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side) · DBC **ES_STATIC_2**

[![0x121 Assistance status payload layout on advanced safety camera side](../diagrams/bits/as-camera-0x121.svg)](../diagrams/bits/as-camera-0x121.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Cruise fault indication | 18 | 1 | U | 1 | 0 | D | Cruise_Fault |

## 0x122

**Lateral request report** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side) · DBC **ES_LKAS**

[![0x122 Lateral request report payload layout on advanced safety camera side](../diagrams/bits/as-camera-0x122.svg)](../diagrams/bits/as-camera-0x122.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Steering request magnitude, signed counts | 16–28 | 13 | S | -1 | 3,760 distinct | D | LKAS_Output |
| F02 | Request present | 29 | 1 | U | 1 | 0, 1 | D | LKAS_Request |

## 0x22A

**High beam assist** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side) · DBC **ES_HighBeamAssist**

[![0x22A High beam assist payload layout on advanced safety camera side](../diagrams/bits/as-camera-0x22A.svg)](../diagrams/bits/as-camera-0x22A.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | High beam assist available | 13 | 1 | U | 1 | 0, 1 | D | HBA_Available |

## 0x321

**Cruise display** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side) · DBC **ES_DashStatus**

[![0x321 Cruise display payload layout on advanced safety camera side](../diagrams/bits/as-camera-0x321.svg)](../diagrams/bits/as-camera-0x321.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Pre-collision braking off | 12 | 1 | U | 1 | 0, 1 | D+F | PCB_Off |
| F02 | Lane departure warning off | 13 | 1 | U | 1 | 0, 1 | D | LDW_Off |
| F03 | Cruise message | 16–19 | 4 | U | 1 | 0 | D | Cruise_State_Msg |
| F04 | Lane system message | 20–22 | 3 | U | 1 | 0, 2, 3 | D | LKAS_State_Msg |
| F05 | Temporary suspension | 24 | 1 | U | 1 | 0 | D | Cruise_Soft_Disable |
| F06 | Cruise status reason | 25–26 | 2 | U | 1 | 0 | D | Cruise_Status_Msg |
| F07 | Following gap selection | 28–30 | 3 | U | 1 | 0, 2, 3, 4 | D | Cruise_Distance |
| F08 | Conventional cruise | 32 | 1 | U | 1 | 0 | D | Conventional_Cruise |
| F09 | Inactive target display | 35 | 1 | U | 1 | 0, 1 | D | Cruise_Disengaged_Dash |
| F10 | Active target display | 36 | 1 | U | 1 | 0, 1 | D | Cruise_Activated_Dash |
| F11 | Cruise target, display units | 40–47 | 8 | U | 1 | 23 distinct | D | Cruise_Set_Speed |
| F12 | EyeSight failure indication | 48 | 1 | U | 1 | 0 | D+F | Cruise_Fault |
| F13 | Main enabled | 49 | 1 | U | 1 | 0, 1 | D | Cruise_On |
| F14 | Own vehicle symbol | 50 | 1 | U | 1 | 1 | D | Display_Own_Car |
| F15 | Brake lamps | 51 | 1 | U | 1 | 0, 1 | D | Brake_Lights |
| F16 | Following indication | 52 | 1 | U | 1 | 0, 1 | D | Car_Follow |
| F17 | Far range bin | 56–59 | 4 | U | 1 | 0–15 | D | Far_Distance |
| F18 | Cruise display state | 60–63 | 4 | U | 1 | 0, 1, 2, 3 | D | Cruise_State |

The following-gap setting and far range are different fields. A 5 m step is suggested by the generic range definition, but the published bins leave a gap and have uncertain endpoints. Preserve the raw bin. The button preference at 0x322 and the event message here use different code spaces. [Cruise display states](values.md#cruise-display).

## 0x322

**Lane display and settings** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side) · DBC **ES_LKAS_State**

[![0x322 Lane display and settings payload layout on advanced safety camera side](../diagrams/bits/as-camera-0x322.svg)](../diagrams/bits/as-camera-0x322.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Lane warning message | 12–14 | 3 | U | 1 | 0, 1, 7 | D | LKAS_Alert_Msg |
| F02 | Lane display flag | 17 | 1 | U | 1 | 0, 1 | D | LKAS_ACTIVE |
| F03 | Lane centering state | 18–19 | 2 | U | 1 | 0, 1, 2 | D | LKAS_Dash_State |
| F04 | Reverse speed menu candidate | 23 | 1 | U | 1 | 0 | D | Backward_Speed_Limit_Menu |
| F05 | Left mode low bit | 24 | 1 | U | 1 | 0, 1 | D | LKAS_Left_Line_Enable |
| F06 | Left mode high bit | 25 | 1 | U | 1 | 0 | D | LKAS_Left_Line_Light_Blink |
| F07 | Right mode low bit | 26 | 1 | U | 1 | 0, 1 | D | LKAS_Right_Line_Enable |
| F08 | Right mode high bit | 27 | 1 | U | 1 | 0 | D | LKAS_Right_Line_Light_Blink |
| F09 | Left appearance | 28–29 | 2 | U | 1 | 0, 1 | D | LKAS_Left_Line_Visible |
| F10 | Right appearance | 30–31 | 2 | U | 1 | 0, 1 | D | LKAS_Right_Line_Visible |
| F11 | Alert event | 32–36 | 5 | U | 1 | 0, 25, 27, 28, 30 | D | LKAS_Alert |
| F12 | Start-related preference | 48–49 | 2 | U | 1 | 0 | F | — |
| F13 | Lane-related preference | 51 | 1 | U | 1 | 0 | F | — |
| F14 | ACC response preference | 56–57 | 2 | U | 1 | 1 | F | — |

The low and high mode bits are conventionally interpreted as enable and blink. The two-bit grouping is an alternative supported by the instrument renderer. The high bits did not change in these samples. Neither interpretation establishes a displayed color. See [lane codes](values.md#lane-and-alert-fields) and [display interfaces](../systems/displays.md).

## 0x323

**Center warnings and settings** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side) · DBC **ES_Infotainment**

[![0x323 Center warnings and settings payload layout on advanced safety camera side](../diagrams/bits/as-camera-0x323.svg)](../diagrams/bits/as-camera-0x323.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Lane color modifier candidate | 12–15 | 4 | U | 1 | 0 | D | LKAS_Blue_Lines |
| F02 | Departure preference | 16–17 | 2 | U | 1 | 1, 3 | F | — |
| F03 | Pre-collision preference | 18 | 1 | U | 1 | 1 | F | — |
| F04 | Center display warning | 20–23 | 4 | U | 1 | 0, 3, 4 | F | LKAS_State_Infotainment (partial) |

B2 contains separate fields. Preserve all four high bits for the [center warning](values.md#center-display). Bit 23 was clear in every sample, so traffic alone cannot distinguish a three-bit decoder. The four-bit interpretation comes from the two cockpit builds. The modifier in B1 stayed zero.

## 0x325

**Sonar and reverse braking** · Advanced Safety · camera side · [Timing and frame counts](inventory.md#advanced-safety-camera-side) · DBC **ES_STATIC_1**

[![0x325 Sonar and reverse braking payload layout on advanced safety camera side](../diagrams/bits/as-camera-0x325.svg)](../diagrams/bits/as-camera-0x325.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Automatic brake preference | 12 | 1 | U | 1 | 1 | F | — |
| F02 | Sonar preference | 13 | 1 | U | 1 | 1 | F | — |
| F03 | Reverse automatic braking off | 16 | 1 | U | 1 | 0, 1 | F | — |
| F04 | Sonar suspension | 18–19 | 2 | U | 1 | 0 | F | — |
| F05 | Sonar failure (two aliases) | 20–21 | 2 | U | 1 | 0 | F | — |

The cockpit uses two names for the same two failure bits. There is only one wire field at bits 20–21. The reverse automatic braking off indication was high in 103 frames. The other listed fields were constant. An off indication is distinct from a sonar fault.
