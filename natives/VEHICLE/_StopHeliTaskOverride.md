---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _STOP_HELI_TASK_OVERRIDE

```c
// 0x559F02CA6A239557
void _STOP_HELI_TASK_OVERRIDE(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD0F0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_STOP_HELI_TASK_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "only for vehicle type 5..6 (heli): intelligence component task 0x1ff, stores -1.0f at +0x878; script calls it on arrival at a waypoint-recording coord before TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING"
}
```
