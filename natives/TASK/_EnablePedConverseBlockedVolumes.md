---
ns: TASK
aliases: ["_ENABLE_PED_TASK_VOLUMES"]
confidence: rage.tools estimate low
---
## _ENABLE_PED_CONVERSE_BLOCKED_VOLUMES

```c
// 0xEDAA64445FAD9F75
void _ENABLE_PED_CONVERSE_BLOCKED_VOLUMES(Ped p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044BE230",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_ENABLE_PED_CONVERSE_BLOCKED_VOLUMES",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f67c0(ped, array): ped task 0xDD, appends volume ids to list +0x478/+0x480; scripts pass _CREATE_VOLUME_BY_HASH/_TAG_GET_VOLUME arrays right before TASK_FOLLOW_AND_CONVERSE_WITH_PED; sibling of 0x6BE8 (areas)."
}
```
