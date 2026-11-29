---
ns: TASK
confidence: rage.tools estimate low
---
## _FOLLOW_AND_CONVERSE_ADD_AVOID_AREAS

```c
// 0x6BE8C71E50E68923
void _FOLLOW_AND_CONVERSE_ADD_AVOID_AREAS(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044BE1D0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_FOLLOW_AND_CONVERSE_ADD_AVOID_AREAS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f6910(ped, array): same task 0xDD, appends script-area ids to the list +0x4a8/+0x4b0 (7615 fills +0x4b8); scripts feed several GET_SCRIPT_AREA_BY_NAME areas under status 60; which list is avoid/allow is a guess"
}
```
