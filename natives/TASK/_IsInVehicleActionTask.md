---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_IN_VEHICLE_ACTION_TASK

```c
// 0x850F4949D168964B
BOOL _IS_IN_VEHICLE_ACTION_TASK(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0010",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_IN_VEHICLE_ACTION_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f45f0(vehicle): vehicle intelligence FUN_1451a56b0(+0x78, task 0x1f0) non-null; story treats it like IS_VEHICLE_IN_BURNOUT when deciding a vehicle is moving; task 0x1f0 unidentified"
}
```
