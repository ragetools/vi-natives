---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_PERCEPTION_PROFILE

```c
// 0xF83F8C7E731618B1
void _RESET_PED_PERCEPTION_PROFILE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD50D0",
 "calls": 22,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_PERCEPTION_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_145e8ee90: component slot 0x40 (FUN_144ef6280) FUN_141cc8460(comp, 0) sets hash +0x158 to 0 and notifies; setter 0x6B61356A2F44E035 (ped, hash, between _SET_PED_PATH_PROFILE and _SET_PED_PERSONALITY) uses the same helper; the noun is a guess"
}
```
