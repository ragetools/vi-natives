---
ns: TASK
aliases: ["_SET_TASK_VEHICLE_WAYPOINT_PLAYBACK_PARAMS"]
confidence: rage.tools estimate low
---
## _SET_TEMP_VEHICLE_TASK_PARAMS

```c
// 0xA0B7BC9237C2D41B
void _SET_TEMP_VEHICLE_TASK_PARAMS(Vehicle p0, BOOL p1, int p2, float p3, int p4, BOOL p5, BOOL p6);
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
 "estimate": "TASK::_SET_TEMP_VEHICLE_TASK_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444ed670: vehicle task 0x1df: three bools into bits 5-7 of +0x510, ints +0x590/+0x594 when nonzero, float +0x598 when >0; one call on a drone (1,5000,-1.0,1700,1,1); noun a guess"
}
```
