---
ns: TASK
confidence: rage.tools estimate medium
---
## _EXIT_PED_SCENARIO_TOWARDS_COORD

```c
// 0x6F9534D741E19A55
void _EXIT_PED_SCENARIO_TOWARDS_COORD(Entity p0, BOOL p1, Vector3 p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044BDE00",
 "calls": 183,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "TASK::_EXIT_PED_SCENARIO_TOWARDS_COORD",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among CLOSE_SEQUENCE_TASK < CUFF_PED < DOES_BLIP_EXIST < DOES_STREAMED_TXD_EXIST < EXIT_PED_SCENARIO_TOWARDS_COORD < EVALUATE_PED_CARRIABLE_STRUGGLE_AVAILABLE < GET_ACTIVE_VEHICLE_MISSION_TYPE < GET_WAYPOINT_COORDS < GET_BLIP_COORDS; FUN_145e536b0(ped, bool, vector): checks ped class bits (0xe8 & 0x380000) == 0x180000, optional coord (FLT_MAX = none), raises event 0"
}
```
