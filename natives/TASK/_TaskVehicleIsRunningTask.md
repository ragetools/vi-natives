---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_IS_RUNNING_TASK

```c
// 0xB3BF6B4F52778969
BOOL _TASK_VEHICLE_IS_RUNNING_TASK(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C9960",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_TASK_VEHICLE_IS_RUNNING_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: FUN_1444d8ea0 looks for task 0x1ce in the vehicle intelligence (FUN_144fe39f0, FUN_144eb7510); scripts test it beside _IS_VEHICLE_RUNNING_SCRIPT_TASK(veh, 245/78/211/209); which task 0x1ce is stays open"
}
```
