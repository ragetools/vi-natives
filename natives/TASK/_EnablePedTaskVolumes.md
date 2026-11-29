---
ns: TASK
confidence: rage.tools estimate low
---
## _ENABLE_PED_TASK_VOLUMES

```c
// 0xEDAA64445FAD9F75
void _ENABLE_PED_TASK_VOLUMES(Entity p0, Any* p1);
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
 "estimate": "TASK::_ENABLE_PED_TASK_VOLUMES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int array); 1444f67c0 is the same as 0xAE525813EE9C9927 on task 0xdd list +0x478 (+0x480/+0x482); volumes from _TAG_GET_VOLUME before SET_PED_CONFIG_FLAG 36; sorts after it and before EVALUATE_PED_CARRIABLE_STRUGGLE_AVAILABLE"
}
```
