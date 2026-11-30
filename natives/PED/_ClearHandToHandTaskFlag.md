---
ns: PED
aliases: ["_CLEAR_HAND_TO_HAND_COMBAT_TASK"]
confidence: rage.tools estimate low
---
## _CLEAR_HAND_TO_HAND_TASK_FLAG

```c
// 0x6652173C0D388D13
void _CLEAR_HAND_TO_HAND_TASK_FLAG(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7AF0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_HAND_TO_HAND_TASK_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped): if the intelligence component's active task list holds type 0x89 (melee), finds that task and clears bit 1 of byte +0x133; shares the melee-task finder with _SET_PED_MELEE_ACTION"
}
```
