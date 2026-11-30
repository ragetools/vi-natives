---
ns: TASK
confidence: rage.tools estimate low
---
## _VEHICLE_WAYPOINT_PLAYBACK_USE_STRICT_ROUTE

```c
// 0xBCAEA8542F700DA7
void _VEHICLE_WAYPOINT_PLAYBACK_USE_STRICT_ROUTE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A97190",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_VEHICLE_WAYPOINT_PLAYBACK_USE_STRICT_ROUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "Same vehicle waypoint task as 0xB453, byte +0x4b0 bit 0 = bool; called after the follow-waypoint native with its caller's bool."
}
```
