---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_VEHICLE_AUTOPILOT_MISSION_COORS_TARGET

```c
// 0x49303FCBD8C84B2C
void _TASK_VEHICLE_AUTOPILOT_MISSION_COORS_TARGET(Entity p0, Vector3 p1, float p2, int p3, int p4, float p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x044C8DC0",
 "calls": 1,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "(vehicle, vector, float speed, int style, int mission, float) -> FUN_1444dbd50 -> FUN_1444dba00, shared with 0xA295: a vehicle mission pushed on the vehicle itself (no ped), default style 0x104083; scripts pass 80.0, a style, mission 1 and 10.0, the TASK_VEHICLE_MISSION_COORS_TARGET arguments without the driver; prefix follows 0xB79C's estimate (_TASK_VEHICLE_AUTOPILOT_TO_COORD); sorts before it"
}
```
