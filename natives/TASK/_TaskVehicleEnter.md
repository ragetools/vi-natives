---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_ENTER

```c
// 0xF0472BBAAAD07D6D
BOOL _TASK_VEHICLE_ENTER(Entity p0, Any* p1, int p2, BOOL p3);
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
 "rva": "0x044C94B0",
 "calls": 32,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "TASK::_TASK_VEHICLE_ENTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &struct, int, bool) -> bool: FUN_1444da000, the same enter-family builders as 0x36B0 (FUN_1444d60b0, script task 0x31); scripts build the struct target from a vehicle (func_0077C2(vehicle)) inside a sequence; sorts between TASK_VEHICLE_DRIVE_WANDER and TASK_VEHICLE_ESCORT"
}
```
