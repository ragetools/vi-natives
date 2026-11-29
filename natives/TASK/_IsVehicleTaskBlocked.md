---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_VEHICLE_TASK_BLOCKED

```c
// 0x684CDB00D4E6FA8F
BOOL _IS_VEHICLE_TASK_BLOCKED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0CC0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_VEHICLE_TASK_BLOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f3b90(vehicle): driver AI FUN_144e24670 +0x1320 (FUN_1402f9900) true, else the active vehicle task (FUN_145403690) +0x334 bit 0, else its sub-object (FUN_1449a99e0) +0x298 > 2; a mission waits for it before checking script task 207; meaning guessed"
}
```
