---
ns: VEHICLE
confidence: rage.tools exe-behaviour
---
## _STOP_VEHICLE_HORN

```c
// 0xF11E7CCD193A47CC
void _STOP_VEHICLE_HORN(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A95A40",
 "calls": 36,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(vehicle) -> FUN_144a9a770 -> FUN_14158b360(veh, 0): posts the vehicle signal hashed 0x3E34681F = \"HORN\" with value 0; scripts call it when the horn control is released after 0x73018455AC002583(veh, -1) on press, and on cleanup; STOP_BRINGING_VEHICLE_TO_HALT < STOP_VEHICLE_HORN < TASK_FOLLOW_WAYPOINT_RECORDING_ADVANCED"
}
```
