---
ns: TASK
confidence: rage.tools estimate low
---
## _UPDATE_PED_TASK_TARGET_PARAMS

```c
// 0x8852786E0E699005
void _UPDATE_PED_TASK_TARGET_PARAMS(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CBD10",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_UPDATE_PED_TASK_TARGET_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, struct*): FUN_144dd79f0 component; script object {f_8 float 1.5/2.0, f_C int, f_10 int} copied (FUN_1431c7fd0), FUN_140d498f0 finds the active task (FUN_14529f360/FUN_140e5d170, priority check FUN_1451565c0) and calls its vfunc +0x448 with it; followed by SET_PED_COMBAT_ABILITY / _TASK_INTIMIDATED_2; what the params tune is unknown"
}
```
