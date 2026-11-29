---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_PED_DATA

```c
// 0x347FA2EDFFEA438B
BOOL _TAG_GET_PED_DATA(unsigned int p0, unsigned int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044673D0",
 "calls": 146,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "144473560 -> 1429f3be0(mgr, tag, scope, 0) copies a 64-byte record to arg3 and returns found; same handler shape as shipped _TAG_GET_VEHICLE_DATA (144471f00) and _TAG_GET_VOLUME_DATA, and like them it lies directly before its type's getter (_TAG_GET_PED, next handler); scripts use its position and heading for TASK_START_SCENARIO_AT_POSITION of the tagged ped"
}
```
