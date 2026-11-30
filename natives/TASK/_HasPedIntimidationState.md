---
ns: TASK
aliases: ["_IS_INTIMIDATED_PED_IN_STATE"]
confidence: rage.tools estimate low
---
## _HAS_PED_INTIMIDATION_STATE

```c
// 0xAE84EAB9CE6D3355
BOOL _HAS_PED_INTIMIDATION_STATE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C0300",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_HAS_PED_INTIMIDATION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f42a0: task 0x16E in ped tree +0x650, returns task+0x320 == state; scripts pass 1/2/5/6 and then give _TASK_INTIMIDATED_2, so 0x16E is likely the intimidated task"
}
```
