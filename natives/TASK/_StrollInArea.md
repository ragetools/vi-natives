---
ns: TASK
aliases: ["_SUB_TASK_PED_IN_SCRIPT_AREA"]
confidence: rage.tools estimate low
---
## _STROLL_IN_AREA

```c
// 0x9610BF2F2B098A0D
void _STROLL_IN_AREA(Entity p0, int p1, Ped p2, int p3, Hash p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04464F50",
 "calls": 31,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "TASK::_STROLL_IN_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, area from _TAG_GET_AREA, ped or 0, int, int) -> 144f1f810 resolves the area, builds task 143a5daa0 and gives script task 29 (0x1D) via 141a5f680; a script re-gives it when GET_SCRIPT_TASK_STATUS(ped, 29) is finished; verb is a guess"
}
```
