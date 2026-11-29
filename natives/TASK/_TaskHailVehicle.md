---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_HAIL_VEHICLE

```c
// 0x7446FD70077FF260
BOOL _TASK_HAIL_VEHICLE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C69C0",
 "calls": 37,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_TASK_HAIL_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &struct) -> bool: FUN_1444e4a40 forces struct +4 = 2 and +0xc to default 0xAAF21138, then the shared enter-family builders FUN_1444d5d90 (sub-task by type via FUN_1419cdaa0) and FUN_1444d60b0 (script task 0x31, between TASK_DUCK 0x29 and the flee 0x37, so an ENTER_* engine task); sorts between TASK_GUARD_CURRENT_POSITION and TASK_HANDS_UP; purpose guessed"
}
```
