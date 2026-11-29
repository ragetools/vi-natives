---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_ROUTE_TO_COORD

```c
// 0xCAB5B4FC7CB24446
void _TASK_VEHICLE_ROUTE_TO_COORD(Entity p0, Entity p1, Vector3 p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044C9E90",
 "calls": 18,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_ROUTE_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, coord, int, int flags) -> FUN_1444d7bb0: CVehicle, task ctor FUN_141a80980 then FUN_141854450/FUN_141b7e490 as in 0x6031; scripts pass GET_VEHICLE_PED_IS_USING and a coord; name guessed"
}
```
