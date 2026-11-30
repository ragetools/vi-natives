---
ns: VEHICLE
aliases: ["_SET_VEHICLE_SLOW_DOWN_FOR_COMBAT"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_SLOW_AT_CORNERS

```c
// 0x93B1AD06A957D264
void _SET_VEHICLE_SLOW_AT_CORNERS(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A946C0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_SLOW_AT_CORNERS",
 "estimate_confidence": "low",
 "estimate_evidence": "Driver-AI component (index 0x11) flags +0x14 bit 4 with change notify 0x24; scripts set 1 next to TASK_VEHICLE_FOLLOW_WAYPOINT_RECORDING; noun guessed"
}
```
