---
ns: VEHICLE
aliases: ["_SET_FIXED_WATER_POSITION"]
confidence: rage.tools estimate low
---
## _SET_FLOATING_IN_PLACE

```c
// 0xEE1A7C2D94AC0B47
void _SET_FLOATING_IN_PLACE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F670",
 "calls": 30,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_FLOATING_IN_PLACE",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle,bool): only boats/amphibians (TASK_BOAT_MISSION/SET_BOAT_ANCHOR-shared components), on enable for types 9..11 resets the buoyancy helper and snapshots position/orientation; scripts set 1 while an anim scene is paused and 0 when it resumes or before driving."
}
```
