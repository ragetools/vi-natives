---
ns: TASK
confidence: rage.tools estimate low
---
## _CLEAR_PED_REACTION_TASK

```c
// 0xE4F44DDCE5829C34
void _CLEAR_PED_REACTION_TASK(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD470",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "TASK::_CLEAR_PED_REACTION_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped); 1444f7620: ped task manager +0x650, active task +0x30 type (+0xd0 & 0x7ff) == 0x192 -> 141121d40(mgr, 3); called after CLEAR_PED_TASKS and before SET_BLOCKING_OF_NON_TEMPORARY_EVENTS; unordered bracket, sits between _CLEAR_PED_DESIRED_MOVE_BLEND_RATIO and CLEAR_PED_SECONDARY_TASK so the name is CLEAR_PED_[E-S]...; task 0x192 not identified"
}
```
