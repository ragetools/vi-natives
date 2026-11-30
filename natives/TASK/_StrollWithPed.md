---
ns: TASK
aliases: ["_SUB_TASK_PED_TO_PED"]
confidence: rage.tools estimate low
---
## _STROLL_WITH_PED

```c
// 0x71AFD7922C6D05A4
void _STROLL_WITH_PED(Entity p0, Ped p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04464FF0",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "TASK::_STROLL_WITH_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, ped or 0, int, int) -> 14447bb30 builds the same task 143a5daa0 with a target ped instead of an area and gives script task 29 (0x1D), the area form being 0x9610; used inside OPEN/CLOSE_SEQUENCE_TASK"
}
```
