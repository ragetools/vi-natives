---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_STAGE_DURATION

```c
// 0x1AD3930C68CFA872
void _SET_VEHICLE_STAGE_DURATION(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8CB50",
 "calls": 170,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_STAGE_DURATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, index 0..3, int ms) component FUN_144db7a10 +0x230 + index*4 = value; unordered bracket (rva neighbours _REFILL_AMMO_IN_CURRENT_PED_WEAPON.._RELEASE_LOCK_VOLUME); no new evidence"
}
```
