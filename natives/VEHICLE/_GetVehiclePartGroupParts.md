---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_PART_GROUP_PARTS

```c
// 0x6E0B2C1768B0DA7B
BOOL _GET_VEHICLE_PART_GROUP_PARTS(Entity p0, unsigned int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x02B78C70",
 "calls": 19,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_PART_GROUP_PARTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh, group hash, &array) -> bool; callee 142b7b530 reads the damage component (FUN_144db7b80) or the model list FUN_140389ab0+0x1c/+0x20 and fills a script array (FUN_141899e20); scripts loop the array into _SET_VEHICLE_PART_PARAMETER(veh, part, param, ..)"
}
```
