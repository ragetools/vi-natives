---
ns: VEHICLE
aliases: ["SET_VEHICLE_ANIMATED_DOOR_RATIO"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_VEHICLE_ARTICULATED_JOINT_ANGLE_SPEED

```c
// 0xC8BFEBB65D78B4E6
void _SET_VEHICLE_ARTICULATED_JOINT_ANGLE_SPEED(Vehicle p0, int axis, float value);
```

## Parameters
* **p0**:
* **axis**:
* **value**:

## Research
```json
{
 "rva": "0x04A91D80",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(vehicle, axis < 3, float): component 0x15 parts list, for each part of type 3 (articulated) writes the float at +0x8 of that axis entry (sibling of the +0x38 setter 0xE385B1084ABE6B63); only a native.cs wrapper calls it | third blind reading agrees: _SET_VEHICLE_ARTICULATED_JOINT_ANGLE"
}
```
