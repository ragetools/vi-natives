---
ns: TASK
aliases: ["_ENABLE_PED_SEARCH_VOLUMES"]
confidence: rage.tools estimate low
---
## _ENABLE_PED_CONVERSE_ALLOWED_VOLUMES

```c
// 0xAE525813EE9C9927
void _ENABLE_PED_CONVERSE_ALLOWED_VOLUMES(Ped p0, Any p1);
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
 "estimate": "TASK::_ENABLE_PED_CONVERSE_ALLOWED_VOLUMES",
 "estimate_confidence": "low",
 "estimate_evidence": "same ped task 0xDD as 0x7615D0A185F4B2AC, appends the array's values to its second list +0x488 (count +0x490, capacity +0x492); scripts pass one volume from _TAG_GET_VOLUME"
}
```
