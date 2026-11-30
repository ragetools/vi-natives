---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_CONTROL_INPUT_FLOAT

```c
// 0x67ECBD982B3D09A5
void _SET_VEHICLE_CONTROL_INPUT_FLOAT(Vehicle p0, Any p1, float p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x038268E0",
 "calls": 68,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(veh, input key {hash,0}, float, flags) -> 141631990 on input component FUN_144ec2d10 with a float value (144ec2e30), flags|0x1000; keys resolve to joaat steering (-0.4) and throttle (0.3/0.5)"
}
```
