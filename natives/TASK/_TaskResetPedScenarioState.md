---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_RESET_PED_SCENARIO_STATE

```c
// 0x1747ECB9021335F9
BOOL _TASK_RESET_PED_SCENARIO_STATE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04468AB0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_TASK_RESET_PED_SCENARIO_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "14446d5d0: ped (0x9c handle), task tree +0x650 queried for task 0x72 with flag tests, then ECS component list cleared (14098c830); called right after SET_PED_SHOULD_PLAY_IMMEDIATE_SCENARIO_EXIT / CLEAR_PED_TASKS_IMMEDIATELY"
}
```
