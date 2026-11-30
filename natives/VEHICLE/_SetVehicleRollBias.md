---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_ROLL_BIAS

```c
// 0x67096786675FFCB9
void _SET_VEHICLE_ROLL_BIAS(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A94480",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, float) -> FUN_144a9c7b0: component FUN_144ec2d10 float +0x100, the neighbour of 0x112F's +0x104; same call groups as SET_VEHICLE_STEER_BIAS (1.0, 0, -0.1, -1.0); bracket _SET_VEHICLE_ROAD_LINK_FORCED..SET_VEHICLE_SEARCHLIGHT fits ROLL"
}
```
