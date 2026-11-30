---
ns: TASK
aliases: ["_FORCE_HELI_TASK_TIMEOUT"]
confidence: rage.tools estimate low
---
## _EXTEND_VEHICLE_TASK_TIMEOUT

```c
// 0x424322D68CD4480D
BOOL _EXTEND_VEHICLE_TASK_TIMEOUT(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BE2F0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_EXTEND_VEHICLE_TASK_TIMEOUT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f66c0: vehicle intelligence task 0x1ce; FUN_1449f7f80 sets flags 0xe0 at +0x2f0 and stores the int at +0x390; true when the task exists. One call passes 20000 before a vehicle drive wrapper."
}
```
