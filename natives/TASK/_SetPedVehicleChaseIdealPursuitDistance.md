---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_VEHICLE_CHASE_IDEAL_PURSUIT_DISTANCE

```c
// 0xD62F05CC9AB7E9A5
void _SET_PED_VEHICLE_CHASE_IDEAL_PURSUIT_DISTANCE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C3AB0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, float) -> FUN_1444ed9b0 (ped via FUN_14526e340); every call site passes the same ped and distance right after SET_TASK_VEHICLE_CHASE_IDEAL_PURSUIT_DISTANCE (50.0, 25.0); sorts after 0xC86F, before _SET_RADAR_CONFIG_TYPE"
}
```
