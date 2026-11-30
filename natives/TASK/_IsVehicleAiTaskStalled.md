---
ns: TASK
aliases: ["_IS_VEHICLE_AI_TASK_ACTIVE"]
confidence: rage.tools estimate low
---
## _IS_VEHICLE_AI_TASK_STALLED

```c
// 0xB574C7AA735A086D
BOOL _IS_VEHICLE_AI_TASK_STALLED(Vehicle p0);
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
 "estimate": "TASK::_IS_VEHICLE_AI_TASK_STALLED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f3e60: vehicle task 0x1DB; true when more than 5000 ms since its +0x2ac time or its +0xd8 value passes a threshold; story returns state 7 with 0x3A8E for a mission vehicle"
}
```
