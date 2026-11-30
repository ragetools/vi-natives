---
ns: TASK
aliases: ["_FOLLOW_AND_CONVERSE_ADD_AVOID_AREAS"]
confidence: rage.tools estimate low
---
## _ENABLE_PED_CONVERSE_BLOCKED_AREAS

```c
// 0x6BE8C71E50E68923
void _ENABLE_PED_CONVERSE_BLOCKED_AREAS(Ped p0, Any p1);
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
 "estimate": "TASK::_ENABLE_PED_CONVERSE_BLOCKED_AREAS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f6910(ped, array): ped task 0xDD (follow-and-converse family), appends each nonzero script-area id to the growable list +0x4a8/+0x4b0; scripts pass _TAG_GET_AREA arrays while task status 60 runs. Must sort before EVALUATE_*."
}
```
