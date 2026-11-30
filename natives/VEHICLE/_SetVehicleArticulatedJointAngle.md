---
ns: VEHICLE
aliases: ["_SET_VEHICLE_ARTICULATED_JOINT_TARGET"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_ARTICULATED_JOINT_ANGLE

```c
// 0xE385B1084ABE6B63
void _SET_VEHICLE_ARTICULATED_JOINT_ANGLE(Vehicle p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A91DE0",
 "calls": 16,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_ARTICULATED_JOINT_ANGLE",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, axis < 3, float): component 0x15 parts list, articulated parts (type 3) axis entry +0x38 = float; scripts set axes 0..2 to -0.9/0.7/0.55 or script values then freeze, next to _SET_VEHICLE_ARTICULATED_JOINT_LIMITS"
}
```
