---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_RESET_PED_SCENARIO_STATE

```c
// 0x1747ECB9021335F9
BOOL _TASK_RESET_PED_SCENARIO_STATE(Entity p0);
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
 "estimate_evidence": "confidence:low: (ped) -> bool; 14446d5d0: ped (14526e340), task tree +0x650 query 0x72 with flag +0x599/+0xd0 test, then ECS component 0x3d (144fbf8e0) list cleared (14098c830 -> 1414d43f0 loop); called right after CLEAR_PED_TASKS_IMMEDIATELY / SET_PED_SHOULD_PLAY_IMMEDIATE_SCENARIO_EXIT; sorts after 0xC4D79D4D2E1E1788 and before TERMINATE_THREAD"
}
```
