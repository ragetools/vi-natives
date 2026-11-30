---
ns: VEHICLE
aliases: ["_SET_MISSION_TRAIN_KEEP_LOADED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_OVERRIDE_TRAIN_STATION_STOP

```c
// 0x7A846B2858D4E40C
void _SET_OVERRIDE_TRAIN_STATION_STOP(Vehicle train, BOOL toggle);
```

## Parameters
* **train**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A90810",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Only vehicle types 0xc..0xe (trains); sets bit 5 of the train record; scripts call it with 1 around SET_TRAIN_CRUISE_SPEED 0. | third blind reading agrees: _SET_OVERRIDE_TRAIN_STATION_STOPS"
}
```
