---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _TASK_VEHICLE_CRUISE

```c
// 0xCA3844AB49934A59
BOOL _TASK_VEHICLE_CRUISE(Vehicle p0, int p1, float speed, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **speed**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044C8FB0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "FUN_1444dae40: CVehicle, vehicle-type byte +0xfa must be in a mask, returns 0 when the last arg is 0; vehicle mission with default style 0x104083 and the drive-wander/escort helpers; one call after CLEAR_PED_TASKS/_CLEAR_VEHICLE_TASKS (veh,0,17.88,int); noun guessed | third blind reading agrees: _TASK_VEHICLE_CRUISE"
}
```
