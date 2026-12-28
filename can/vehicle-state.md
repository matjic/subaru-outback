# Vehicle state for passive receivers

[CAN reference](README.md) · [Timing and network coverage](inventory.md) · [Cross-signal evidence](relationships.md) · [Value tables](values.md)

This page defines a suggested way to present received data to a logger, dashboard or analysis application. **Primary** means the report most directly describing the named quantity on the U.S. 2022 Outback Limited 2.5 L. It does not establish ECU ownership or a factory rule for resolving conflicts.

AS denotes Advanced Safety. PU1 denotes Power Unit 1. See the [connector reference](../hardware/camera.md) for the physical interfaces. Preserve the network, ID and observation point with each received value. These tables describe the available signals without assigning authority to steer, brake or resume.

## Motion and driver input

| Quantity | Primary input | Interpretation and limits |
|---|---|---|
| Individual wheel speed | PU1 [0x13A](motion.md#0x13a) | Associate by corner name. Wire order differs from a typical front-left, front-right, rear-left, rear-right application interface. |
| Wheel-derived speed | All corners in one PU1 0x13A sample | The arithmetic mean after scaling is a useful descriptive estimate. Label it separately from PU1 [0x139](motion.md#0x139) vehicle speed. A missing corner makes the full mean unavailable. |
| Motion direction | [0x048](motion.md#0x048) range plus speed observations | Wheel speeds are unsigned. Reverse selection indicates the chosen range. It cannot determine actual direction on a slope or while coasting. |
| Zero-speed indication | PU1 0x13A wheel readings and PU1 0x139 vehicle speed | Expose whether each source reads zero. If they disagree, preserve that distinction. Even agreement does not establish a secured vehicle. |
| Acceleration | PU1 [0x13B](motion.md#0x13b) | Report lateral and longitudinal channels separately in m/s². Axis alignment, offsets and compensation for grade are unspecified. |
| Accelerator pedal | AS [0x040](motion.md#0x040) pedal channel | Preserve counts. A separate cruise contribution can raise combined demand with the pedal released. No calibrated pedal percentage follows from field width. |
| Brake switch | PU1 [0x13C](motion.md#0x13c) brake switch | Keep the assistance braking indication separate. Pedal counts and lamp state in 0x139 are additional observations. A lamp alone cannot establish driver input. |
| Transmission selector | AS [0x048](motion.md#0x048) | Preserve the [range code](values.md#transmission) on unknown values. PU1 0x049 has a separate meaning. A numbered selection is distinct from Drive. |
| Steering angle | AS [0x119](motion.md#0x119) angle with AS [0x11A](motion.md#0x11a) comparison | Test the startup exception before applying the scale. Keep the fine-angle channel separately identifiable. Neither channel directly specifies road-wheel angle. |
| Steering rate | Derived from successive valid angle samples on one channel | Divide the difference in degrees by elapsed seconds. A first sample, equal timestamps, source change or discontinuity leaves rate unknown. Re-reading a cached frame does not establish zero rate. |
| Steering torque and EPS status | AS 0x119 sensor, output and fault fields | Preserve sensor and EPS output as distinct scaled counts. No verified physical torque normalization or hands-on threshold is specified. The [0x122](eyesight.md#0x122) request is a different quantity. |

### Units and source changes

| Input | Conversion for SI consumers | Validity boundary |
|---|---|---|
| Wheel or pedal-report speed | Apply the [motion field scale](motion.md), then divide km/h by 3.6 for m/s. | Independent of the instrument unit selection. |
| Cruise target in mph | Multiply the display number by 0.44704 for m/s. | The [0x390 units field](body.md#0x390) and target must belong to the same current unit setting. |
| Cruise target in km/h | Divide the display number by 3.6 for m/s. | The metric interpretation is from the community definition. A metric transition has no independent confirmation here. |
| Steering angle | Sign-extend to the specified width, apply the signed scale in degrees, then multiply by π/180 for radians. | Avoid applying the sign convention twice. A negative scale alone does not define the application coordinate frame. |

When the unit setting is missing or changes, retain the raw cruise number and mark its conversion unresolved until both reports are current. Reusing the previous target with a newly received unit can create a fictitious speed change. Expose any preference for a different measurement channel as a source change.

## Cruise and hold

| Quantity | Primary input | Secondary information |
|---|---|---|
| Cruise Main state | PU1 [0x240](cruise.md#0x240) Main | PU1 [0x241](cruise.md#0x241) and AS [0x321](eyesight.md#0x321) report corresponding flags. Main enabled does not establish that all engagement conditions are met. |
| Cruise engaged | PU1 0x240 engagement | Check PU1 0x241 engagement separately. The 0x321 active target presentation has different semantics. |
| Cruise mode | AS 0x321 conventional cruise field | A missing mode report leaves the mode unknown even with a current engagement report. |
| Numerical target | PU1 0x241 target for status, AS 0x321 target for presentation | Expose both when different. Preserve the upper nibble interpretation caveat in the 0x241 definition. A retained value can remain available after disengagement. |
| Switch report | PU1 [0x146](cruise.md#0x146) | PU1 [0x221](cruise.md#0x221) contains related indications. One physical action can affect both messages. A transition is not an independent confirmation of a second action. |
| Following | PU1 0x221 following and near-distance fields | AS 0x321 supplies the selected gap and a separate range bin. Do not join the ranges into one continuous measurement without a verified selector, saturation rule and lead validity. |
| Cruise hold | PU1 [0x222](cruise.md#0x222) hold | Keep the AS 0x321 display state separately. A retained speed while stopped says nothing about a subsequent resume. |
| Parking brake | PU1 [0x32B](cruise.md#0x32b) phase and applied indication | Both are candidates. The cruise-related 0x221 indication is insufficient to establish manual operation. |
| Auto Vehicle Hold | PU1 0x32B selection and operation candidates | Expose them independently. PU1 0x139 contains a [related hold state](relationships.md#brake-and-hold). No brake force measurement follows. |

### Interpreting disagreement

| Simultaneous observations | Receiver interpretation |
|---|---|
| Main on, engagement off, target positive | Cruise selected with a retained number. Preserve inactive status. |
| Engagement on, active target presentation off | Preserve both. The presentation flag cannot override the engagement report. |
| 0x240 and 0x241 engagement disagree | Expose the two values and their ages. Mark merged engagement unresolved until consistent fresh data arrive. |
| 0x240 stale, target or button reports current | Expose the current observations. A button edge or target cannot refresh the primary engagement timestamp. |
| Cruise target absent, navigation limit present | The target remains unavailable. The [posted limit](../systems/displays.md#posted-speed-limit) belongs to another data path. |
| Brake switch on and cruise hold indicated | Both observations can coexist. A client that stores only one brake reason loses information. |

## Assistance, displays and body

| Quantity | Source | Consumer semantics |
|---|---|---|
| Lane centering | AS [0x322](eyesight.md#0x322) lane centering state | Report the displayed state. A Ready transition can accompany a change in Main. Neither a switch edge nor applied steering torque follows from it. |
| Lane departure configuration | AS [0x323](eyesight.md#0x323) departure preference | Separate from lane centering and from instantaneous lane markings. See [flag interactions](relationships.md#lane-and-warning-status). |
| Warnings | AS 0x321 lane message, 0x322 lane warning and alert, 0x323 center warning | Keep separate code spaces. A single incident may update several channels. No one field proves that a sound played or specifies the visible duration. |
| Emergency braking | PU1 [0x220](cruise.md#0x220) state, fault and pressure demand | Keep the raw state and validity. A pre-collision view request is not proof of braking or measured deceleration. |
| Blind-spot indications | AS [0x228](body.md#0x228) adjacent and approaching per side | A side summary can report a positive indication if either valid channel is asserted. Both must be current and clear to report no indication. Sensor coverage and a clear lane are separate questions. |
| Direction indicators | AS [0x390](body.md#0x390) left and right lamps | Report both sides. A dark interval between pulses does not identify lever position. Label any continuous indication as derived. |
| Belt and openings | AS 0x390 front-left belt and AS [0x3AC](body.md#0x3ac) doors and liftgate | Preserve the individual signals. The belt field does not identify all occupants. The opening definitions lack positive examples on this configuration. |

## Receiver validity

Validity is field-specific. A transport check can pass with an unresolved sensor value. A current frame on another network cannot establish freshness of the original source.

| Condition | Interpretation for a passive application |
|---|---|
| No sample since startup or connection reset | Unknown. An initial high switch level is a level observation with no known press time. |
| Bad frame format or failed applicable [integrity check](README.md#integrity) | Discard the affected sample for state updates. Keep last reception and last valid update times distinct. |
| Counter discontinuity, duplicate or time reversal | Flag discontinuity. Avoid assigning missing edges, durations or derivatives across it. A later valid level may still describe the current state. |
| Multiple levels in one receive batch | Retain changes in arrival order where available. A complete pulse may end before the batch's final level. Equal timestamps cannot resolve physical event order. |
| A source ages beyond the consumer's freshness limit | Mark it stale and preserve age. [Observed periods](inventory.md) describe traffic and provide no manufacturer timeout or guaranteed deadline. |
| Same ID seen on multiple networks | Maintain separate histories. [Shared identifiers](relationships.md#shared-identifiers) include cases with different payloads at similar rates. |
| Unknown enum, unsupported option or unclassified sentinel | Retain the original value with an explicit unknown interpretation. No default mapping to false, neutral, zero or clear is implied. |
