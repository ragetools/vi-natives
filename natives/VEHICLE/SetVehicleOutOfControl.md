---
ns: VEHICLE
confidence: rage.tools estimate medium
---
## SET_VEHICLE_OUT_OF_CONTROL

```c
// 0x6F3C6EA75E7D4D13
void SET_VEHICLE_OUT_OF_CONTROL(Entity p0, BOOL p1, BOOL p2, Entity p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A94090",
 "calls": 8,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "VEHICLE::SET_VEHICLE_OUT_OF_CONTROL",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (vehicle, bool killDriver, bool explodeOnImpact, ped culprit) -> 144a9ca90: when the first bool is set, 14205ea00(veh, culprit ped, 0xa7c6fe59, 0) kills the driver, then vfunc +0x430 and 141b2c4a0(veh, 0xe, second bool, 0); calls (veh,0,1,none) and (veh,1,0,none); the GTA V name (vehicle, killDriver, explodeOnImpact) sorts in SET_VEHICLE_ON_GROUND_PROPERLY..0x25E1 and is free; GTA ",
 "scripthook_vi_guess": "SET_VEHICLE_OUT_OF_CONTROL",
 "scripthook_vi_confidence": "inferred-medium"
}
```
