# Outback interface diagrams

[Vehicle specification](../README.md) · [Engineering tables](../data/README.md) · [CAN payload maps](bits/README.md)

These schematics show electrical relationships and functional groups. Line lengths and component positions are schematic. Use the linked tables to check equipment options and terminal designations.

## Audio

[Factory audio paths](factory-audio.svg) · [Speaker positions](speaker-placement.svg) · [Replacement amplifier](amplifier-replacement.svg) · [Clearance model](../cad/README.md)

[![Factory audio signal paths including the telematics module](factory-audio.svg)](factory-audio.svg)

| Terminal map | Companion table |
|---|---|
| [R81 supply and speaker circuits](r81.svg) | [Output polarity and end connectors](../hardware/audio.md#amplifier-outputs) |
| [R82 signal and control circuits](r82.svg) | [Cockpit connections](../hardware/audio.md#cockpit-to-amplifier) |
| [Adapter and DSP routing](amplifier-replacement.svg) | [Harness revisions and speaker tags](../hardware/audio-integration.md#harness-tag-cross-reference) |

R81 and R82 show logical pin order. Verify the keyed face before locating a physical cavity. The [speaker map](speaker-placement.svg) identifies the left and right sides from the perspective of someone facing forward.

## Networks and controls

[![Selected network connections and gateway terminals](network-topology.svg)](network-topology.svg)

| Diagram | Companion table |
|---|---|
| [Network topology](network-topology.svg) | [CAN pairs and module terminals](../hardware/networks.md) |
| [EyeSight interfaces](eyesight-interfaces.svg) | [Camera and switch terminals](../hardware/camera.md) |
| [CAN bit layouts](bits/README.md) | [Decoded fields](../data/signals.csv) |
| [Cruise transitions](cruise.svg) | [Main, target memory and hold](../can/cruise-states.md) |
| [Accessory and audio power](power.svg) | [Fuses, converters and grounds](../hardware/power.md) |
