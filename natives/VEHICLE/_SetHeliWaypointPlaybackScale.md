---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_HELI_WAYPOINT_PLAYBACK_SCALE

```c
// 0x1003CB0EF3DBFA1A
void _SET_HELI_WAYPOINT_PLAYBACK_SCALE(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C32D0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_HELI_WAYPOINT_PLAYBACK_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "Heli/blimp (+0xFA 5 or 6): heli task 0x1ff float +0x878 = value; scripts pass 1.0 beside roll/pitch/steer bias and TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING"
}
```
