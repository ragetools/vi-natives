---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DEFORMATION_ENABLED

```c
// 0xDD0FC4180A6C4582
void _SET_VEHICLE_DEFORMATION_ENABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92830",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DEFORMATION_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> component 0x1: true -> 140fdd150 (sets +0x584 bit1, resets a deformation state), false -> 140db6370(entity); streetracermeet calls (veh,0) followed by 0x900563B76B45FEF7(veh,5.0); sorts between SET_VEHICLE_DAMAGE_SCALES and 0x900563B76B45FEF7"
}
```
