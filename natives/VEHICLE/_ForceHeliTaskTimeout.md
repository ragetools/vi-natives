---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _FORCE_HELI_TASK_TIMEOUT

```c
// 0x424322D68CD4480D
BOOL _FORCE_HELI_TASK_TIMEOUT(Entity p0, int p1);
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
 "estimate": "VEHICLE::_FORCE_HELI_TASK_TIMEOUT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int) -> bool; 1444f66c0: vehicle component 144fe39f0 +0x78 task 0x1ce (1408a3b20), 1449f7f80(task, int); one call with 20000 before a vehicle task wrapper; sorts after EVALUATE_PED_CARRIABLE_STRUGGLE_AVAILABLE"
}
```
