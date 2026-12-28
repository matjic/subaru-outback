# Climate control and heated seats

US 2022 Outback Limited, 2.5 L, dual-zone climate control, front seats without ventilation. LH is the driver's side. Connector i107–2 means cavity 2 of i107. Paired connector names such as R57/St1 identify the two halves of a harness junction. Paired values follow the order in the row label.

## Climate controller

The A/C control module uses i107 (A) and i108 (B). Its Body CAN connection is separate from the [cockpit controller's external and amplifier CAN pairs](cockpit.md#power-and-vehicle-network). See [network routing](networks.md) for the gateway boundary. The climate fields in [Power Unit 1 frame 0x2D2](../can/body.md#0x2d2) do not establish a Body CAN address, a temperature setpoint or a seat heater command.

| Function | Module terminal | Connection or condition |
|---|---|---|
| Constant battery supply | i107–8 | Cabin fuse 25 |
| Ignition supply | i107–1 | Cabin fuse 21 |
| Accessory supply | i107–20 | Cabin fuse 24 |
| Module ground | i107–5 | GB1 |
| Body CAN high / low | i107–2 / 3 | Vehicle network |
| Sensor and actuator reference | i107–6 | 5 V with ignition on |
| Sensor return | i108–7 | Shared by climate sensors, position sensors and front seat temperature sensors |

## Sensor channels

Reference and return columns identify cavities at the sensor connected to i107–6 and i108–7 respectively. A dash means the sensor has no separate connection to that line. Voltages are diagnostic values at the module relative to chassis ground with ignition on. They do not define a linear conversion to physical units.

| Sensor | Signal path | Reference | Return | Signal voltage |
|---|---|---:|---:|---|
| Cabin temperature | i154–1 → i107–23 | 4 | 2 | Approx. 1.5 V at 25 °C, 1 V at 40 °C |
| Cabin humidity | i154–3 → i107–13 | 4 | 2 | 1–4.5 V |
| Evaporator temperature | i155–1 → i107–22 | — | 2 | 1–4.5 V |
| Air temperature downstream of heater core | i156–1 → i107–25 | — | 2 | 0–5 V |
| Sunload | i158–2 → i107–26 | 1 | — | 0 V without sunlight, below 4.9 V in sunlight |
| Refrigerant pressure | B98–3 → i107–24 | 2 | 1 | 0.5–4.9 V |
| Flow | Bt41–3 → i108–18 | 1 | 2 | 0.3–4.7 V with blower and A/C on |

## Air distribution and compressor

Each door actuator returns its position on cavity 2. The two mix doors have opposite reference and return pin assignments.

| Door and endpoint order | Actuator | Reference / return cavities | Motor cavities | Motor lines at module | Position input | Endpoint voltages |
|---|---|---|---|---|---|---|
| LH mix, hot / cool | i189 | 3 / 1 | 4 / 5 | i108–22 / 23 | i107–17 | 0.5 / 4.5 V |
| RH mix, hot / cool | i190 | 1 / 3 | 5 / 4 | i108–16 / 24 | i107–16 | 0.5 / 4.5 V |
| Mode, vent / defrost | i187 | 3 / 1 | 5 / 4 | i107–7 / 18 | i108–17 | 4.5 / 0.5 V |
| Intake, recirculate / fresh | i188 | 1 / 3 | 4 / 5 | i107–11 / 21 | i108–19 | 4 / 1 V |

| Module terminal | Function | Diagnostic condition with ignition on |
|---|---|---|
| i108–3 | Blower voltage feedback | At least 4.5 V at minimum airflow |
| i108–4 | Blower control | 1–5 V at minimum airflow |
| i108–21 | Blower relay control | At most 0.7 V with blower on |
| i108–8 | Variable compressor solenoid | Duty-controlled output, 2–12 V with blower and A/C on |

## Front seat heating

The seat heater relay i12 supplies both cushions. Terminal 3 receives battery power from main fuse 35 through i23/B43–5. Terminal 1 receives accessory power from cabin fuse 9 and terminal 2 connects to GB2. Terminal 4 supplies the cushions. The A/C module has separate heater channels and temperature inputs for each seat.

Read each row across the harness from the electrical endpoint to the cushion. Colors apply only at the cushion connector. The two gray wires have different functions.

| Driver circuit | Endpoint | i35/L51 | L57/St2 | St28/St10 | Color |
|---|---|---:|---:|---:|---|
| Supply | i12–4 | 4 | 9 | 1 | Yellow |
| Heater | i108–1 | 3 | 15 | 2 | Black |
| Temperature | i107–15 | 2 | 16 | 3 | Gray |
| Sensor return | i108–7 | 1 | 10 | 4 | Gray |

| Passenger circuit | Endpoint | i31/R51 | R57/St1 | St27/St9 | Color |
|---|---|---:|---:|---:|---|
| Supply | i12–4 | 6 | 9 | 1 | Yellow |
| Heater | i108–5 | 5 | 15 | 2 | Black |
| Temperature | i107–14 | 21 | 16 | 3 | Gray |
| Sensor return | i108–7 | 20 | 10 | 4 | Gray |

The heater grounds are i108–2 (driver) and i108–6 (passenger) at GB1. Temperature inputs span 0–5 V with ignition on. Seatback heater connections are St30/St12 on the driver side and St29/St11 on the passenger side, each with red at 2 and black at 1. The adjustable driver cushion extension uses St32/St14 with red at 2 and black at 3.

Under the passenger seat, R57/St1 carries the seat circuits above. The [Harman Kardon amplifier](audio.md) uses R81 and R82. The amplifier and heater wiring share harness junctions farther upstream, with separate cavities for their circuits.

## Rear seat heating

Where fitted, the rear heater controller uses R83 for power and seat wiring and R84 for the console switches. Its power feeds are independent of the front seat relay.

| Controller | Circuit | Harness path |
|---|---|---|
| R83–5 | Ignition | Cabin fuse 19 via i31/R51–7 |
| R83–14 | Battery | Cabin fuse 27 via i32/R52–8 |
| R83–7 | Ground | Via R151 |

| Function | LH switch C34 | R58/C3 | Controller R84 | RH switch C33 | R58/C3 | Controller R84 |
|---|---:|---:|---:|---:|---:|---:|
| Switch input | 6 | 2 | 6 | 6 | 4 | 8 |
| High indicator | 8 | 1 | 14 | 8 | 5 | 4 |
| Low indicator | 7 | 6 | 16 | 7 | 3 | 2 |

Both switches use cavity 4 for ground through R58/C3–10 to GB3.

| Rear seat path | LH | RH |
|---|---|---|
| Controller to seat | R83–1 → R60/L21–13 → L137–1 | R83–3 → R133–1 |
| Seat to cushion harness | L137–2 → R60/L21–14 → R22/St33–1 | R133–2 → R22/St33–6 |
| Seat to cushion harness | L137–3 → R60/L21–15 → R22/St33–3 | R133–3 → R22/St33–4 |
| Controller to cushion harness | R83–8 → R22/St33–2 | R83–10 → R22/St33–5 |

At R60/L21 the rear LH heater circuits occupy separate cavities from the [LH rear speaker and subwoofer](audio.md) pairs at 1 / 2 and 5 / 6 respectively.

## Reference locations

[Subaru Technical Information System](https://techinfo.subaru.com/), 2022 Legacy / Outback, G2610BE revision 037.

| Coverage | Section and sheet |
|---|---|
| Climate module terminal values | Air Conditioner (Diagnostics), AC-11217, input/output specifications |
| Climate wiring, FB engine | Wiring System, WI-84401 and WI-92144 |
| Front seat heaters without ventilation | Wiring System, WI-84625 and WI-92155. The ventilated branch uses WI-92157. |
| Rear seat heaters | Wiring System, WI-84629 and WI-84630 |
