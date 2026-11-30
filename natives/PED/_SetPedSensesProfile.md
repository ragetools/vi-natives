---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_SENSES_PROFILE

```c
// 0x98BD55FC51470162
void _SET_PED_SENSES_PROFILE(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA6B0",
 "calls": 45,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_SENSES_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "Targeting component sub-profile slot +0x15c = hash, then the same rebuild as 0x6B61 (FUN_14136b860, shared with _SET_PED_DRUNKNESS). Set on guards/animals beside REGISTER_TARGET and combat setup."
}
```
