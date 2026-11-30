---
ns: VEHICLE
aliases: ["_SET_DRIVING_WAYPOINT_HEIGHT_OFFSET"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_DRIVING_WAYPOINT_FORWARD_OFFSET

```c
// 0x545A532061BB3115
void _SET_DRIVING_WAYPOINT_FORWARD_OFFSET(Vehicle p0, float offset);
```

## Parameters
* **p0**:
* **offset**:

## Research
```json
{
 "rva": "0x04A8F240",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle,float): only vehicle type 5..6, waypoint-playback vehicle task in sub-mode 0xc0000 +0x554 = value; boat scripts pass -3/-10 right before _SET_DRIVING_WAYPOINT_LATERAL_OFFSET(veh,15). | blind second reading: _SET_DRIVING_WAYPOINT_FORWARD_OFFSET"
}
```
