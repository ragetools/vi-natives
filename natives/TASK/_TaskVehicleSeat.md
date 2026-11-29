---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_SEAT

```c
// 0x485347F7F7732E64
BOOL _TASK_VEHICLE_SEAT(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044CA2C0",
 "calls": 16,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_TASK_VEHICLE_SEAT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &struct) -> bool: FUN_1444d64c0 uses the enter-family builders FUN_1444d5d90 and FUN_1444d60b0 (script task 0x31); scripts set struct f_4 = 3 and f_44 to an entity; sorts before 0x393B in TASK_VEHICLE_PARK..TASK_VEHICLE_TEMP_ACTION"
}
```
