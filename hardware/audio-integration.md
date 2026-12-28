# Factory head unit with replacement amplifier

[Vehicle reference](../README.md) · [Factory terminals and speaker loads](audio.md) · [Mechanical fit](fitment.md) · [Cockpit inputs](cockpit.md)

[Replacement diagram](../diagrams/amplifier-replacement.svg) · [Adapter table](../data/adapter.csv)

**Application** — U.S. 2022 Outback Limited with factory Harman Kardon amplifier, CP1 HIGH navigation and telematics. This page describes the interfaces for a specific supported amplifier family. Channel plans are design examples. Vehicle-specific tuning, speaker compatibility and retained functions require independent checks on the installed equipment.

> [!WARNING]
> Subaru warns against installing non-genuine accessories, including aftermarket amplifiers, under the front passenger seat because they could interfere with the passenger airbag system. See the [2022 Outback owner’s manual, p. 88](https://cdn.dealereprocess.org/cdn/servicemanuals/subaru/2022-outback.pdf#page=94).

The factory Harman Kardon amplifier and harness are under that seat. The replacement example below identifies the harness connections and DSP channels. Choose a separate mounting location and account for the cable length to the factory harness. See [front seat equipment](fitment.md#front-seat-equipment).

## Signal boundaries

| Path | Source and destination | Integration requirement |
|---|---|---|
| Program audio | Cockpit to original amplifier, separate left and right pairs | Preserve both signal conductors per channel. The shield is a separate circuit. |
| Interrupt audio | Cockpit to original amplifier, dedicated pair | Preserve the interrupt path. A stereo music check alone will miss a lost prompt or call route. |
| Control | Cockpit to amplifier over a local CAN pair with a separate mute lead | A replacement needs a compatible volume and control interface. The CAN data at the stereo camera does not describe this bus. |
| Processed outputs | Amplifier to door, corner, center and cargo speaker circuits | The factory amplifier supplies the original signal processing. Replacement channel roles, crossover points, limiting, gain and delay need an explicit configuration. |
| Telematics | Both dash-corner pairs pass through the data communication module (DCM). The DCM has a separate cockpit mute circuit and microphone path. | Retain the original takeover paths. A direct replacement wire from amplifier to a corner speaker could bypass the DCM. |

The cockpit distinguishes media, call, guidance and other audio levels. These logical volume domains do not establish the speaker carrying any given alert. The vehicle's warning-volume setting is also separate from its music volume. See the [factory interfaces](audio.md) for polarity and intermediate connectors.

## Example interface stack

| Item | Identifier | Compatibility boundary |
|---|---|---|
| Vehicle interface | iDatalink Maestro AR, ADS-MAR | Select the amplified Outback application with the matching Audison amplifier. The module receives the **SU3-AR** vehicle profile. |
| Vehicle harness | HRN-AR-TO2, also called aTO2 | Connects at the original amplifier harness. The harness revision determines the data interconnect. |
| Harness 1.10 | [ADS guide, PDF page 35](https://images.idatalink.com/corporate/Content/Manuals/AR-SU3/SU3-AR-%28AR-TO2%29-AUD-EN_20251218.pdf#page=35) | Earlier lead configuration. Use the 1.10 instructions for wire selection and isolation. |
| Harness 1.20 | [ADS guide, PDF page 36](https://images.idatalink.com/corporate/Content/Manuals/AR-SU3/SU3-AR-%28AR-TO2%29-AUD-EN_20251218.pdf#page=36) | Two-pin plug selection replaces the earlier lead arrangement. Confirm the version on the physical harness. |
| Audison input interface | ADS-HRN-AUD4 | Separately specified input adapter. The Maestro data cable is another required connection. Confirm kit contents before installation. |
| Replacement amplifier | Audison Forza AF M8.14 bit | Eight powered channels and six additional processed preamp channels. A preamp output requires a separate power amplifier to drive a speaker. |

The [ADS vehicle selector](https://www.idatalinkmaestro.com/en/products/maestro-ar?vehicleShortId=15837&vehicleId=25930&subSolutionId=3&requiredAccessoryId=813&brandId=20&audioId=82&ptype=amplifier) and [Audison application guide](https://images.idatalink.com/corporate/Content/Manuals/AR-SU3/SU3-AR-%28AR-TO2%29-AUD-EN_20251218.pdf#page=32) identify the vehicle configuration. Diagram titles also use the spelling aTOY2. Select by application, product number and revision together.

## Harness tag cross-reference

[![A-02. Example replacement amplifier routing and harness tag assignments](../diagrams/amplifier-replacement.svg)](../diagrams/amplifier-replacement.svg)

The **INPUT** tags on the aTO2 speaker leads identify the vehicle speaker branches fed by the new amplifier's **outputs**. The low-level adapter and Maestro data lead are separate. The order below follows speaker location. The R81 numbers identify the equivalent factory circuits at the vehicle harness. A tag number is neither an R81 cavity nor a DSP channel.

| Vehicle load | aTO2 tag | Adapter + / − colors | R81 + / − cavities | Example DSP power channel |
|---|---:|---|---|---|
| Left dash corner through DCM | 10 | Purple / purple-red | 13 / 28 | 1 |
| Right dash corner through DCM | 6 | Orange / orange-black | 9 / 24 | 2 |
| Left front door | 8 | Gray / gray-red | 11 / 26 | 3 |
| Right front door | 9 | Green / green-red | 12 / 27 | 4 |
| Left rear door | 11 | Blue / blue-red | 14 / 29 | 5 |
| Right rear door | 12 | Orange / orange-red | 15 / 30 | 6 |
| Dash center | 7 | White / white-red | 10 / 25 | 7 |
| Cargo woofer | 5 | Blue / blue-black | 8 / 23 | 8 |

The [ADS Outback assignment chart](https://images.idatalink.com/corporate/Content/Manuals/AR-SU3/SU3-AR-%28AR-TO2%29-AUD-EN_20251218.pdf#page=37) leaves tags 1–4 unassigned. Solid blue and solid orange each occur twice. Identify the full pair and its tag before matching to the factory connector. Color names here apply to the adapter only.

## Power channel allocation

| Design | Internal channels 1–6 | Internal channels 7 and 8 | Additional powered output |
|---|---|---|---|
| Preserve all speaker branches | Corners, front doors, rear doors as above | Separate center and woofer | None if both loads and power requirements are compatible |
| Dedicated woofer amplifier | Same | Center on 7, 8 available | Mono amplifier fed by a processed woofer preamp output |
| Higher power from an internal pair | Same | 7 and 8 bridged to one compatible woofer | Separate center amplifier fed from a processed center output if retaining center |

An independent corner pair and front-door pair support a two-band active front stage. A coaxial dash assembly has one electrical input per side. Splitting its elements into independently powered drivers would require additional channels, filtering and wiring. The DCM path remains a design constraint. Confirm that the selected Maestro profile exposes the required output roles before adopting a design.

| AF M8.14 bit constraint | Manufacturer specification or implication |
|---|---|
| Independent channel | Minimum nominal load 2 Ω. Rated 90 W per channel at 4 Ω or 140 W at 2 Ω. |
| Bridged stereo pair | Minimum nominal load 4 Ω. Rated 280 W per pair at 4 Ω. For 7/8 the load spans channel 7 positive and channel 8 negative. No chassis return. |
| Rating basis | Audison continuous output ratings at 14.4 V DC, 1% THD, all channels driven. These figures do not specify safe power for stock speakers. |
| Woofer load | A dual 2 Ω replacement with coils in series presents 4 Ω nominal. A single factory harness pair does not establish the original driver's coil layout. Service DC resistance is insufficient to qualify a bridge load. |
| Supply | Audison specifies a dedicated fused battery circuit. Original amplifier feeds and accessory terminals have no established spare capacity for the replacement. Internal amplifier fuses do not protect an unfused supply run. |

Refer to the [AF M8.14 bit ratings](https://audison.com/product/af-m8-14-bit/) and [AF bit installation manual](https://audison.zendesk.com/hc/en-gb/articles/35030050183057-AF-bit-User-manual) for power protection, ground, paired outputs and installation constraints. Use manufacturer procedures for qualified installation. Seat mechanisms, occupant sensors, restraint wiring and floor ducts must remain unobstructed.

## Maestro operating mode

The [bit Drive manual, section 9](https://audison.zendesk.com/hc/en-gb/articles/35741332904465-bit-Drive-User-manual) specifies the following behavior for the AF bit family.

| Interface | Required state or limitation |
|---|---|
| Startup | Maestro supplies wake through its data connection. RESCUE is off. The amplifier REM IN and the unused harness turn-on lead stay disconnected. |
| Recognition | bit Drive identifies Maestro AR as a source and reports Maestro mode under Features. Audio playback alone does not verify that mode. |
| Analog input | The general AF guidance distinguishes PRE IN below 5.66 V peak-to-peak from SPK IN above that level. This is an input-selection criterion, not a measured Subaru output voltage. Confirm the matched adapter configuration. |
| Input processing | Maestro controls sensitivity and input mixing. Previous automatic input corrections can persist even when their controls are hidden. Check for inherited tuning before commissioning. |
| Level and tone | The factory head unit controls listening level. Maestro reserves master volume and final EQ. Use the supported zone-level control for calibration. |
| Expansion | Audison excludes the DRC AC controller, normal input triggers and user access to the native optical and F2O inputs in Maestro mode. A separate sub-level control cannot be assumed from generic amplifier features. |

## Retention and acceptance criteria

| Function | Comparison against the factory configuration | Failure isolated by this check |
|---|---|---|
| Channel identity | Low-level, band-limited identification at each expected output with suitable speaker protection | Misassigned tags, reversed side, missing center or unintended full-range feed |
| Main audio | Head-unit knob and steering-wheel controls, mute, source changes, balance, fader and tone | Audio present with no translated control or incorrect role assignment |
| Calls | Native Bluetooth and phone projection, microphone intelligibility, in-call volume and media recovery | Interrupt, microphone, mute or independent volume issue |
| Guidance | Built-in navigation and projected prompts, including low or muted media where supported | Missing prompt, wrong destination, ducking or recovery failure |
| Driver information | Compare factory warning settings, audibility and display feedback separately under approved service checks | A visible warning does not confirm sound. Some functions use a separate sounder. |
| Emergency voice | Qualified verification of DCM mute, microphone and both dash-corner paths using the applicable service procedure | Loss of takeover despite normal music playback |
| Power management | Vehicle sleep, amplifier shutdown, next wake and restoration of source and volume | Persistent wake, incorrect start mode, turn-on noise or lost settings |

Do not trigger emergency calls or provoke driver-assistance warnings for verification. Treat unavailable checks as unverified. The presence of a center or subwoofer control in integration software does not guarantee that a corresponding screen control exists on this head unit.

## Isolating a missing function

These are possible fault boundaries for an installation with the original head unit. The same symptom can have multiple causes. Compare with pre-installation behavior on the same source and settings.

| Symptom | Circuits and configuration to distinguish |
|---|---|
| Music plays but guidance is missing | Compare guidance volume and DSP routing with the [dedicated interrupt pair](audio.md#cockpit-to-amplifier). Left and right music alone do not exercise this input. |
| Music plays but volume or fade has no effect | Check the selected vehicle profile, harness revision, Maestro data connection and [amplifier mode](#maestro-operating-mode). The local control pair is separate from program audio. |
| Front door works but the same side of the dash is silent | Compare its assigned DSP channel and aTO2 tag with the [factory speaker branch](audio.md#amplifier-outputs). The dash corner also has separate [DCM input and output pairs](audio.md#dcm-and-microphone-paths). |
| Center and a corner are interchanged | Match both tags to their complete wire pairs. The center takes a direct path and has a different speaker terminal order. |
| Left rear and cargo woofer are interchanged | Both adapter pairs include solid blue. Distinguish their companion wires and tags in the [cross-reference](#harness-tag-cross-reference). |
| Audio restarts with engine auto restart | Separate the replacement supply, remote turn-on state and interface restart from the [factory converter paths](power.md#auto-start-stop-and-audio-supplies). The factory voltage checks do not characterize transients. |
