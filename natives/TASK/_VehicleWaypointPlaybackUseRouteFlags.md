---
ns: TASK
confidence: rage.tools estimate low
---
## _VEHICLE_WAYPOINT_PLAYBACK_USE_ROUTE_FLAGS

```c
// 0xB453528FA42C4386
void _VEHICLE_WAYPOINT_PLAYBACK_USE_ROUTE_FLAGS(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A97120",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "TASK::_VEHICLE_WAYPOINT_PLAYBACK_USE_ROUTE_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool, bool) -> 144a988a0: vehicle waypoint task 0x1d0 (144a98810, driver task of the vehicle) byte +0x4b0 bit 3 = first bool, bit 2 = second; called (veh, 1, 1) right after TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING variants; bit meanings unread"
}
```
