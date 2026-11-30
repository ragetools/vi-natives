---
ns: VEHICLE
aliases: ["_SET_VEHICLE_ARTICULATED_JOINT_FLAG"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_ARTICULATED_JOINT_CONTROL_ENABLED

```c
// 0xE6589CA2122D5D42
void _SET_VEHICLE_ARTICULATED_JOINT_CONTROL_ENABLED(Vehicle p0, BOOL p1);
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
 "estimate": "VEHICLE::_SET_VEHICLE_ARTICULATED_JOINT_CONTROL_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, bool): component 0x15 parts list, every articulated part (type 3) byte +0x6f = bool; set 1 at vehicle setup before _SET_VEHICLE_DIGGER_ARM_POSITION and the per-axis 0x2EC822AA99C53D68 calls"
}
```
