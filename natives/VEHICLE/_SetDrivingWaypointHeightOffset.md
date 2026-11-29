---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_DRIVING_WAYPOINT_HEIGHT_OFFSET

```c
// 0x545A532061BB3115
void _SET_DRIVING_WAYPOINT_HEIGHT_OFFSET(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F240",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_DRIVING_WAYPOINT_HEIGHT_OFFSET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> only vehicle type byte +0xFA 5..6, vehicle task 0x1d0 (144a98810) in sub-mode 0xc0000: +0x554 = value; scripts pass -3, -10 and call _SET_DRIVING_WAYPOINT_LATERAL_OFFSET right after; same task as 0xC498; height is a guess"
}
```
