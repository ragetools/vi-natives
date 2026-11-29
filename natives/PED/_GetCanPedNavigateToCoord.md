---
ns: PED
confidence: rage.tools estimate low
---
## _GET_CAN_PED_NAVIGATE_TO_COORD

```c
// 0x96F1441FCF093B9A
BOOL _GET_CAN_PED_NAVIGATE_TO_COORD(Entity p0, Vector3 p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A82230",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "PED::_GET_CAN_PED_NAVIGATE_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, coords, float) -> bool: 14433b2c0(ped, coords, float); stored as a byte before TASK_FOLLOW_NAV_MESH_TO_COORD in the story script; the model's estimate; GET_BREAKABLE_VEHICLE_LOCK_OBJECT (context+layout, 0x23d0) after this run would break order with any GET_CA name"
}
```
