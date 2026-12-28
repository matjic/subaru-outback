# Instrument and center display interfaces

[Vehicle reference](../README.md) · [Cockpit connectors](../hardware/cockpit.md) · [EyeSight CAN](../can/eyesight.md) · [Software versions](firmware.md)

**Scope** — U.S. 2022 Outback with CP1 HIGH. The internal display behavior below applies to the RC2304 and RC2404 packages. CAN identifiers and internal display identifiers belong to separate namespaces.

## Signal paths

| Source | Destination | Interface | Information |
|---|---|---|---|
| EyeSight stereo camera | Central gateway | Advanced Safety CAN | Assistance states, warnings and settings |
| Central gateway | Combination meter controller | Body CAN | Vehicle information available to the meter. The exact forwarding and transformation of each EyeSight field is unresolved. |
| Central gateway | Cockpit controller | External connection CAN (E/C) | Vehicle settings and center display inputs |
| Combination meter controller | Cockpit meter service | Serial communication (UART) | Meter status and display data |
| QNX meter software | QNX instrument renderer | Internal publish/subscribe service | Vehicle graphics, warnings, posted limit and icon selection |
| Cockpit controller | Instrument panel display | LVDS | Rendered image |
| Cockpit controller | Center information display (CID) | Separate display link | Touchscreen image, including vehicle menus and center warning views |

The combination meter controller and the instrument renderer have different responsibilities. The serial connection supplies data for rendering. The video connection carries pixels. A CAN field that resembles a renderer input may have been translated, filtered or combined with other data before it reaches the renderer.

## Center warning selection

The cockpit uses **0x323, byte 2, bits 4–7** (absolute bits 20–23). Numbering starts at byte 0 and bit 0 is the least significant bit. The following values are decimal.

| Value | Center view selected | Relationship to other signals |
|---|---|---|
| 0 | Default handling | No dedicated stage selected by this field |
| 1 | Pre-collision stage 1 | Separate view from stage 2 |
| 2 | Pre-collision stage 2 | Separate view from stage 1 |
| 3 | Driver inactivity stage 1 | Can coincide with lane reminder message 7 on 0x322 |
| 4 | Driver inactivity stage 2 | Can coincide with lane message 2 on 0x321 and alert 30 on 0x322 while lane centering returns to Ready |
| 5–15 | Same dispatch branch as 0 | Preserve the four-bit value for interpretation. No individual meaning established. |

A three-bit decoder would alias 9–12 to 1–4. Code 4 can accompany steering deactivation and still request a second-stage warning. A view request alone does not establish the visible duration, audible alert or outcome of display priority arbitration.

The instrument panel has a **separate warning input**. Its decoder accepts values 0, 1 and 2 and retains the previous state for out-of-range input. No one-to-one correspondence with the center display codes is established.

## Instrument graphics

The meter decoder supplies 13 drawing bytes to the instrument renderer. These describe internal state. The table identifies candidate relationships by function, without assuming a byte-for-byte copy from camera CAN.

| Instrument function | Candidate CAN source | Interpretation |
|---|---|---|
| Following distance selection | 0x321 byte 3 | Discrete display level. Separate from a measured lead-vehicle range. |
| Cruise target and presentation | 0x321 bytes 4–5 | Two presentation bits and a numeric target. A retained target can exist while cruise is disengaged. |
| Vehicle silhouettes and assistance indicators | 0x321 bytes 6–7 and 0x322 byte 2 | Multiple display conditions depend on combined flags. |
| Left and right lane boundaries | 0x322 byte 3 | Structure matches two mode bits and two appearance bits per side. The upstream translation is unconfirmed. |
| Lane style modifier | Unresolved | One additional internal flag can alter the ordinary rendering path. No unique camera signal has been established. |

### Lane style selection

The ordinary rendering path has a mode and an appearance input for each side. The **candidate** byte 3 mapping on 0x322 pairs bits 0–1 with 4–5 on the left and 2–3 with 6–7 on the right. The following numbers are internal style indices, with no verified physical color assignment.

| Appearance | Mode 0 | Mode 1 | Mode 2 | Mode 3 |
|---|---:|---|---:|---:|
| 0 | 5 | 4 | 4 | 5 |
| 1 | 5 | 0 or 3 depending on the modifier | 0 | 5 |
| 2 | 5 | 2 | 2 | 5 |
| 3 | 5 | 1 | 1 | 5 |

Mode 2 also sets a separate flag. Modes 0 and 3 ignore the appearance input on this path. Higher-priority display logic may bypass the selection. A change in a lane appearance field therefore does not guarantee a visible change.

## Posted speed limit

| Layer | Representation | Meaning for a consumer |
|---|---|---|
| Linux navigation | Speed and unit | Both are required to interpret the limit. |
| QNX meter service | Unknown value −1 maps to 0 | Zero represents unavailable data on this path. |
| QNX meter publication | Numeric limit and regional sign style | The number can remain suppressed during a Linux restart and until a fresh navigation update arrives. |
| Instrument renderer | 16-bit number and 8-bit icon selector | These widths apply inside the renderer. They do not specify CAN field widths. |

The factory posted limit is distinct from actual vehicle speed and from the cruise target in 0x241 and 0x321. The internal navigation route can supply the instrument panel without exposing a numerical limit on camera CAN. No verified numerical posted-limit field is available at the EyeSight connector. A blank sign may reflect missing data or display state.

## Interface references

Subaru [Technical Information System](https://techinfo.subaru.com/), 2022 Legacy/Outback G2610BE revision 037, EyeSight system topology, combination meter diagnostics ET-11230 and cockpit controller communications. Internal software behavior is scoped to the [identified CP1 HIGH versions](firmware.md).
