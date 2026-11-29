---
ns: TASK
confidence: rage.tools estimate low
---
## _SUB_TASK_PED_IN_SCRIPT_AREA

```c
// 0x9610BF2F2B098A0D
void _SUB_TASK_PED_IN_SCRIPT_AREA(Entity p0, int p1, Entity p2, int p3, unsigned int p4);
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
 "estimate": "TASK::_SUB_TASK_PED_IN_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, area id from _TAG_GET_AREA, ped or 0, int, hash) -> 14447bc20: resolves the ped (CPed 0x94821659), the area via 144f1f810, builds a task (143a5daa0) and gives it with 141a5f680(ped, task, 0x1d); a TASK_ name cannot sort before SUBMIT_SCRIPT_EVENT, so the word is a placeholder"
}
```
