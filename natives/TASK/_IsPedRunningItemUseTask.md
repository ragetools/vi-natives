---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_PED_RUNNING_ITEM_USE_TASK

```c
// 0xB5664A396CABC709
BOOL _IS_PED_RUNNING_ITEM_USE_TASK(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C0860",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_IS_PED_RUNNING_ITEM_USE_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f4010(ped, bool): task 0x1c3 in tree +0x650 (or +0x658 when the bool is set), else the ped item interaction (FUN_144f3e9a0) with +0x770 == 0xb and FUN_1412a8910(i,1,1); story passes 1; sorts _IS_PED_RIDING_ON_VEHICLE..IS_PED_RUNNING_TASK_ITEM_INTERACTION, so IS_PED_RUNNING_[A-T]*"
}
```
