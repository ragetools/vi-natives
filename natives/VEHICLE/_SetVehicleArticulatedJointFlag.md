---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_ARTICULATED_JOINT_FLAG

```c
// 0xE6589CA2122D5D42
void _SET_VEHICLE_ARTICULATED_JOINT_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91E40",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_ARTICULATED_JOINT_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9f0b0: component 0x15 (14518cf60) parts list +0x28/+0x24, for every part whose vfunc +0x40 returns 3, byte +0x6f = bool; set to 1 at vehicle setup with 0xD1C9 and 0x2EC8; family words from the neighbours' estimates; before 0x4491"
}
```
