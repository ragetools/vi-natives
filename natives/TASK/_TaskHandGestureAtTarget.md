---
ns: TASK
aliases: ["_TASK_HAIL_VEHICLE"]
confidence: rage.tools estimate low
---
## _TASK_HAND_GESTURE_AT_TARGET

```c
// 0x7446FD70077FF260
BOOL _TASK_HAND_GESTURE_AT_TARGET(Entity p0, Any p1);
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
 "estimate": "TASK::_TASK_HAND_GESTURE_AT_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444e4a40: forces struct +4 = 2 and +0xc to default 0xAAF21138, then the same struct-task builders as 0xCEEF (FUN_1444d5d90, FUN_1444d60b0); returns success; noun a guess"
}
```
