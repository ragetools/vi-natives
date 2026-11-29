---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_AMBIENT_VEHICLE_RANGE_MULTIPLIER

```c
// 0x3210EACB106ACAB4
void _CLEAR_AMBIENT_VEHICLE_RANGE_MULTIPLIER();
```

## Research
```json
{
 "rva": "0x04A7F920",
 "calls": 11,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "no args: 143109200(1.0f) writes DAT_14a4a7d1c, the float SET_AMBIENT_VEHICLE_RANGE_MULTIPLIER_THIS_FRAME (0xFA3FF61B2CBDA50C) sets through the thunk at 144aa4180; called on cleanup beside ENABLE_AMBIENT_ROAD_POPULATION/SET_RANDOM_BOATS; sorts CLEAR_AM between the CLEAR_AL pair and CLEAR_LAST_DRIVEN_VEHICLE"
}
```
