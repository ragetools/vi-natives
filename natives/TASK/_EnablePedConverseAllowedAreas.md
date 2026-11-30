---
ns: TASK
aliases: ["_FOLLOW_AND_CONVERSE_ADD_AREAS"]
confidence: rage.tools estimate low
---
## _ENABLE_PED_CONVERSE_ALLOWED_AREAS

```c
// 0x7615D0A185F4B2AC
void _ENABLE_PED_CONVERSE_ALLOWED_AREAS(Ped p0, Any p1);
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
 "estimate": "TASK::_ENABLE_PED_CONVERSE_ALLOWED_AREAS",
 "estimate_confidence": "low",
 "estimate_evidence": "ped task type 0xDD in tree +0x650: appends each non-zero script-area id of the array to its u32 list +0x4b8 (grows by 16); scripts pass _TAG_GET_AREA arrays while script task 60 runs, near _IS_PED_INVESTIGATING"
}
```
