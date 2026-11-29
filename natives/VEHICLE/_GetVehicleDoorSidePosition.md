---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_DOOR_SIDE_POSITION

```c
// 0x81289C2011ED8A5D
Entity _GET_VEHICLE_DOOR_SIDE_POSITION(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A86550",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "VEHICLE::_GET_VEHICLE_DOOR_SIDE_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle, bool -> CVehicle vfunc +0x450 writes a Vector3; scripts pick side 0/1 (their case 3 uses bone 9) as the target of TASK_FOLLOW_NAV_MESH_TO_COORD after TASK_EXIT_TRANSPORT"
}
```
