# Harman Kardon amplifier and telematics audio

[Vehicle reference](../README.md) · [Connector index](../README.md#connector-index) · [CAN reference](../can/README.md)

[Signal flow](../diagrams/factory-audio.svg) · [Speaker map](../diagrams/speaker-placement.svg) · [R81](../diagrams/r81.svg) · [R82](../diagrams/r82.svg) · [Terminal lookup](../data/terminals.csv)

| Applicability | Specification |
|---|---|
| Vehicle | U.S. 2022 Outback Limited with Harman Kardon amplifier and telematics data communication module (DCM) |
| Amplifier | Under the front passenger seat. See [factory placement and accessory restrictions](fitment.md#front-seat-equipment). R81 carries eight speaker pairs and primary power. R82 carries inputs, control and accessory power. |
| Terminal notation | Connector ID followed by decimal cavity number. A pair listed as **positive / negative** retains that order through each column. LH and RH refer to vehicle sides facing forward. |
| Electrical limits | Terminal identity and polarity do not specify permissible signal level, common-mode voltage, output topology, current capacity or active mute polarity. Speaker negative terminals have individual conductors. No common audio return is specified. |
| Scope | The amplifier and telematics options determine the wiring. Generic cockpit terminal labels for unamplified cars do not identify the speaker endpoints on this configuration. |

See [replacement amplifier connections](audio-integration.md#harness-tag-cross-reference), [supply distribution](power.md#auto-start-stop-and-audio-supplies) and [mechanical fit](fitment.md).

## Harness identification

[![A-01. CP1, amplifier and speaker wiring through the telematics module](../diagrams/factory-audio.svg)](../diagrams/factory-audio.svg)

| Harness connector | Location or mating connector | Cavity layout |
|---|---|---|
| R81 | Amplifier A, rear harness grid C-3 | 30 positions, rows 1–15 and 16–30 |
| R82 | Amplifier B, rear harness grid C-3 | 24 positions, rows 1–12 and 13–24 |
| R51 | i31, rear harness grid B-2 | 64 positions |
| R52 | i32, rear harness grid B-3 | 48 positions |

Each color belongs to the wire at the named end of a circuit. A slash separates conductors in signal order. For example, **3 red / 2 green** means red at cavity 3 and green at cavity 2. Use the molded cavity numbers or the matching service connector view. Looking into the opposite face reverses the apparent order. Colors repeat within the same plug.

## Cockpit to amplifier

[![A-05. R82 logical cavity index and amplifier input terminals](../diagrams/r82.svg)](../diagrams/r82.svg)

| Function and order | Cockpit end | i32 ↔ R52 cavities | R82 amplifier end |
|---|---|---|---|
| Left audio + / − | i102 2 white / 6 black | 16 / 17 | 3 red / 2 green |
| Right audio + / − | i102 1 red / 5 green | 14 / 15 | 5 black / 4 white |
| Interrupt audio + / − | i103 2 white / 6 orange | 35 / 34 | 15 green / 14 red |
| Main audio shield | i103 4 | 18 | 6 |
| Interrupt audio shield | i103 4 | 36 | 18 |
| Local amplifier CAN H / L | i101 14 blue / 15 brown | 32 / 33 | 8 white / 7 violet |
| Amplifier mute | i101 13 black | 19 | 1 brown |

| Interface | Interpretation |
|---|---|
| Local CAN | The wiring sheet labels this pair TX+ / TX−. The cockpit and amplifier terminal tables identify CAN. Vehicle E/C CAN uses i101 30 / 31 (H / L). The vehicle CAN message catalog does not establish the amplifier protocol. |
| Shields | Both terminate at i103 4 on the cockpit side. Each audio input has its own negative conductor. |
| Audio routing | Two main inputs and a separate interrupt input feed eight output pairs. The wiring does not specify the DSP matrix, gain, crossover points, equalization, channel delay or the destination of each individual prompt. |
| Unassigned cavities | The amplifier terminal table leaves R81 2, 4–7, 17, 19–22 and R82 9–11, 13, 16–17, 19–24 unassigned. No electrical rating is established for these positions. |

## Supply and ground

| Amplifier end | R52 ↔ i32 cavity | Circuit on vehicle side | Reference condition to chassis |
|---|---|---|---|
| R81 1 beige | 11 | Battery feed, light green | Battery voltage continuously |
| R81 16 blue | 12 | Second battery feed, pink | Battery voltage continuously |
| R81 3 black and 18 black | — | Both terminate at GB3 | 0 V |
| R82 12 light green | 31 | ACC, yellow | 11–15 V with ACC on |

## Amplifier outputs

[![A-04. R81 logical cavity index, speaker pairs and supply terminals](../diagrams/r81.svg)](../diagrams/r81.svg)

| Load | R81 + / − | Intermediate cavities + / − | Speaker end + / − | DC resistance at speaker |
|---|---|---|---|---:|
| LH dash corner | 13 brown / 28 gray | R51 ↔ i31 3 / 4, then [DCM](#dcm-and-microphone-paths) | i198 4 blue / 3 pink | 3.05–4.65 Ω |
| RH dash corner | 9 pink / 24 violet | R51 ↔ i31 1 / 2, then DCM | i197 4 light green / 3 brown | 3.05–4.65 Ω |
| Dash center | 10 blue / 25 beige | R52 ↔ i32 5 / 6 | i196 **2 light green / 1 yellow** | 6.16–9.24 Ω |
| LH front door | 11 light green / 26 blue | R52 ↔ i32 3 / 4, then i30 ↔ Df12 5 / 6 | Df58 1 violet / 2 gray | 4.0–6.0 Ω |
| RH front door | 12 brown / 27 pink | R52 ↔ i32 1 / 2, then i29 ↔ Df11 3 / 4 | Df57 1 violet / 2 gray | 4.0–6.0 Ω |
| LH rear door | 14 sky blue / 29 green | R60 ↔ L21 1 / 2, then L56 ↔ Dr2 12 / 6 | Dr46 1 brown / 2 white | 2.6–4.4 Ω |
| RH rear door | 15 white / 30 red | R56 ↔ Dr1 12 / 6 | Dr45 1 brown / 2 white | 2.6–4.4 Ω |
| LH cargo woofer | 8 sky blue / 23 red | R60 ↔ L21 5 / 6 | L135 1 sky blue / 2 red | 2.75–4.75 Ω |

| Identification | Interpretation |
|---|---|
| R81 pair alignment | Add 15 to the positive cavity number to identify the matching negative cavity. The two positions share a column in the service connector view. |
| Front door body wiring | Between i32 and the door junction, LH uses violet / gray and RH uses blue / white. Both door harnesses use violet / gray at the speakers. |
| Rear door body wiring | LH retains sky blue / green through L21 to L56. RH uses white / red to R56. Both door harnesses use brown / white at the speakers. |
| DC resistance | Service range for the individual speaker assembly at the listed terminals. Nominal AC impedance and minimum allowable amplifier load cannot be derived from this range alone. A reading from R81 can include the DCM on the corner channels. |

## DCM and microphone paths

The DCM can request cockpit mute and use the corner speakers and microphone for emergency calls. Each corner has separate input and output terminals on i106. The center channel runs directly from the amplifier through the harness junction.

| Dash circuit | From i31 to DCM input + / − | DCM output + / − | Speaker + / − |
|---|---|---|---|
| LH | i106 9 green / 1 orange | i106 10 blue / 2 pink | i198 4 / 3 |
| RH | i106 11 red / 3 yellow | i106 12 light green / 4 brown | i197 4 / 3 |

**Amplified variant without telematics.** The separate factory harness drawing carries green / orange directly from i31 to i198 4 / 3 and red / yellow to i197 4 / 3. The telematics-equipped harness above routes those colors to the DCM inputs.

| Function | Source | Destination |
|---|---|---|
| Telematics mute | i105 19 light green | Cockpit i101 38 light green, distinct from amplifier mute at i101 13 |
| Microphone 1 signal / return to cockpit | DCM i106 5 green / 13 orange | Cockpit i101 17 green / 18 orange |
| DCM USB, VBUS / ground / D+ / D− | Cockpit Ad1 2 red / 1 black / 3 green / 4 white | DCM Ad18 3 red / 2 black / 1 green / 4 white |

| Roof circuit | Microphone side color | Rf3 ↔ Rf11 cavity | Between junctions | Rf2 ↔ i52 cavity | Module end |
|---|---|---|---|---|---|
| Mic 1 signal | White | 7 | Green | 3 | DCM i106 6 violet |
| Mic 1 return | Black | 16 | Red | 4 | DCM i106 14 sky blue |
| Mic 1 supply from DCM | Red | 5 | Yellow | 5 | DCM i106 8 gray, labeled 5 V |
| Mic 2 signal | Blue | 6 | Pink | 14 | Cockpit i101 20 blue |
| Mic 2 return | Yellow | 15 | Blue | 15 | Cockpit i101 21 red |
| Mic 2 detect | Green | 14 | Light green | 13 | Cockpit i101 19 white |

## Mechanical and acoustic reference

[![A-03. Speaker locations and amplifier position in plan view](../diagrams/speaker-placement.svg)](../diagrams/speaker-placement.svg)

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
| Same publication, Wiring System, Audio and Navigation WI-89148 and rear harness connector list (Wiring System PDF p. 469) | Amplified variant without telematics and harness grid locations |
| Same publication, Cockpit Control Diagnostics, electrical terminal references for i101, R81 and R82 (amplifier ET-11212, pp. 18–20) | Supply conditions, amplifier signals and unused cavities |
| Same publication, Entertainment and Monitoring, front and rear speaker inspection and Outback woofer inspection, ET-11209 for mounting | DC ranges and enclosure location |
| Subaru 2020 Legacy/Outback platform technical introduction, printed pp. 12-6 and 12-55 | Nominal Harman Kardon component sizes and emergency call routing |
| [2022 Outback Limited speaker catalog](https://www.subarupartsdeal.com/parts-list/2022-subaru-outback--2_5l_h4-limited/body_electronics/audio_parts_speaker.html?diagram=B16-862-03) · [Crutchfield Outback equipment overview](https://www.crutchfield.com/learn/2020-2025-subaru-outback.html) | Assembly identification and mounting context |
