---
ns: TASK
confidence: rage.tools estimate low
---
## _FOLLOW_AND_CONVERSE_ADD_AREAS

```c
// 0x7615D0A185F4B2AC
void _FOLLOW_AND_CONVERSE_ADD_AREAS(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044BE110",
 "calls": 24,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_FOLLOW_AND_CONVERSE_ADD_AREAS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f6ba0(ped, array): task type 0xDD in tree +0x650, appends each non-zero script-area id (GET_SCRIPT_AREA_BY_NAME results) to the u32 list +0x4b8/+0x4c0; scripts call it while GET_SCRIPT_TASK_STATUS(ped,60)==1 after 0x18C6 (TASK_FOLLOW_AND_CONVERSE_WITH_PED, model-listed); siblings AE52 +0x488, 6BE8 +0x4a8, EDAA +0x478; list meanings unknown"
}
```
