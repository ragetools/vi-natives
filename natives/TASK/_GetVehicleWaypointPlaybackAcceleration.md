---
ns: TASK
confidence: rage.tools exe-behaviour
---
## _GET_VEHICLE_WAYPOINT_PLAYBACK_ACCELERATION

```c
// 0x6BC62C6CCDC75E99
float _GET_VEHICLE_WAYPOINT_PLAYBACK_ACCELERATION(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A87310",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> float: the vehicle's waypoint task (144a98810, task type 0x1d0) +0x468, which _VEHICLE_WAYPOINT_PLAYBACK_OVERRIDE_ACCELERATION writes (controller +0x450, 144a155d0 stores +0x18); scripts set 0.25 when this differs from 0.25; TYRES_CAN_BURST < it < WAYPOINT_PROGRESS"
}
```
