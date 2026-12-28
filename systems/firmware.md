# Denso CP1 software identification

[Vehicle reference](../README.md) · [Instrument and center displays](displays.md) · [Cockpit connectors](../hardware/cockpit.md) · [EyeSight CAN](../can/eyesight.md)

**Application** — U.S. 2022 Outback, non-Wilderness, Denso Gen 4 CP1 HIGH with 11.6-inch center display and built-in navigation. HIGH identifies the head unit. The Limited trim name and the screen size alone do not establish this configuration.

## Version domains

| Identifier | Component | Interpretation |
|---|---|---|
| FB1SHM… | HIGH main system (MSOC) | Overall cockpit software version. The version screen reports this family under Settings → General → System Information → Software Version. |
| FB1SHX… | QNX | Instrument graphics, meter communication and vehicle settings |
| FB1SHL… | Linux | Center display views, media applications and navigation services |
| FB1SHV… | Vehicle processor (VCPU) | Separate version from the main system. FB1SHV070-380 occurs alongside multiple main-system releases. |
| 02.26.09 | Audio signal processor (DSP) | Version listed for the 2022 HIGH configuration in the August 2026 bulletin. It does not identify the external Harman Kardon amplifier. |
| GA9FTB0001, communication version 107 | Combination meter identity reported by the cockpit | Separate controller. The communication version does not specify serial speed, message length or cockpit release. |

## Known HIGH combinations

A blank component entry means that the mapping is unknown. The table identifies versions and does not specify supported upgrade paths.

| MSOC | QNX | Linux | Distribution or release |
|---|---|---|---|
| FB1SHM131-180 | — | — | RC2208 · 2022-10-28 |
| FB1SHM141-280 | — | — | RC2212 · 2023-03-10 |
| FB1SHM151-270 | FB1SHX141-201 | FB1SHL151-240 | Over-the-air configuration reported by the vehicle |
| FB1SHM151-380 | FB1SHX151-307 | FB1SHL151-308 | RC2304 · 2023-10-27 |
| FB1SHM161-480 | FB1SHX161-401 | FB1SHL161-402 | RC2404 · 2024-10-01 |
| FB1SHM171-580 | — | — | Listed as an earlier version in the 2022 model-year table |
| FB1SHM181-680 | — | — | RC2504 · 2026-05-11 |

The over-the-air transition from FB1SHM141-280 to FB1SHM151-270 changed Linux and retained QNX FB1SHX141-201. Keep main-system and component identifiers as separate compatibility fields. Matching the first three numeric digits of the MSOC version cannot establish a match for the instrument software.

## Compatibility boundaries

| Area | RC2304 and RC2404 HIGH | Limits of applicability |
|---|---|---|
| Instrument graphics | Identical renderer and meter decoder. The same 520 published display fields include 13 EyeSight drawing inputs and one distinct instrument warning state. | Does not establish identical software in FB1SHX141-201, RC2504 or the separate combination meter. |
| Vehicle settings | Same 14 EyeSight-related signal descriptions, cruise profile mapping and center warning dispatch. Two descriptions share the sonar failure bits. | Shared definitions can cover equipment absent from a particular car. |
| Lane guidance | Same ordinary lane style selection for each side | Physical colors, priority overrides and upstream conversion remain unverified. |
| Navigation | Same speed and unit interface to instrument graphics | Regional icon selection and data freshness affect the displayed result. |

For the 2022 RC2504 release, FB1SMM181-580 identifies MID and FB1SBM181-580 identifies BASE. Wilderness HIGH uses F51XHM181-880. None of these identifiers denotes the non-Wilderness HIGH application.

## Auto Vehicle Hold indicators

The RC2304 and RC2404 HIGH cockpit software names three adjacent fields in [0x32B](../can/cruise.md#0x32b). Byte and bit numbers start at zero. The labels below preserve the original spelling.

| Payload bit | QNX component | Signal label | Interpretation |
|---|---|---|---|
| 45 (B5 bit 5) | `system_setting` | `EPB32B_5_5_AVH_ON_LAMP` | AVH enabled indication. It can remain set between stops. |
| 46 (B5 bit 6) | `system_setting` | `EPB32B_5_6_AVH_FUNC_ON_LUMP` | AVH operation indication. It tracked [hold code 6](../can/relationships.md#brake-and-hold). |
| 47 (B5 bit 7) | `stc` | `EPB32B_5_7_AVH_ACTIVE` | Unresolved. It stayed high through both setting and operation changes in one capture. |

Subaru distinguishes the standby and operation lights in U2570BE, pp. 7-22–7-23. Figure NC-03421 on p. 12-58 lists EPB and AVH operation light information on CAN without assigning payload bits. The software labels support the first two interpretations. A specific lamp, physical switch position and [brake force](brakes.md#brake-hold-and-parking) cannot be determined from the labels alone.

## Sources

- Subaru [15-261-20R, 2022 software table](https://static.nhtsa.gov/odi/tsbs/2026/MC-11036823-0001.pdf#page=18) and [release history](https://static.nhtsa.gov/odi/tsbs/2026/MC-11036823-0001.pdf#page=32), revision 2026-08-31.
- Component identifiers and interface relationships are specific to the displayed configurations. The bulletin lists main-system releases and selected peripheral versions, without a full QNX and Linux cross-reference.
