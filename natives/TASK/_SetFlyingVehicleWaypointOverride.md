---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_FLYING_VEHICLE_WAYPOINT_OVERRIDE

```c
// 0x54D905CE96338FCF
void _SET_FLYING_VEHICLE_WAYPOINT_OVERRIDE(Entity p0, BOOL p1, float p2, Vector3 p3, Entity p4, float p5, float p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x044C3170",
 "calls": 39,
 "arg_cells": 10,
 "return_cells": 0,
 "estimate": "TASK::_SET_FLYING_VEHICLE_WAYPOINT_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "Heli-only (+0xFA == 5): sets driver flag bit 21, heli task 0x1ff +0x368 bit0 = toggle, +0x5f4 = clamp(scale,1,10), wraps a heading; scripts pass coords/default entity during waypoint recordings"
}
```
