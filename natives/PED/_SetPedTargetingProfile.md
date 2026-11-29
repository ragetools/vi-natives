---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_TARGETING_PROFILE

```c
// 0xAAB2F810D2AA2CDC
void _SET_PED_TARGETING_PROFILE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8690",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_TARGETING_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, hash): FUN_143cdcec0 stores the hash at +0x180c of component 0x2000f (FUN_1452da260); scripts pass 0xCAE62C56 / 0xA7F276BB on the player ped; bracket SET_PED_TARGET_LOSS_RESPONSE..; follows the earlier estimate, unverified"
}
```
