---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PROXIMITY_RANGE_FOR_PED

```c
// 0x70D4F90A3421A63B
void _SET_PROXIMITY_RANGE_FOR_PED(Entity p0, unsigned int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDB320",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PROXIMITY_RANGE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,hash,float 0..2000): FUN_144bdf760 -> ped component 0x20 (FUN_144eda820) FUN_1429646d0 inserts/updates a hash-keyed float map at +0x2c8/+0x2d0; values 50, 150 with hash 0x517AB3F0 / 0xC24E18BF on combat peds; bracket 0x047A < x < SET_RAGDOLL_BLOCKING_FLAGS; noun is a guess"
}
```
