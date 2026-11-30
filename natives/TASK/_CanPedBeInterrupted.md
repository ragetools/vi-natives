---
ns: TASK
aliases: ["_IS_MISSION_PED_READY"]
confidence: rage.tools estimate low
---
## _CAN_PED_BE_INTERRUPTED

```c
// 0xE990B8F8DBC86F4F
BOOL _CAN_PED_BE_INTERRUPTED(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C0120",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_CAN_PED_BE_INTERRUPTED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f44a0: true when the ped has no task 0x16B; otherwise searches its subtasks for type 0xD and returns FUN_14134c740(sub, bool); dirtracermallrobbery waits (breaks) while (ped,1) is false"
}
```
