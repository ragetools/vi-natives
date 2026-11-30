---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_ARTICULATED_JOINT_USE_TARGET

```c
// 0x2EC822AA99C53D68
void _SET_VEHICLE_ARTICULATED_JOINT_USE_TARGET(Vehicle p0, int p1, BOOL p2);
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
 "estimate_evidence": "Vehicle part component, type-3 articulated parts, per-axis (axis<3) entry byte +0x45 = bool; shares joint code with _SET_VEHICLE_ARTICULATED_JOINT_LIMITS/DIGGER_ARM; scripts set axes 2,1,0 to 1 before 0xE385 per-axis values"
}
```
