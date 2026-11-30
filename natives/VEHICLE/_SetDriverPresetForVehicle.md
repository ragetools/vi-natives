---
ns: VEHICLE
aliases: ["_SET_DRIVER_AI_STATE"]
confidence: rage.tools estimate low
---
## _SET_DRIVER_PRESET_FOR_VEHICLE

```c
// 0xF695BB46F6B5FD33
void _SET_DRIVER_PRESET_FOR_VEHICLE(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C120",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_DRIVER_PRESET_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle driver-AI component (shared with TASK_HELI_CHASE) +0xcc8 state machine switched to table entry for int<33 if differs from +0xe78; scripts pass 16 before waypoint playback, 4 for racing, 0 to reset."
}
```
