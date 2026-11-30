---
ns: VEHICLE
aliases: ["_GET_VEHICLE_DOOR_SIDE_POSITION"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_DOORWAY_POSITION

```c
// 0x81289C2011ED8A5D
Entity _GET_VEHICLE_DOORWAY_POSITION(Vehicle p0, BOOL p1);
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
 "estimate": "VEHICLE::_GET_VEHICLE_DOORWAY_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "CVehicle vfunc +0x450 writes a Vector3 for a bool side; scripts add a small offset and send peds there with TASK_FOLLOW_NAV_MESH_TO_COORD after exiting the vehicle."
}
```
