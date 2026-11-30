---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING_ADVANCED

```c
// 0x34E64E76400AF82E
void _TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING_ADVANCED(Entity p0, Entity p1, Any p2, Any p3, Any p4, Any p5, Any* p6, Any p7, Any p8, Any p9, Any* p10, Any p11, Any p12, Any p13);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:
* **p11**:
* **p12**:
* **p13**:

## Research
```json
{
 "rva": "0x04A95BE0",
 "calls": 165,
 "arg_cells": 16,
 "return_cells": 0,
 "evidence": "(ped, vehicle, 12-cell struct by value) -> FUN_1459b17d0, which checks the recording with FUN_141ca4790 (the GET_IS_WAYPOINT_RECORDING_LOADED callee), clamps start and end index, defaults speed to 256 and starts the driver task; the struct form of TASK_FOLLOW_WAYPOINT_RECORDING_ADVANCED (previous handler); sorts before the flat TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING"
}
```
