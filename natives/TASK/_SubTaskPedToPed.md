---
ns: TASK
confidence: rage.tools estimate low
---
## _SUB_TASK_PED_TO_PED

```c
// 0x71AFD7922C6D05A4
void _SUB_TASK_PED_TO_PED(Entity p0, Entity p1, int p2, int p3);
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
 "estimate": "TASK::_SUB_TASK_PED_TO_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, ped or 0, int, int) -> 14447bb30 builds task 143a5daa0 and gives script task 0x1D via 141a5f680, the same number as x12's 0x9610 (area form); used inside OPEN/CLOSE_SEQUENCE_TASK; 0x1D follows TASK_COWER (0x1C) so the true name is likely TASK_C*/TASK_D*, but shipped _SUBMIT_SCRIPT_EVENT and the TAG_ block forbid TASK_ here: placeholder in x12's SUB_TASK family"
}
```
