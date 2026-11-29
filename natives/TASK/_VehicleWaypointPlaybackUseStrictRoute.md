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
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a987d0: same task 0x1d0, byte +0x4b0 bit 0 = bool; called after the 0x15A3 follow-waypoint native with its caller's bool; sorts after 0xB453 and before WAYPOINT_PLAYBACK_GET_IS_AIMING; words guessed"
}
```
