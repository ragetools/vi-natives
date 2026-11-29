---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_PATH_PROFILE

```c
// 0xEE6A12B8EBB94842
void _SET_PED_PATH_PROFILE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA2A0",
 "calls": 350,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, hash): FUN_144be0310 passes the hash to FUN_143c970b0 on component FUN_144dd79f0; one literal resolves to joaat IgnoreFoliage (17 calls) and calls follow TASK_FOLLOW_WAYPOINT_RECORDING_ADVANCED; handler sits after SET_PED_PATH_CLIMB_COST_MODIFIER; word profile guessed"
}
```
