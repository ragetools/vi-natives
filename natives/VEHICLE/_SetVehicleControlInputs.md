---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CONTROL_INPUTS

```c
// 0x15A392F3BE10012F
void _SET_VEHICLE_CONTROL_INPUTS(Entity p0, Any p1, Any p2, Any p3, Any p4, Any p5, Any p6, Any p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x038082A0",
 "calls": 39,
 "arg_cells": 9,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_CONTROL_INPUTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle plus a 7-cell struct copied whole; 143808500 resolves the vehicle input component FUN_144ec2d10 (the one 0x67EC/0xB400/0xCE8D use); scripts build the struct of floats (0.3, 0.1, 0.7) then call MODIFY_VEHICLE_TOP_SPEED"
}
```
