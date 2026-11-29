---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_PED_WEAR_AND_TEAR_BY_ZONE

```c
// 0xFDF5C2281251A7EC
void _CLEAR_PED_WEAR_AND_TEAR_BY_ZONE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC85D0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_PED_WEAR_AND_TEAR_BY_ZONE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, zone) -> 144bee2e0: same 14178f6b0 decal clear as 0x778E with \"ALL\" and mask 1; grooming scripts call it after CLEAR_PED_BLOOD_DAMAGE, CLEAR_PED_ENV_DIRT and the outfit dirt/hair wetness setters, with zones 17, 5, 8; must sort in CLEAR_PED_WALK..CLEAR_PED_WETNESS; type 1 guessed"
}
```
