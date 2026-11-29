---
ns: TASK
confidence: rage.tools estimate low
---
## _REFRESH_PED_DEFAULT_TASK

```c
// 0x8A0947B3918CD635
void _REFRESH_PED_DEFAULT_TASK(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C1F80",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "TASK::_REFRESH_PED_DEFAULT_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f2040(ped): intelligence FUN_144da10f0, FUN_14044cb70 picks a task (state checks through FUN_144ef6280 and others), tree +0x650 vfunc +0x40(task, 5), then +0x640 vfunc +0x28; scripts call it after SET_PED_CONFIG_FLAG 164 and STOP_PED_SPEAKING when releasing a ped; sorts between 0x14EE and 0x586E"
}
```
