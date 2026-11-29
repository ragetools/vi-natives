---
ns: TASK
confidence: rage.tools estimate low
---
## _CLEAR_SPECIFIC_PED_TASK

```c
// 0x8D9A217ED906DA86
void _CLEAR_SPECIFIC_PED_TASK(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD760",
 "calls": 48,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "TASK::_CLEAR_SPECIFIC_PED_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f7260(ped): if component flag (+0x11 & 8), finds task type 0x156 in tree +0x650 and aborts it (FUN_140481d80); called with CLEAR_PED_TASKS, CLEAR_PED_SECONDARY_TASK, _HIDE_PED_WEAPONS, before TASK_ENTER_VEHICLE; task 0x156 unidentified; sorts CLEAR_SEQUENCE_TASK < it < CLEAR_VEHICLE_TASKS_*"
}
```
