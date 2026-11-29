---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_TASK_VEHICLE_WAYPOINT_PLAYBACK_PARAMS

```c
// 0xA0B7BC9237C2D41B
void _SET_TASK_VEHICLE_WAYPOINT_PLAYBACK_PARAMS(Entity p0, BOOL p1, int p2, float p3, int p4, BOOL p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x044C3EB0",
 "calls": 1,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "TASK::_SET_TASK_VEHICLE_WAYPOINT_PLAYBACK_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool, int, float, int, bool, bool) = 8 cells; one call (airportheistdrone) with (drone, 1, 5000, -1.0, 1700, 1, 1); handler not followed; name is the earlier estimate; sorts after SET_TASK_VEHICLE_CHASE_IDEAL_PURSUIT_DISTANCE"
}
```
