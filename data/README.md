# Outback engineering tables

[Vehicle specification](../README.md) · [Download the Excel workbook](https://github.com/matjic/subaru-outback/raw/refs/heads/main/data/outback-2022.xlsx) · [Diagrams](../diagrams/README.md)

U.S. 2022 Outback Limited 2.5 L with EyeSight, CP1 HIGH, Harman Kardon and telematics. Each Excel tab corresponds to a UTF-8 CSV table below. The CSV files are the primary structured data. The last column locates the specification section for each row. Excel links open the current section on GitHub. For a fixed revision, use the CSV and Markdown from the same commit.

## Table directory

| Interface | CSV tables |
|---|---|
| CAN reception | [Messages](messages.csv), [Signals](signals.csv), [Codes](codes.csv) |
| Connector lookup | [Terminals](terminals.csv), [Rear camera](rear-camera.csv) |
| Steering wheel | [Cruise inputs](cruise-inputs.csv), [Media inputs](media-inputs.csv) |
| Harman Kardon | [Amplifier inputs](amplifier-inputs.csv), [Amplifier power](amplifier-power.csv), [Speakers](speakers.csv), [Adapter](adapter.csv) |
| Telematics | [DCM corner paths](dcm.csv), [Voice and USB](voice.csv), [Microphone](microphone.csv) |
| Accessory power | [Fuses](fuses.csv), [Sockets](sockets.csv), [Converters](converters.csv), [Control circuits](control-circuits.csv), [Grounds](grounds.csv) |
| HVAC | [Climate sensors](climate-sensors.csv), [Air doors](air-doors.csv) |
| Mechanical systems | [Component measurements and body reference points](mechanical.csv) |
| Vehicle | [Geometry](geometry.csv), [Chassis](chassis.csv), [Powertrain](powertrain.csv), [CVT ratios](cvt-ratios.csv), [Cargo](cargo.csv) |
| Audio fit | [Factory sizes](factory-sizes.csv), [Woofer candidates](woofer-candidates.csv), [Enclosures](enclosures.csv), [Cabin fit](cabin-fit.csv), [Front seat equipment](front-seats.csv) |

## Mechanical measurements

Filter **Component** and **Source year** together. The 2020 entries describe the factory design baseline. The 2022 entries use the model-year publication and U.S. specifications. See the [publication key](../sources.md#mechanical-publications) for page numbering and model applicability. Values are numeric and units are separate. For ratios, 3.9 means 3.900 to 1.

Body point numbers refer to the [Outback drawings](../systems/body.md#body-mount-coordinates). Direct distances join the named holes in three dimensions. L–R spans measure across the body at one station. Points 79a and 79b are alternate CVT configurations. Neither a span nor a trim-hole distance establishes usable clearance.

## CAN keys and types

- Join Messages to Signals on **Point and CAN ID**. AS camera and AS vehicle are observation points on Advanced Safety. PU1 is Power Unit 1. Never apply a field layout to a different point solely because the ID matches.
- Treat CAN IDs as hexadecimal text. Start bit, width and codes are decimal. Bit 0 is the low bit of B0. LE starts with the least significant bit. BE starts with the most significant bit and proceeds down to bit 0 of each byte before resuming at bit 7 of the next byte. See the [payload maps](../diagrams/bits/README.md).
- Interpret signed fields as two’s complement at the specified width. Multiply by Scale and add Offset. A blank unit carries no verified physical unit. Check the [validity exceptions](../can/relationships.md) before presenting engineering values.
- Codes use the same point, ID, start and width plus the raw code. The two-bit lane modes combine adjacent one-bit signals. Observed records whether the raw number appeared at that point. It does not validate the label. D denotes a [database definition](../sources.md#can-attribution), F a cockpit interpretation and C a candidate. Keep unknown values.
- Rate and intervals describe [received traffic](../can/inventory.md#coverage). First is the maximum initial delay relative to recording start. Breaks count sequence discontinuities. Repeats count adjacent equal counters. Blank statistics are unavailable. A dash in Profile means no profile A assignment. [0x002 has its own layout](../can/README.md#integrity).

## Terminal and installation keys

Filter **Connector and Cavity** together, then check applicability. Several rows may share an endpoint. A slash in a junction identifier joins mating harnesses. Circuit paths can omit junctions and do not imply direction. Color applies at the indexed terminal. A blank color is unknown. An unassigned pin has no established accessory use.

For a speaker, match both R81 cavities in polarity order between Speakers and Adapter. Trace each dash corner through DCM. The example DSP channel, harness tag and terminal number are separate identifiers. Speaker DC resistance is a service measurement. Use the [load and channel requirements](../hardware/audio-integration.md#power-channel-allocation) for amplifier selection.

The fuse table covers selected branches. The [power reference](../hardware/power.md) gives shared limits. The [fit tables](../hardware/fitment.md) use millimetres unless marked otherwise. Check the net volume convention for each driver and account for trim and connector clearance.
