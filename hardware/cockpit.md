# Cockpit electrical interfaces

[Vehicle reference](../README.md) · [Connector index](../README.md#connector-index) · [CAN reference](../can/README.md)

U.S. 2022 Outback Limited with Denso CP1 HIGH navigation, Harman Kardon amplifier and telematics. The cockpit control module (CCM) is the electronics unit. The center information display (CID) is the touchscreen assembly. The combination meter is the instrument cluster.

A designation such as **i101–30** means cavity 30 on connector i101. Numbers refer to connector markings, independent of viewing direction. Paired pins in a row correspond in order. Tables describe electrical endpoints, omitting intermediate connectors unless indicated. A shared signal name does not establish a splice, a protocol or a permissible load.

## Power and vehicle network

| CCM terminal | Circuit | Other endpoint or source | Electrical interpretation |
|---|---|---|---|
| i102–3 | Ignition input | Interior fuse box 8 | 11–15 V with ignition on |
| i102–4 | Backup supply | Start-stop supply circuit | 11–15 V continuously |
| i102–9 | Direct battery supply | Interior fuse box 37 | 11–15 V continuously |
| i102–7 | Power ground | Ground point GR | Chassis reference for the three checks above |
| i101–8 | Reverse indication | Back-up lamp circuit | Discrete signal, separate from camera video |
| i101–30 / 31 | External connection CAN, network J | Vehicle network | High / low |
| i101–14 / 15 | Amplifier communication, CAN2 | Amplifier R82–8 / 7 | High / low, a distinct pair from network J |

Voltage ranges are service check values. They do not specify transient tolerance, fuse capacity or accessory current allowance. The amplifier configuration uses i102–1, 2, 5 and 6 for signals to the external amplifier. Direct speaker labels from a generic head-unit pin list can be misleading here.

## Display and instrument cluster

| Link | CCM | Peer | Electrical role |
|---|---|---|---|
| Meter video | Ad4–1 | Meter Ad16–1 | Shielded meter data link, LVDS function |
| Meter serial | i101–5 | Meter i97–12 | UART2 |
| CID video | Ad8–1 / 2 / 3 | CID Ad12–1 / 2 / 3 | Data − / data + / ground |
| CID serial | Ad9–8 | CID Ad11–1 | UART2 |
| CID feeds | Ad9–1 / 3 | CID Ad11–4 / 8 | Backup / ignition |
| CID illumination | Ad9–4 / 5 | CID Ad11–3 / 7 | Positive / negative |
| CID ground | Ad9–2 | CID Ad11–5 | Supply return |
| Bluetooth | Ad5–1 | CID Ad14–1 | Bluetooth antenna path |
| Wi-Fi | Ad6–1 | CID Ad13–1 | Wi-Fi antenna path |

Both serial connections carry the UART2 designation. Each terminates at its own CCM pin. Meter diagnostic B1502 concerns warning communication between the instrument and center display systems. The wiring alone leaves baud rate, logic levels, direction, framing and the detailed video transport unspecified.

## Steering-wheel media and phone controls

Two passive resistor networks share a return. The controls route through the steering roll connector to the CCM. The EyeSight switches use a separate interface.

| Circuit | Switch side Sg21 | Fixed side i95 | CCM i101 |
|---|---:|---:|---:|
| Seek and volume | 6 | 14 | 9 |
| Source, phone and voice | 12 | 7 | 10 |
| Common signal return | 2 | 10 | 12 |

| Switch assembly resistance to terminal 2 | Terminal 6 function | Terminal 12 function |
|---|---|---|
| Approximately 100 kΩ | Idle | Idle |
| Below 1 Ω | Seek forward | Source |
| Approximately 330 Ω | Seek back | Answer call |
| Approximately 1 kΩ | Volume up | End call |
| Approximately 3.11 kΩ | Volume down | Voice |

These are component-level resistances for individual button states. The idle value is finite. Connected voltages, ADC thresholds, debounce times and simultaneous button combinations are unspecified. Switch assembly pins 10 and 11 are illumination positive and negative.

## Instrument-panel media port

| Function | CCM | Instrument-panel input assembly |
|---|---|---|
| USB accessory supply / return | i101–6 / 4 | i223–5 / 1 |
| Data + / − | Ad2–3 / 4 | Ad51–1 / 4 |
| Analog left / right | i101–34 / 33 | i223–8 / 7 |
| Analog return | i101–32 | i223–3 |
| Plug detection | i101–35 | i223–4 |

The accessory supply designation does not establish a USB voltage or charging rating. The differential data wires use a separate connector from the analog audio channels.

## Telematics and microphones

| Function | CCM | Telematics DCM or roof connection |
|---|---|---|
| DCM data + / − | Ad1–3 / 4 | DCM Ad18–1 / 4 |
| DCM VBUS / ground | Ad1–2 / 1 | DCM Ad18–3 / 2 |
| Microphone 1 signal / return | i101–17 / 18 | DCM i106–5 / 13 |
| DCM mute | i101–38 | DCM i105–19 |
| Microphone 2 signal / return / detection | i101–20 / 21 / 19 | Roof interface i52–14 / 15 / 13 |

The other roof microphone circuit connects i52–3, 4 and 5 to DCM i106–6, 14 and 8 respectively for microphone signal, ground and the 5 V microphone supply. DCM mute and amplifier mute are separate circuits.

## Rear camera variants

The image path depends on front-view monitor equipment. This is a separate camera system from the forward-facing EyeSight stereo pair.

| Rear camera function | Liftgate Db37 | Without front-view monitor | With front-view monitor |
|---|---:|---|---|
| Video data | 4 | CCM i101–28 | Camera controller B79–14 |
| Video return | 3 | CCM i101–29 | Camera controller B79–13 |
| Camera supply | 2 | CCM i101–27 | Camera controller B79–5 |
| Camera ground | 1 | CCM i101–26 | Camera controller B79–25 |

With the front-view monitor, the camera controller sends NTSC + / − from B79–7 / 27 to CCM i101–28 / 29. The camera power and ground then originate at the camera controller. Terminal numbers do not establish the camera's rated supply voltage.

## Antenna and optional disc interfaces

| Function | CCM | Remote connection |
|---|---|---|
| AM/FM main / secondary | An41–2 / 1 | Antenna amplifier through An25–3 / 1 |
| Antenna amplifier power | i102–8 | R105–2 |
| Satellite radio | An42–1 | Satellite antenna An63–2 |
| Navigation GPS | An43–1 | GPS antenna An64–3 |
| Optional CD data + / − | Ad3–3 / 4 | Deck Ad17–3 / 4 |
| Optional CD VBUS / return | Ad3–2 / 1 | Deck Ad17–2 / 1 |

The optional deck has a separate battery feed at i104–1 through interior fuse 30 and ground at i104–2. Connector listings alone do not establish that a deck or its harness is fitted.

## Reference locations

| Subject | [Subaru Technical Information System](https://techinfo.subaru.com/) · 2022 Legacy/Outback G2610BE, revision 037 |
|---|---|
| Amplified build with telematics | Wiring System, Audio and Navigation System, option 4, sheets 4a and 4c–4h. Drawing IDs WI-89151, WI-89153, WI-89154, WI-89155, WI-92151, WI-89157 and WI-89158 |
| Camera routing | Wiring System, Rearview Camera System, Outback configurations 3 and 4 |
| Power and connector assignments | Cockpit Control diagnostics, CCM input/output specifications, terminal tables for i101, i102 and Ad9 |
| Meter serial connection | Combination Meter diagnostics, B1502, IDI10544 |
| Steering control resistance | Entertainment & Monitoring, Switches and Harness, satellite switch assembly, ET-10873 |
