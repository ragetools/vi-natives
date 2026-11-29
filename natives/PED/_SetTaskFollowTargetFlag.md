---
ns: PED
confidence: rage.tools estimate low
---
## _SET_TASK_FOLLOW_TARGET_FLAG

```c
// 0x295DD86469A6A4C9
void _SET_TASK_FOLLOW_TARGET_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDBA80",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_TASK_FOLLOW_TARGET_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): FUN_144bdf340 -> ped component FUN_144fab120 +0x12d = b, +0x12e = 0; set to 1 right after TASK_GO_TO_ENTITY on a tagged ped and to 0 at setup/cleanup; sorts after _SET_STAGED_PED_FLAG in the S-run; meaning a guess"
}
```
