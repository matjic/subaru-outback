# Audio and accessory power distribution

US 2022 Outback, FB engine, push-button start, external Harman Kardon amplifier and telematics. Console equipment and the CD deck vary by option. F/B identifies the cabin fuse box, M/B the engine compartment main box and S/B the sub box. A branch label such as FB-51 identifies a circuit. Use the fuse position column to locate its protection. Connector notation i6–3 means cavity 3 of connector i6.

[Power distribution diagram](../diagrams/power.svg) · [Fuse table](../data/fuses.csv)

## Cabin fuse assignments

[![E-03. Amplifier, socket and cockpit supply circuits and grounds](../diagrams/power.svg)](../diagrams/power.svg)

The keyless access module drives both accessory relays from ACCD at i91–16. IG1D at i91–28 drives the IG1 relay and IG2D at i91–27 drives the IG2 relay. The separate contacts matter when tracing a loss of power. For example, the amplifier can lose its accessory input while the front socket still has power.

| F/B position | Rating | Source | Branch and box terminal | Selected loads |
|---|---|---|---|---|
| 2 | 20 A | Accessory relay 2 | FB-36, i6–9 | Front and cargo sockets |
| 4 | 15 A | Accessory relay 1 | FB-51, i6–3 | Amplifier ACC at R82–12 via i32 ↔ R52 cavity 31, console charging option |
| 5 | 10 A | IG2 | FB-62, i5–1 and FB-63, B2–1 | DC/DC converter 2 at i16–4 and converter 1 at B11–12 respectively |
| 7 | 20 A | Accessory relay 2 | FB-37, i6–6 | Console socket |
| 8 | 10 A | IG1 | FB-40, i6–4 | Cockpit ignition input i102–3 |
| 9 | 7.5 A | Accessory relay 1 | FB-54, B3–1 | DC/DC converter 1 ACC input B11–10 |
| 30 | 7.5 A | Battery | FB-32, i2–21 | CD deck i104–1 |
| 37 | 15 A | Battery | FB-1, B1–4 | Cockpit direct supply i102–9 via B8–6 and i4–11 |

Fuse ratings describe branch protection. Other loads can share a branch. These ratings provide no measure of spare current for additional equipment.

## Accessory sockets and console charging

**12 V DC in ACC or ON, 120 W maximum across all accessory sockets combined.** Each appliance must also meet the limit marked at its socket. For example, a 90 W load at the front leaves at most 30 W across the remaining sockets, including the separately fused console socket. See the [2022 Outback owner's manual, Accessory power outlets](https://carclubsusa.com/subaru/outback/info/owners-manuals/2022/accessory-power-outlets/).

| Equipment | Positive terminal and wire at load | Return terminal and point | Intermediate connection |
|---|---|---|---|
| Front socket below climate controls | i222–2 yellow | i222–1 black, GB1 | FB-36 |
| Cargo socket | R152–2 red | R152–1 black, GB3 | FB-36 yellow to i32 ↔ R52 cavity 9, red on rear harness |
| Console socket | C61–2 yellow | C61–1 black, GB1 | i62 ↔ C2 cavity 2 for FB-37, cavity 5 for return |
| Console USB power module | C62–5 yellow | C62–1 black, GB1 | i62 ↔ C2 cavity 1 for FB-51, cavity 4 for return |

C62 describes the vehicle supply side of the charger. USB output ratings and data capability cannot be inferred from that feed. The [instrument-panel media port](cockpit.md#instrument-panel-media-port) has a separate interface. The wireless charging option connector i62 also has a WPC line at cavity 3 to the keyless access module i91–24 on push-button-start cars. The option drawing marks its supply and return at cavities 1 and 4 as dependent on the console USB power option.

## Auto Start Stop and audio supplies

The cockpit has separate direct and backup feeds. The amplifier has two battery inputs supplied through DC/DC converter 2 and a separate accessory input. Both amplifier battery paths share SBF-10 upstream of the converter.

| Converter circuit | Upstream source | Converter terminals | Downstream path |
|---|---|---|---|
| 1, B1 | M/B fuse 34, MB-37 | B12–3 in, B12–1 out | B43 ↔ i23 cavity 3 to cockpit backup i102–4 and camera equipment according to option |
| 1, B2 | SBF-11, MB-42 | B12–5 in, B11–14 out | Cabin power distribution |
| 2, B1 | SBF-10, MB-36 via B41 ↔ i21 cavity 4 | i15–1 in, i15–3 out | Light green to i32 ↔ R52 cavity 11, then R81–1 |
| 2, B2 | Same feed, split after i21 | i15–4 in, i15–6 out | Pink to i32 ↔ R52 cavity 12, then R81–16 |

Converter 1 also has ACC and IGN outputs at B11–7 and B11–8. Its ground at B12–4 passes through junction B152. Converter 2 is present with the external amplifier.

| Control circuit | Engine control module | Converter 1 | Converter 2 | Additional endpoints |
|---|---|---|---|---|
| LIN | B62–17 | B11–9 | i16–1 | Battery sensor B91–3 and generator Bt52–1 |
| DDC to converter ISS inputs | B62–7 | B11–11 | i16–3 | Shared discrete line |

The [cockpit voltage checks](cockpit.md#power-and-vehicle-network) and [amplifier supply conditions](audio.md#supply-and-ground) describe steady-state operation. The wiring establishes no minimum voltage or hold-up time at an accessory socket during restart.

## Ground locations

Grid references apply to the named harness location sheet. The point identifiers locate factory returns and do not establish electrical isolation or a current rating for added loads.

| Point | Harness location and grid | Factory returns |
|---|---|---|
| GB1 | Instrument panel RH, C-5 | Front and console sockets, console USB module, converter 2 i15–2 and i15–5 |
| GR | Instrument panel center, C-2 | Cockpit i102–7, audio case i226–1, optional CD deck i104–2 |
| GB3 | Rear RH, front section, C-3 | Amplifier R81–3 and R81–18, cargo socket R152–1 |

## Wiring references

[Subaru Technical Information System](https://techinfo.subaru.com/), US 2022 Legacy/Outback G2610BE, version 037, Wiring System.

| Subject | Sheet references |
|---|---|
| Fuse positions and feeds | Fuse and Relay, Power Supply Circuit 2i, 2k, 2m and 2n |
| Sockets and charger | WI-92134 and WI-84604 |
| Converter power and control | Auto Start Stop System WI-89211 and WI-84434 |
| Audio terminals | Audio and Navigation System 4a and 4g |
| Ground junctions and physical locations | Ground Circuit a, j and q, harness location sheets listed above |
