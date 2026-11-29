---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_OVERRIDE_VEHICLE_THRESHOLD

```c
// 0x3D3EFDBC5EF45AE0
void _SET_OVERRIDE_VEHICLE_THRESHOLD(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C410",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_OVERRIDE_VEHICLE_THRESHOLD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh,float): vehicle comp 0x2e (14502b780) +0x244 = value; scripts pass 10000.0 next to SET_DISABLE_VEHICLE_PETROL_TANK_FIRES/SET_ENTITY_PROOFS, 180.0 on an armoured truck, 0 to reset; what +0x244 limits not found"
}
```
