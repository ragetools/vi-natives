---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_DOOR_INTERACT

```c
// 0x36B0DA5231CFE40B
BOOL _TASK_VEHICLE_DOOR_INTERACT(Entity p0, Any* p1, int p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044C9020",
 "calls": 14,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "TASK::_TASK_VEHICLE_DOOR_INTERACT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &struct, int, bool) -> bool: FUN_1444dab90 fills the enter-family struct (FUN_145bee410, target from a vehicle) and calls FUN_1444d60b0 (script task 0x31) with helpers FUN_144f1bf10, FUN_142fff3d0; sorts between TASK_VEHICLE_CHASE and TASK_VEHICLE_DRIVE_TO_COORD"
}
```
