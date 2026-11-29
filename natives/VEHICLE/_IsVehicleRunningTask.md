---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_VEHICLE_RUNNING_TASK

```c
// 0xA6F550B006AEC831
BOOL _IS_VEHICLE_RUNNING_TASK(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A660",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_RUNNING_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh)->bool: vehicle component 144fe39f0 +0x78 task tree, thunk 144f3ea40(tree,0x1df) finds a task of type 0x1df; scripts re-task the vehicle (0x9329.., 0xCAB5..) when it returns 0 and call _CLEAR_VEHICLE_TASKS after it; which task 0x1df is was not resolved"
}
```
