---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_CRUISE

```c
// 0xCA3844AB49934A59
BOOL _TASK_VEHICLE_CRUISE(Entity p0, int p1, float p2, int p3);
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
 "rva": "0x044C8FB0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "TASK::_TASK_VEHICLE_CRUISE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int, float, int) -> bool: FUN_1444dae40, vehicle mission script task 0xd3 with default style 0x104083; one call after CLEAR_PED_TASKS and _CLEAR_VEHICLE_TASKS with (vehicle, 0, 17.88, int); sorts between TASK_VEHICLE_CHASE and 0x36B0 (_TASK_VEHICLE_DOOR_INTERACT)"
}
```
