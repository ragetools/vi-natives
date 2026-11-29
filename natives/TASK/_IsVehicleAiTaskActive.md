---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_VEHICLE_AI_TASK_ACTIVE

```c
// 0xB574C7AA735A086D
BOOL _IS_VEHICLE_AI_TASK_ACTIVE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0C00",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_VEHICLE_AI_TASK_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f3e60(vehicle): vehicle intelligence task 0x1db -> FUN_1449e13f0; story returns state 7 when it or 0x3A8E holds for a mission vehicle; task 0x1db unidentified; sorts below _IS_VEHICLE_RUNNING_SCRIPT_TASK"
}
```
