---
ns: TASK
confidence: rage.tools estimate low
---
## _ENABLE_PED_SEARCH_VOLUMES

```c
// 0xAE525813EE9C9927
void _ENABLE_PED_SEARCH_VOLUMES(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044BE170",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_ENABLE_PED_SEARCH_VOLUMES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int array); 1444f6a50: ped task 0xdd (144f3ea40) appends the array's values to its list +0x488 (count +0x490, capacity +0x492); scripts pass one volume from _TAG_GET_VOLUME; pair of 0xEDAA64445FAD9F75 (list +0x478)"
}
```
