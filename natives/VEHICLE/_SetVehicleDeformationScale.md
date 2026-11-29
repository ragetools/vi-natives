---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DEFORMATION_SCALE

```c
// 0x900563B76B45FEF7
void _SET_VEHICLE_DEFORMATION_SCALE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92890",
 "calls": 97,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DEFORMATION_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> component 0x1 struct +0x278: float +0x284 = abs(f) (1457272b0) applied via 140fb00b0; 1.0 to restore, 5/8/10 in races and heists beside SET_VEHICLE_STRONG; sorts after SET_VEHICLE_DAMAGE_SCALES so it cannot be SET_VEHICLE_DAMAGE_SCALE"
}
```
