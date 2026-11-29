---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_INTIMIDATED_PED_IN_STATE

```c
// 0xAE84EAB9CE6D3355
BOOL _IS_INTIMIDATED_PED_IN_STATE(Entity p0, int p1);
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
 "estimate": "TASK::_IS_INTIMIDATED_PED_IN_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f42a0(ped, int): task type 0x16E in tree +0x650, returns task+0x320 == int; scripts pass 1/2/5/6; task 0x16E unidentified (INTIMIDATED from the earlier estimate and _TASK_INTIMIDATED_2 in the TASK block); sorts after 0x28F0 and before IS_MOVE_BLEND_RATIO_RUNNING"
}
```
