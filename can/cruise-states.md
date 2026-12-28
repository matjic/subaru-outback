# Adaptive cruise state and switch semantics

[CAN reference](README.md) · [PU1 signals](cruise.md) · [EyeSight signals](eyesight.md) · [Camera switch terminals](../hardware/camera.md#steering-switch-connections)

[Cruise transition diagram](../diagrams/cruise.svg)

**Application** — U.S. 2022 Outback, adaptive cruise, imperial display. Conventional cruise and metric target increments remain unspecified. This page describes received states and their interpretation. The vehicle does not expose a verified transaction identifier linking a switch report to a target update in these fields.

## Main and target memory

[![C-01. Cruise engagement, target memory and observed state transitions](../diagrams/cruise.svg)](../diagrams/cruise.svg)

[PU1 0x241](cruise.md#0x241) groups Main, engagement and the target in one frame. It provides a coherent snapshot for distinguishing target memory from active cruise. [PU1 0x240](cruise.md#0x240) provides a separate check on Main and engagement. Preserve discrepancies as transitional or unknown until fresh reports agree.

| Main | Engaged | Target | Receiver interpretation |
|---:|---:|---|---|
| 0 | 0 | Zero | Main off. No numeric target reported. |
| 1 | 0 | Zero | Main on, no numeric target reported. Availability alone does not establish readiness to engage. |
| 1 | 0 | Positive | Inactive with a retained target. The value is available for display, with no implication that a resume is permitted. |
| 1 | 1 | Positive | Engaged. Resolve cruise hold and motion separately. |
| — | — | — | Any other combination falls outside the observed states. Preserve the separate fields and report validity as unresolved. |

**Observed transitions** are within-capture changes between successive valid 0x241 reports. Unobserved combinations are not guaranteed to be impossible.

| Previous state | Following state | Meaning of the transition |
|---|---|---|
| Main off | Main on, inactive, zero target | Main became available before engagement. |
| Main on, inactive, zero or retained target | Engaged, positive target | Engagement. The new value can differ from a retained value in either direction. |
| Engaged, positive target | Main on, inactive, positive target | Disengagement with a target still present. A numeric change is unnecessary for detecting this transition. |
| Main on, inactive, zero or retained target | Main off, zero target | Displayed target memory clears. No physical switch identity follows from this transition alone. |

[AS 0x321](eyesight.md#0x321) carries a separate presentation state. Its inactive presentation can accompany a retained number or a zero. Its active presentation can clear while PU1 engagement remains set. The cruise Ready indication belongs to the [cruise display field](values.md#cruise-display). Lane centering Ready belongs to [0x322](eyesight.md#0x322) and can appear when Main changes without a distinct lane-button event.

## Switch reports and resulting state

The physical controls use two [analog channels](../hardware/camera.md#passive-switch-voltages). [PU1 0x146](cruise.md#0x146) reports momentary Main, SET and RES states. Main and an enabled cruise system have different lifetimes. RES means resume or increase depending on context. No separate RESET input is established.

Read B5 bits 2 through 4 as separate levels. The table shows only those bits after masking B5 with 0x1C. Counts are samples, so holding a switch contributes multiple observations.

| Masked B5 | Report | Samples |
|---|---|---:|
| 0x00 | All three clear | 270,144 |
| 0x04 | Main | 721 |
| 0x08 | SET | 929 |
| 0x10 | RES | 816 |

No simultaneous assertions appeared. Preserve unexpected combinations as individual flags. A transition from a known clear level to an asserted level identifies a rising edge. A high first sample after a gap gives no reliable start time.

| Function | Prior state | Observed result or interpretation |
|---|---|---|
| Main | Any | Distinguish the momentary switch indication from a retained Main transition. A release is not an instruction to turn cruise off. |
| SET | Inactive | Can establish a new target and engage, including at a higher target than the retained number. Some requests leave the vehicle inactive. |
| RES | Inactive with a retained target | May accompany re-engagement at the same target. If engagement stays clear, the existing target alone supplies no evidence of resume. |
| Short SET | Engaged, moving, outside hold | A coarse decrease can land on the next lower five-mph boundary. A request at 20 mph can leave 20 displayed. |
| Short RES | Engaged, moving, outside hold | A coarse increase can land on the next higher five-mph boundary. For example, 28 to 30 and 44 to 45 are both consistent with this behavior. |
| Sustained SET or RES | Engaged, outside hold | Successive one-mph changes were present in both directions. The switch duration threshold and repeat cadence are unverified. |
| RES | Cruise hold | The target can remain unchanged. Hold release, engagement and actual vehicle motion need distinct observations. |
| SET | Stopped in cruise hold | A target can be replaced rather than decremented by one coarse step. A 35 to 20 mph change occurred in this context. |
| Cancel indication | Any | [PU1 0x221](cruise.md#0x221) bit 56 can rise even with the latest Main and engagement reports clear. A falling engagement edge establishes disengagement, without identifying the cause. |

The tap examples describe the mph target, independent of the vehicle's actual road speed. They establish neither global limits nor guaranteed responses. A one-mph change can reflect a short adjustment starting just below a boundary. Magnitude alone cannot classify how long a button was held.

## Following distance

| Input or report | Interpretation |
|---|---|
| Camera switch input 2 | Increase and decrease have distinct voltage bands on the same channel as SET and RES. A dedicated digital gap-button report is unresolved. |
| 0x321 following-gap selection | Ordinal display setting. Zero coincided with Main off. With Main continuously on, observed changes included 2 ↔ 3 and 3 ↔ 4. No duration in seconds is established for each selection. |
| 0x321 far range and 0x221 near distance | Separate [range indications and candidate validity flags](relationships.md#following-range). Neither field specifies the selected following gap. |
| 0x221 distance range change candidate | No verified identification as a physical button press. A range change while tracking a lead and a driver changing the selected gap are distinct events. |

A zero-to-nonzero gap transition at Main activation may restore a previous selection. Exclude availability transitions when identifying a change to an already active menu setting.

## Hold and motion

| Question | Relevant evidence | Exclusion |
|---|---|---|
| Is cruise holding? | [PU1 0x222 cruise hold](cruise.md#0x222), with 0x321 display states as context | Display state 3 alone misses some cruise hold periods. |
| Is the driver braking? | [PU1 brake switch](motion.md#0x13c) and [pedal position](motion.md#0x139) | Brake lamps can also accompany assisted braking. |
| Did motion resume? | Subsequent [wheel measurements](motion.md#0x13a) and vehicle speed | An unchanged target or a disappearing hold indication cannot establish motion. |
| Is another hold system involved? | [Parking brake and AVH candidates](values.md#parking-brake-and-hold) | The cruise-associated parking-brake flag is incomplete for manual application. |

See [hold agreement and exceptions](relationships.md#brake-and-hold). These indications cannot establish safe release or physical brake force.

## Event attribution

| Condition | Interpretation for a passive decoder |
|---|---|
| First sample or return after a gap | A high switch level has unknown onset. Establish a baseline before counting edges. Do not pair events across missing data. |
| Same switch level in consecutive reports | One continuing indication. Extra samples do not establish additional presses. |
| SET or RES reported on both 0x221 and 0x146 | Treat a uniquely associated pair as one candidate input. The [observed report ordering](relationships.md#cruise) can place a state change before the later switch report. Use the last fresh valid state preceding the earlier indication for classification. |
| Several candidate matches, overlapping inputs or shared receive timestamp | Preserve ambiguity. Same-batch order alone cannot distinguish cause and effect. |
| Target changes on one report first | Keep 0x241 and 0x321 independent until both are fresh and agree. Either may lead. A mismatch is not grounds to assume acceptance or rejection. |
| Engagement changes during a target update | Classify the engagement transition separately from target movement. A new setting during re-engagement is not an ordinary adjustment of an active target. |
| Fault, mode change or stale feedback | Leave the outcome unresolved. No verified universal acknowledgement timeout or failure code is available here. |

Agreement between target reports establishes the reported number. It does not identify the controller that calculated it, prove the physical origin of an input, or establish the vehicle's acceleration response.
