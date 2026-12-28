# Powertrain, steering and motion

[CAN reference](README.md) · [Timing](inventory.md) · [Cross-checks](relationships.md) · [Value tables](values.md)

Zero-based payload bits. U = unsigned, S = signed. Width is in bits. Little-endian unless marked BE. Scale multiplies the raw integer. Observed values are raw decimal codes, or the number of distinct values for wider fields. D = community definition, F = cockpit interpretation, C = candidate. [Definitions and limits](README.md#signal-notation).

**Map key** — F01, F02 and subsequent labels identify fields within one report. SUM marks the checksum and CTR the rolling counter. See [integrity rules and exceptions](README.md#integrity).

## 0x002

**Steering angle A** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side) · DBC **Steering**

[![0x002 Steering angle A payload layout on advanced safety vehicle side](../diagrams/bits/as-vehicle-0x002.svg)](../diagrams/bits/as-vehicle-0x002.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Steering angle, degrees | B0 then B1 | 16 | S BE | 0.1 | 9,173 distinct | D | Steering_Angle |

The first byte is the high byte of the angle. The three-bit counter at bits 25–27 wraps after 7. The community definition assigns B4 to an integrity field. Profile A does not apply. The vehicle-side counter had 29 discontinuities in 546,299 adjacent pairs. The checksum convention is unresolved here.

## 0x040

**Engine and pedal demand** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side) · DBC **Throttle**

[![0x040 Engine and pedal demand payload layout on advanced safety vehicle side](../diagrams/bits/as-vehicle-0x040.svg)](../diagrams/bits/as-vehicle-0x040.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Engine speed, rpm | 16–28 | 13 | U | 1 | 2,382 distinct | D | Engine_RPM |
| F02 | Neutral indication | 31 | 1 | U | 1 | 0, 1 | D | Neutral |
| F03 | Accelerator pedal, counts | 32–39 | 8 | U | 1 | 202 distinct | D | Throttle_Pedal |
| F04 | Cruise contribution, counts | 40–47 | 8 | U | 1 | 162 distinct | D | Throttle_Cruise |
| F05 | Combined demand, counts | 48–55 | 8 | U | 1 | 205 distinct | D | Throttle_Combo |
| F06 | Off-pedal state, unresolved | 60–63 | 4 | U | 1 | 0, 4, 8, 12, 13, 14, 15 | D | Off_Accel |

## 0x048

**Range and shaft speed** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side) · DBC **Transmission**

[![0x048 Range and shaft speed payload layout on advanced safety vehicle side](../diagrams/bits/as-vehicle-0x048.svg)](../diagrams/bits/as-vehicle-0x048.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Selector / gear code | 24–31 | 8 | U | 1 | 0, 2, 3, 4, 121 | D | Gear |
| F02 | Rotational speed, rpm (shaft unresolved) | 40–54 | 15 | U | 1 | 3,070 distinct | D | RPM |

[Range codes](values.md#transmission) apply to this field only. Code 0 is unclassified. The second speed field and engine speed on 0x040 have different distributions.

## 0x049

**CVT report** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1) · DBC **CVT**

[![0x049 CVT report payload layout on power unit 1](../diagrams/bits/pu1-0x049.svg)](../diagrams/bits/pu1-0x049.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Transmission state, raw (not a gear ordinal) | 24–31 | 8 | U | 1 | 81 distinct | D | CVT_Gear |

The 81 distinct values rule out treating this byte as just P, R, N, D and six numbered ratios. No verified physical conversion is available.

## 0x118

**Steering feedback B** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1) · DBC **Steering_Torque_2**

[![0x118 Steering feedback B payload layout on power unit 1](../diagrams/bits/pu1-0x118.svg)](../diagrams/bits/pu1-0x118.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | EPS output estimate B, scaled counts | 13–23 | 11 | S | -10 | 907 distinct | D | Steer_Torque_Output |
| F02 | Torque sensor B, tentative | 45–55 | 11 | S | -1 | 199 distinct | D | Steer_Torque_Sensor |
| F03 | Steering activity candidate | 61 | 1 | U | 1 | 0, 1 | D | Steering_Active |
| F04 | Steering disabled candidate | 63 | 1 | U | 1 | 0, 1 | D | Steering_Disabled |

The community definition for the sensor channel yields different magnitudes from 0x119. Torque units and zero points remain uncalibrated. Bit 61 changes much more often than lane-centering state. It is unsuitable as a stand-alone engagement indicator.

## 0x119

**Steering feedback A** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side) · DBC **Steering_Torque**

[![0x119 Steering feedback A payload layout on advanced safety vehicle side](../diagrams/bits/as-vehicle-0x119.svg)](../diagrams/bits/as-vehicle-0x119.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | EPS fault 1 | 12 | 1 | U | 1 | 0 | D | Steer_Error_1 |
| F02 | Torque sensor A, signed counts | 16–26 | 11 | S | -1 | 515 distinct | D | Steer_Torque_Sensor |
| F03 | EPS fault 2 | 28 | 1 | U | 1 | 0 | D | Steer_Error_2 |
| F04 | EPS warning | 29 | 1 | U | 1 | 0, 1 | D | Steer_Warning |
| F05 | Steering angle, degrees | 32–47 | 16 | S | -0.0217 | 20,260 distinct | D | Steering_Angle |
| F06 | EPS output estimate A, scaled counts | 48–58 | 11 | S | -10 | 1,032 distinct | D | Steer_Torque_Output |

**Possible startup sentinel.** The raw angle word 0x8000 occurred in 104 samples at the beginning of two captures. It scales to +711.0656° while 0x11A reported 0° and bits 12, 28 and 29 were clear. Preserve the raw word and treat validity as unresolved in this condition. The fault flags alone do not detect it. See [angle agreement](relationships.md#steering).

## 0x11A

**Fine steering angle** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side) · DBC **Steering_2**

[![0x11A Fine steering angle payload layout on advanced safety vehicle side](../diagrams/bits/as-vehicle-0x11A.svg)](../diagrams/bits/as-vehicle-0x11A.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Steering angle, degrees | 24–40 | 17 | S | -0.01 | 27,626 distinct | D | Steering_Angle |

The sign bit is bit 40, the low bit of B5. Limiting this field to the first 16 bits can change both sign and range. A signed integer of −1,000 corresponds to +10° under this convention.

## 0x138

**Angle and brake channels** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1) · DBC **Brake_Pressure_L_R**

[![0x138 Angle and brake channels payload layout on power unit 1](../diagrams/bits/pu1-0x138.svg)](../diagrams/bits/pu1-0x138.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Steering angle, degrees | 16–31 | 16 | S | -0.1 | 8,030 distinct | D | Steering_Angle |
| F02 | Brake channel A, counts | 48–55 | 8 | U | 1 | 197 distinct | D | Brake_1 |
| F03 | Brake channel B, counts | 56–63 | 8 | U | 1 | 196 distinct | D | Brake_2 |

The two brake channels lack verified side assignments and pressure units. A shared name for steering angle does not establish the same reference or zero point as 0x002.

## 0x139

**Pedal and speed** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1) · DBC **Brake_Pedal**

[![0x139 Pedal and speed payload layout on power unit 1](../diagrams/bits/pu1-0x139.svg)](../diagrams/bits/pu1-0x139.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Vehicle speed, km/h | 16–27 | 12 | U | 0.05625 | 1,947 distinct | D | Speed |
| F02 | Brake lamps | 34 | 1 | U | 1 | 0, 1 | D | Brake_Lights |
| F03 | Brake pedal, counts | 36–47 | 12 | U | 1 | 122 distinct | D | Brake_Pedal |
| F04 | Hold comparison state | 61–63 | 3 | U | 1 | 1, 2, 3, 4, 6 | C | — |

The speed and brake-pedal fields use different units. State bits 61–63 had values 1, 2, 3, 4 and 6. Value 6 is associated with the [active hold candidate](relationships.md#brake-and-hold). No assignment is established here for the remaining codes.

## 0x13A

**Individual wheel speeds** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1) · DBC **Wheel_Speeds**

[![0x13A Individual wheel speeds payload layout on power unit 1](../diagrams/bits/pu1-0x13A.svg)](../diagrams/bits/pu1-0x13A.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Right front, km/h | 12–24 | 13 | U | 0.057 | 1,926 distinct | D | FR |
| F02 | Right rear, km/h | 25–37 | 13 | U | 0.057 | 1,923 distinct | D | RR |
| F03 | Left rear, km/h | 38–50 | 13 | U | 0.057 | 1,923 distinct | D | RL |
| F04 | Left front, km/h | 51–63 | 13 | U | 0.057 | 1,923 distinct | D | FL |

The four fields are contiguous across byte boundaries in the order right front, right rear, left rear, left front. A raw count of 1,000 corresponds to 57 km/h. All four channels are in km/h even with the cluster set to mph.

## 0x13B

**Acceleration** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1) · DBC **G_Sensor**

[![0x13B Acceleration payload layout on power unit 1](../diagrams/bits/pu1-0x13B.svg)](../diagrams/bits/pu1-0x13B.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Lateral acceleration, m/s² | 48–55 | 8 | S | -0.1 | 45 distinct | D | Lateral |
| F02 | Longitudinal acceleration, m/s² | 56–63 | 8 | S | -0.1 | 75 distinct | D | Longitudinal |

## 0x13C

**Brake indications** · Power Unit 1 · [Timing and frame counts](inventory.md#power-unit-1) · DBC **Brake_Status**

[![0x13C Brake indications payload layout on power unit 1](../diagrams/bits/pu1-0x13C.svg)](../diagrams/bits/pu1-0x13C.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Assistance braking indication | 58 | 1 | U | 1 | 0, 1 | D | ES_Brake |
| F02 | Brake switch indication | 62 | 1 | U | 1 | 0, 1 | D | Brake |

## 0x174

**Stop/start state** · Advanced Safety · vehicle side · [Timing and frame counts](inventory.md#advanced-safety-vehicle-side) · DBC **Engine_Stop_Start**

[![0x174 Stop/start state payload layout on advanced safety vehicle side](../diagrams/bits/as-vehicle-0x174.svg)](../diagrams/bits/as-vehicle-0x174.svg)

| Key | Signal | Bits | Width | Type | Scale | Observed raw | Basis | DBC signal |
| --- |---|---|---:|---|---:|---|---|---|
| F01 | Stop/start state | 38–39 | 2 | U | 1 | 2, 3 | D | STOP_START_STATE |
