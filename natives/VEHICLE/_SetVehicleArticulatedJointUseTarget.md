---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_ARTICULATED_JOINT_USE_TARGET

```c
// 0x2EC822AA99C53D68
void _SET_VEHICLE_ARTICULATED_JOINT_USE_TARGET(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A91F00",
 "calls": 14,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_ARTICULATED_JOINT_USE_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, axis<3, bool) -> same component 0x15 type-3 parts, entry axis +0x45 byte = bool; always called before 0xE385B1084ABE6B63 on axes 2,1,0"
}
```
