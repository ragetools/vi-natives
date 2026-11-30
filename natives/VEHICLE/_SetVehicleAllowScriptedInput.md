---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_ALLOW_SCRIPTED_INPUT

```c
// 0x94B68849B4AE98AD
void _SET_VEHICLE_ALLOW_SCRIPTED_INPUT(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91D20",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_ALLOW_SCRIPTED_INPUT",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, bool): finds a vehicle part by a fixed hash in the component map, needs control component 144ec2d10 and entry byte +0x18 == 1, then 143d1f340(entry, bool); one caller between _SET_VEHICLE_ARTICULATED_JOINT_LIMITS calls"
}
```
