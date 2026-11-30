---
ns: TASK
aliases: ["_SET_FISHING_ANIM_RATE"]
confidence: rage.tools estimate low
---
## _SET_FISHING_PED_ANIM_RATE

```c
// 0x8CFC4B146284F076
BOOL _SET_FISHING_PED_ANIM_RATE(Ped p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8F4E0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_SET_FISHING_PED_ANIM_RATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,float)->bool: ped's task 0x1bb from the task tree, +0x810 = value, true when the task exists; fishing code passes 1.0 or a value in fishing states 5/6 right before the rod-flag native 0x0F45(ped,256,0)."
}
```
