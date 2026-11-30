---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_CONTROL_INPUT_INT

```c
// 0xB400FB7162A3A5BE
void _SET_VEHICLE_CONTROL_INPUT_INT(Vehicle p0, Any p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03826940",
 "calls": 51,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "same path as 0x67EC (141631990, component FUN_144ec2d10) with the int value builder 144ec3e30; key 0xD590D033 gets 21/22 beside SET_VEHICLE_DOORS_LOCKED and SET_VEHICLE_LIGHTS"
}
```
