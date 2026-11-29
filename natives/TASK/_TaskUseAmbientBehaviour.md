---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_USE_AMBIENT_BEHAVIOUR

```c
// 0x5A6D974A56FD1096
void _TASK_USE_AMBIENT_BEHAVIOUR(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C8940",
 "calls": 26,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "TASK::_TASK_USE_AMBIENT_BEHAVIOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> FUN_1444dd300: script task 4 (just below TASK_ANIMAL_ALERTED's 5, so an A-named engine task); scripts call it after CLEAR_PED_TASKS and SET_PED_CAN_RAGDOLL on story peds; the anchor before it, TASK_ANIMAL_UNALERTED at 0x44c88d0, uses script task 0xbe and is misnamed (it sorts in TASK_TURN..TASK_USE)"
}
```
