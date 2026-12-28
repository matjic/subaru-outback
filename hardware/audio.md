# Harman Kardon amplifier and telematics audio

[Vehicle reference](../README.md) · [Connector index](../README.md#connector-index) · [CAN reference](../can/README.md)

| Applicability | Specification |
|---|---|
| Vehicle | U.S. 2022 Outback Limited with Harman Kardon amplifier and telematics data communication module (DCM) |
| Amplifier | Under front passenger seat. R81 carries eight speaker pairs and primary power. R82 carries inputs, control and accessory power. |
| Terminal notation | Connector ID followed by decimal cavity number. A pair listed as **positive / negative** retains that order through each column. LH and RH refer to vehicle sides facing forward. |
| Electrical limits | Terminal identity and polarity do not specify permissible signal level, common-mode voltage, output topology, current capacity or active mute polarity. Speaker negative terminals have individual conductors. No common audio return is specified. |
| Scope | The amplifier and telematics options determine the wiring. Generic cockpit terminal labels for unamplified cars do not identify the speaker endpoints on this configuration. |

## Cockpit to amplifier

| Function | Cockpit terminals | Intermediate i32 ↔ R52 cavities | Amplifier terminals | Pair order |
|---|---|---|---|---|
| Left audio | i102 2 / 6 | 16 / 17 | R82 3 / 2 | + / − |
| Right audio | i102 1 / 5 | 14 / 15 | R82 5 / 4 | + / − |
| Interrupt audio | i103 2 / 6 | 35 / 34 | R82 15 / 14 | + / − |
| Main audio shield | i103 4, shared shield reference | 18 | R82 6 | Shield |
| Interrupt audio shield | i103 4, shared shield reference | 36 | R82 18 | Shield |
| Local amplifier CAN | i101 14 / 15 | 32 / 33 | R82 8 / 7 | H / L |
| Amplifier mute | i101 13 | 19 | R82 1 | Discrete line |

| Related interface | Distinction |
|---|---|
| Vehicle E/C CAN | i101 30 / 31 (H / L). Separate from the local amplifier pair. The vehicle CAN message catalog does not establish the amplifier protocol. |
| Audio routing | Two main inputs and a separate interrupt input feed eight output pairs. The wiring does not specify the DSP matrix, gain, crossover points, equalization, channel delay or the destination of each individual prompt. |
| R82 unused in this configuration | 9–11, 13, 16–17 have no assigned function in the amplifier terminal list. |

## Supply and ground

| Terminal | Circuit | Reference condition |
|---|---|---|
| R81 1 | Battery supply via R52 ↔ i32 cavity 11 | Battery voltage continuously |
| R81 16 | Second battery supply via R52 ↔ i32 cavity 12 | Battery voltage continuously |
| R81 3 and 18 | Power grounds to GB3 | 0 V relative to chassis |
| R82 12 | Accessory supply via R52 ↔ i32 cavity 31 | 11–15 V with ACC on |
| R81 2, 4–7, 17, 19–22 | No assigned function in the amplifier terminal list | No electrical rating established |

## Amplifier outputs

| Load | R81 + / − | Intermediate pair(s) + / − | Speaker connector + / − | DC resistance at speaker |
|---|---|---|---|---:|
| LH dash corner | 13 / 28 | R51 ↔ i31 3 / 4, then DCM | i198 4 / 3 | 3.05–4.65 Ω |
| RH dash corner | 9 / 24 | R51 ↔ i31 1 / 2, then DCM | i197 4 / 3 | 3.05–4.65 Ω |
| Dash center | 10 / 25 | R52 ↔ i32 5 / 6 | i196 **2 / 1** | 6.16–9.24 Ω |
| LH front door | 11 / 26 | R52 ↔ i32 3 / 4, then i30 ↔ Df12 5 / 6 | Df58 1 / 2 | 4.0–6.0 Ω |
| RH front door | 12 / 27 | R52 ↔ i32 1 / 2, then i29 ↔ Df11 3 / 4 | Df57 1 / 2 | 4.0–6.0 Ω |
| LH rear door | 14 / 29 | R60 ↔ L21 1 / 2, then L56 ↔ Dr2 12 / 6 | Dr46 1 / 2 | 2.6–4.4 Ω |
| RH rear door | 15 / 30 | R56 ↔ Dr1 12 / 6 | Dr45 1 / 2 | 2.6–4.4 Ω |
| LH cargo woofer | 8 / 23 | R60 ↔ L21 5 / 6 | L135 1 / 2 | 2.75–4.75 Ω |

| Interpretation | Constraint |
|---|---|
| DC resistance | Service range for the individual speaker assembly at the listed terminals. Nominal AC impedance and minimum allowable amplifier load cannot be derived from this range alone. |
| Polarity | The center speaker uses terminal 2 for positive. The door speakers and cargo woofer use terminal 1 for positive. Wire colors can change across inline connectors. |
| Dash corners | Both channels pass through the DCM. A resistance measurement from the amplifier end can include other circuitry. |

## DCM and microphone paths

| Function | Input or upstream connection | DCM terminals | Output or downstream connection |
|---|---|---|---|
| LH corner + / − | R81 13 / 28 | i106 input 9 / 1, output 10 / 2 | i198 4 / 3 |
| RH corner + / − | R81 9 / 24 | i106 input 11 / 3, output 12 / 4 | i197 4 / 3 |
| Telematics mute | DCM mute output | i105 19 | Cockpit i101 38, distinct from amplifier mute at i101 13 |
| Microphone 1, signal / return | Roof junction Rf3 ↔ Rf11 7 / 16, then Rf2 ↔ i52 3 / 4 | i106 input 6 / 14, output 5 / 13 | Cockpit i101 17 / 18 |
| Microphone supply | DCM microphone supply | i106 8, labeled 5 V | Rf2 ↔ i52 5, then Rf3 ↔ Rf11 5 |
| Microphone 2, signal / return / detect | Rf3 ↔ Rf11 6 / 15 / 14, then Rf2 ↔ i52 14 / 15 / 13 | Direct to cockpit | i101 20 / 21 / 19 |
| DCM USB, VBUS / ground / D+ / D− | Cockpit Ad1 2 / 1 / 3 / 4 | Ad18 3 / 2 / 1 / 4 | Dedicated cockpit–DCM link |
| Emergency voice function | The DCM can request cockpit mute and use the dash-corner speaker paths and microphone. | Both left and right output paths are relevant. | There is no documented direct amplifier-to-corner bypass in this configuration. |

## Mechanical and acoustic reference

| Position | Nominal assembly | Fit constraint |
|---|---|---|
| Front doors | 7 × 10 in woofers | Window and regulator travel constrain rear depth. |
| Dash corners | 80 mm and 25 mm coaxial elements per side | One input pair per assembly, routed through the DCM. |
| Dash center | 80 mm driver | Dedicated amplifier pair. |
| Rear doors | 170 mm full-range drivers | Trim and glass clearance are separate from nominal driver size. |
| Cargo quarter | 200 mm woofer, nominal 10 L molded enclosure, assembly 86301AN74A | Left cargo trim behind wheel arch. Four enclosure mounts do not define the driver bolt pattern. Net acoustic volume, flange clearance, opening diameter and moving clearance at the grille are unspecified. |

## Reference locators

| Source | Scope |
|---|---|
| [Subaru Technical Information System](https://techinfo.subaru.com/), 2022 G2610BE rev. 037, Wiring System, Audio and Navigation, WI-89151 through WI-89155 | Amplified vehicle with telematics, terminal polarity, inline connectors and local CAN distinction |
| Same publication, Cockpit Control Diagnostics, electrical terminal references for i101, R81 and R82 | Supply conditions, amplifier signals and unused cavities |
| Same publication, Entertainment and Monitoring, front and rear speaker inspection and Outback woofer inspection, ET-11209 for mounting | DC ranges and enclosure location |
| Subaru 2020 Legacy/Outback platform technical introduction, printed pp. 12-6 and 12-55 | Nominal Harman Kardon component sizes and emergency call routing |
| [2022 Outback Limited speaker catalog](https://www.subarupartsdeal.com/parts-list/2022-subaru-outback--2_5l_h4-limited/body_electronics/audio_parts_speaker.html?diagram=B16-862-03) · [Crutchfield Outback equipment overview](https://www.crutchfield.com/learn/2020-2025-subaru-outback.html) | Assembly identification and mounting context |
