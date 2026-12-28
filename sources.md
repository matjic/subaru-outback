# Applicability and source index

[Interface specification](README.md) · [CAN conventions](can/README.md)

## Scope of a specification

| Evidence | What it supports | Limit |
|---|---|---|
| Model-year wiring and service references | Electrical endpoints, terminal numbers, service ranges and configuration branches | A connector can be shared between variants with different pin assignments. |
| Vehicle traffic | Network presence, periods, field values, integrity coverage and agreement between reports | See [capture coverage](can/inventory.md#coverage) for the U.S. Outback configuration. A repeated sample is not an independent vehicle or event. |
| Cockpit software and module reports | Component combinations, signal widths consumed by the cockpit, display states and preferences | Cockpit interpretation cannot establish the upstream ECU's complete protocol or what is physically visible. |
| Community CAN definitions | Candidate field names, layouts, scales and code meanings | Database labels can be incomplete or misleading. Model-specific exceptions are called out alongside the signals. |

## Installation references

The [amplifier interface](hardware/audio-integration.md) lists application guides by harness revision. The [mechanical fit tables](hardware/fitment.md) distinguish product dimensions from vehicle clearances. Manufacturer specifications apply to the named products. Example channel assignments and packaging calculations require verification on the actual installation.

## Factory documentation

The model-year locator is [Subaru Technical Information System](https://techinfo.subaru.com/), U.S. 2022 Legacy/Outback publication G2610BE revision 037. Some material requires a subscription. Shared chapters use the Legacy name. Body-specific branches and the FB engine configuration matter.

| Topic | Reference |
|---|---|
| Geometry and equipment | Subaru 2022 technical introduction, dimension table on PDF page 5. [U.S. Outback brochure](https://www.subaru.com/content/dam/subaru/downloads/pdf/brochures/2022/outback/2022_Outback_Brochure.pdf) for trim context. |
| Vehicle networks | CAN Communication wiring, LAN System diagnostics and Central Gateway diagnostics. Individual tables list the connectors. |
| Steering-wheel inputs | EyeSight input/output reference ADA11254, audio wiring WI-89155 and satellite switch inspection ET-10873 |
| Cluster | Combination meter diagnostics ET-11230, cockpit control diagnostics and [display supplement](https://techinfo.subaru.com/stis/doc/ownerManual/MSA5M2305B_STIS.pdf) |
| Audio | Audio and navigation system variant with external amplifier and telematics, plus the speaker inspection tables. [Amplifier revision bulletin](https://static.nhtsa.gov/odi/tsbs/2022/MC-10207185-0001.pdf) for revision context. |
| Denso software | [Bulletin 15-261-20R](https://static.nhtsa.gov/odi/tsbs/2026/MC-11036823-0001.pdf), revision of August 31, 2026. Applicability and component mapping are separate questions. |
| Equipment operation | [Subaru vehicle resources](https://www.subaru.com/owners/vehicle-resources.html), 2022 Outback owner's, multimedia and EyeSight manuals |

## CAN attribution

The D entries in the signal tables use the [opendbc Subaru definitions](https://github.com/commaai/opendbc/tree/bce48b33482ade404091adcf06f5e3d601769bb4/opendbc/dbc/generator/subaru), specifically the shared Global and 2017 Global definitions at revision bce48b33. Names here describe functions. Some are qualified or use different groupings. New observations, field candidates and explanatory text are independent of the upstream database. The following notice applies to the upstream material.

> Copyright (c) 2020, Comma.ai, Inc.
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
