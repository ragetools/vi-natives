---
ns: TASK
aliases: ["_GET_PED_SCRIPT_STATE"]
confidence: rage.tools estimate low
---
## _GET_TASK_STATE_FOR_PED

```c
// 0x54F7DAE69D416CF8
int _GET_TASK_STATE_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CC1E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_GET_TASK_STATE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Ped task component (144da10f0) +0x120 lookup of task type 0x3c (helper shared with GET_IS_TASK_ACTIVE), returns its sign-extended state byte or -1; one site compares the player's value with 3"
}
```
