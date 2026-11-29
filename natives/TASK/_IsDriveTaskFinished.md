---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_DRIVE_TASK_FINISHED

```c
// 0xB3B4C0C5D125F2C1
BOOL _IS_DRIVE_TASK_FINISHED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BFE40",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_IS_DRIVE_TASK_FINISHED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f4790(vehicle): vehicle intelligence task 0x1e2 (the task 0xC6FC reads) -> FUN_144a0e2a0, and true when the vehicle has no such task; story ends a boat leg (_CLEAR_VEHICLE_TASKS, callback) when the boat is stopped or this holds; bracket unordered (HAS_STREAMED_TXD_LOADED..BUSYSPINNER_IS_ON), chosen to sort after IS_BLIP_ATTACHED_TO_ANY_ENTITY"
}
```
