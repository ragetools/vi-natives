---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_PED_RUNNING_ITEM_USE_TASK

```c
// 0xB5664A396CABC709
BOOL _IS_PED_RUNNING_ITEM_USE_TASK(Ped p0, BOOL p1);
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
 "estimate_evidence": "FUN_1444f4010: task 0x1C3 in tree +0x650 (or +0x658 when the bool is set), else the ped item interaction with +0x770 == 0xB and FUN_1412a8910 true; story treats it as already done"
}
```
