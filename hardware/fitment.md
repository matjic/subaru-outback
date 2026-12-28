# Audio hardware fit and enclosure dimensions

[Vehicle reference](../README.md) · [Factory speaker sizes, wiring and service limits](audio.md) · [Amplifier integration](audio-integration.md)

[Amplifier clearance model](../cad/README.md) · [Woofer dimensions](../data/woofer-candidates.csv)

**U.S. 2022 Outback Limited with Harman Kardon and telematics.** The factory mounting locations are documented. The replacement components below are dimensional examples. None has verified clearance in the assembled vehicle. All linear dimensions are in millimeters unless marked otherwise.

## Cargo woofer mounting

| Feature | Factory interface | Evidence |
|---|---|---|
| Orientation | Inward through the left cargo apron grille, aft of the wheel arch and outboard of the spare well | [Installed view](https://images.crutchfieldonline.com/ImageBank/v20230131120100/ImageHandler/scale/978/978/core/learn/article/5008/sub.jpg) |
| Body attachment | Hooks and four bolt-and-washer assemblies, 901250086, M6 × 16. Factory enclosure attachment torque 7.5 N·m. Driver screw dimensions remain unknown. | [Parts catalog](https://www.subarupartsdeal.com/parts-list/2022-subaru-outback--2_5l_h4-limited/body_electronics/audio_parts_speaker.html?diagram=B16-862-03) and [Subaru STIS](https://techinfo.subaru.com/), G2610BE rev. 037, Entertainment and Monitoring, Woofer, Outback, ET-11209 |
| Access | Rear seat cushion, LH rear side pad and LH cargo apron trim are in the service removal path. Allow room to disengage the hooks and disconnect L135. | Same service procedure |
| Baffle and shell | The molded ribs and raised shoulders limit the flat sealing surface. The contoured back wall reduces depth away from the center. The shell appears closed in photographs. Leak tightness is unverified. | [Front](https://ahparts.com/watermark/1/items/482092/A_257281_482092_02.jpg) · [Profile](https://ahparts.com/watermark/1/items/482092/A_257281_482092_03.jpg) · [Rear](https://ahparts.com/watermark/1/items/482092/A_257281_482092_05.jpg) |
| Foam interfaces | A rear pad contacts the body side. A front ring couples the driver to the grille. Keep the ring clear of the moving surround and preserve an unobstructed path to the grille. | Same assembly photographs |

### Placement alternatives

| Location | Design basis | Unresolved constraints |
|---|---|---|
| Original enclosure, replacement driver | Check an 8-inch basket against the original throat. An adapter can move the mounting plane and change the screw pattern. The original opening still limits basket width. | Opening profile, gasket land, screw bosses, rear wall, available air volume and grille clearance |
| Replacement shell, left quarter | A rigid baffle with a shaped rear shell can use the stepped cavity around the wheelhouse. Locate the bracket from the factory body mounts. | Mount strength for the new mass, insertion path, clips, grille overlap, spare cover and wheel removal |
| Right quarter | Subaru body reference points can align left and right templates. The usable cavity and woofer mounts require independent measurement. | Preserve the [fuel-lid lock](https://techinfo.subaru.com/stis/doc/htmlDiagnostics/22_LEGACY_G2610BE_V37/contents/data/s909/s909317a18.html?id=s909317a18), emergency release, outlet wiring and [filler pipe service access](https://techinfo.subaru.com/stis/doc/htmlDiagnostics/22_LEGACY_G2610BE_V37/contents/data/s165/s165022a18.html?id=s165022a18). |

Subaru body repair publication L2570BE, BS-50–51, identifies symmetric apron, seat-release and rear lamp reference holes. Preserve belt and restraint hardware, seat-release travel and trim retention. Reference holes alone establish no load rating.

### Driver envelopes

Dimensions use the driver's seating plane as zero. **Static projection** excludes cone motion. The cutout is the required opening in a new baffle. No factory opening dimension has been established.

| Driver and manufacturer drawing | Cutout Ø | Outside Ø | Behind plane | Toward cargo | Mounting detail |
|---|---:|---:|---:|---|---|
| [Audiofrog GS8ND2](https://www.audiofrog.com/gs-series/gs8nd2-shallow-mount-woofer-subwoofer/) | 178 | 208 | 78 | Approx. 11 static | Check basket taper through the original opening |
| [Kicker 48CWRT82](https://www.kicker.com/files/dimensions/48CWRT8-CSD.pdf) | 177 | 216 | 67 | 20 static | Ø138 motor, 8 holes on Ø195 circle |
| [Kicker 48CWRT102](https://www.kicker.com/files/dimensions/48CWRT10-CSD.pdf) | 232 | 271 | 88 | 24 static | Ø162 motor, 8 holes on Ø251 circle |
| [Audison APS 10 S4S](https://audison.com/product/aps-10-s4s/) | 233 | 270 | 88 | 17 static, 31 with supplied grille | Protected assembly spans 119 before installation allowances |
| [Wāvtech thinPRO10-4](https://www.wavtech-usa.com/s/thinPRO10-web-OM-update-JK-10-29-26.pdf#page=2) | 230 | 274.5 with gasket | 72.7 plus 1.5 backplate gap | 52.3 excursion clearance or 53.1 with supplied grille | Normal mounting spans 126.5 with excursion allowance or 127.3 with grille |

The [Wāvtech product page](https://www.wavtech-usa.com/thinpro10) gives 232 for the opening. The table uses the manual. Transfer the actual driver outline and holes before machining. The Audison opening extends 27.5 farther in radius than the Audiofrog opening at the same center. Check the remaining material around each fastener and the full gasket circumference.

### Clearance measurement

Use the original driver's seating plane as the vehicle datum. Mark the center, vehicle front and top on a rigid template. Record the offsets of all body mounts, hooks and obstructions from that datum. Measure with the apron fully clipped in place.

| Quantity | Measurement |
|---|---|
| D | Available depth behind the datum at each point on the basket, motor, vent and terminal footprint |
| F | Distance toward cargo from the datum to the nearest trim rib, grille or other obstruction at each point |
| s | Parallel shift of the new seating plane toward cargo, including the adapter and compressed seals |
| R | Required rear profile at each point, including cable bends, ventilation and tolerance |
| P | Required front profile at each point, including surround travel or a protective grille, trim flex and tolerance |

A parallel baffle fits when **D + s ≥ R** and **F − s ≥ P** at every relevant point. The smallest usable shift is the largest value of R − D. The largest usable shift is the smallest value of F − P. If those limits cross, a parallel spacer cannot solve the interference. Recheck the complete profile after angling or shifting the center.

Confirm the result with a full-size mockup. Trace the grille's open area separately from the trim recess. Check the path for installing and removing the complete assembly, cable access and cargo floor operation.

### Sealed volume

Measure the empty shell to the intended sealing plane with a calibrated dry fill on the bench. Include any open adapter cavity once. Subtract the volume occupied inside that boundary by the driver, braces, terminal cup and other installed parts. The factory nominal volume in the [mechanical reference](audio.md#mechanical-and-acoustic-reference) has no specified gross or net basis.

| Manufacturer reference | Volume basis | Implication for the empty shell |
|---|---|---|
| [Audiofrog GS8ND2](https://www.audiofrog.com/gs-series/gs8nd2-shallow-mount-woofer-subwoofer/) | 7.1 L net sealed example, 0.566 L driver displacement | 7.666 L plus other internal hardware |
| [Audison APS 10 S4S](https://audison.com/product/aps-10-s4s/) | Sealed applications from 10 L, 1.12 L driver displacement | For a 10 L net target allow 11.12 L plus other internal hardware |
| [Wāvtech thinPRO10-4](https://www.wavtech-usa.com/s/thinPRO10-web-OM-update-JK-10-29-26.pdf#page=2) | 9.9 L net preferred for the 4 Ω model | Add driver displacement and other intrusions |
| [Kicker CompRT](https://www.kicker.com/app/manuals/48CWRT.pdf#page=2) | Sealed minima of 5.66 L for CWRT8 and 11.3 L for CWRT10 include driver displacement | Add only other intrusions to those figures |

## Cabin packaging

| Position | Example and manufacturer dimensions | Vehicle clearance checks |
|---|---|---|
| Front door | [Audiofrog GS690](https://www.audiofrog.com/wp-content/uploads/2023/04/GS-Series-Components-Manual-Printer-4_17_2023-Final-Web.pdf#page=14), 6 × 9 in, 72.3 rear depth | Template the oval, mounting bosses and gasket on a moisture-resistant adapter. Check glass and regulator throughout travel, terminals, drainage and panel clearance. |
| Dash corner | [Audiofrog GS25](https://www.audiofrog.com/wp-content/uploads/2019/09/GS25-Manual-Web-and-Email.pdf#page=7), 38 rear depth, Ø61 lower basket | Check adapter ears, harness bend, windshield access, defroster duct and grille. Retain both DCM speaker paths. |
| Rear door | [Audiofrog GS62](https://www.audiofrog.com/wp-content/uploads/2017/09/GS-Series-Coaxial-Speakers-Manual.pdf#page=8), Ø129.8 opening, 51.2 rear depth | Check window travel and clearance between the projecting tweeter and clipped door panel. |
| Under passenger seat | [Audison AF M8.14 bit](https://audison.com/product/af-m8-14-bit/), 240 × 156 footprint, 47 high | Add mounting plate, standoffs, ventilation, connectors and lead bends. Check all seat positions, floor ducts, occupant sensors and restraint wiring. |

[![OB-AUD-01. Audison AF M8.14 bit housing dimensions and orthographic views](../cad/audison-af-m8-14-bit-envelope.svg)](../cad/audison-af-m8-14-bit-envelope.svg)

Mechanical clearance alone leaves amplifier load, frequency allocation, power supply capacity and emergency voice operation to be verified independently.
