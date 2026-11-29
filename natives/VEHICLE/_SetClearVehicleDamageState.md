---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_CLEAR_VEHICLE_DAMAGE_STATE

```c
// 0x46E0930180CA6E6F
void _SET_CLEAR_VEHICLE_DAMAGE_STATE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8EAB0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_CLEAR_VEHICLE_DAMAGE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, unused bool) -> 141d1b1c0: component 0x15 (145049640) +0x268 = DAT_14abbef44, then 145b65960 re-registers the vehicle's 144db7a10/144f1bf10/0x15 components with manager 1499a9f80; called with SET_VEHICLE_STRONG, SET_VEHICLE_CAN_BE_VISIBLY_DAMAGED(0); bracket _SET_CARGO_COMPARTMENT_OPEN.._SET_COOLDOWN_EXPIRY_TIME; meaning guessed"
}
```
