---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_ARTICULATED_JOINT_LIMITS

```c
// 0x44910DF88ADCA835
void _SET_VEHICLE_ARTICULATED_JOINT_LIMITS(Vehicle p0, int p1, float p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A91EA0",
 "calls": 8,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(vehicle, axis < 3, float min, float max) -> 144a9efc0: type-3 parts of component 0x15, only when both values lie within the joint's range (+0x50..+0x4c), 14250c0a0 writes min +0x3c and max +0x40 of the axis entry (stride 0x48) and updates the physics joint; bankheistprepcartelkidnap sets axis 0 to (0.38/0.45, -0.85) and axis 1 to (0.68, 0.225); before 0x2EC8 and SET_VEHICLE_AUTOMATICALLY_ATTACHES"
}
```
