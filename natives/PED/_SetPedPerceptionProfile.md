---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_PERCEPTION_PROFILE

```c
// 0x6B61356A2F44E035
void _SET_PED_PERCEPTION_PROFILE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA300",
 "calls": 98,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_PERCEPTION_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,hash): targeting component FUN_144ef6280 profile slot +0x158 (FUN_141cc8460; overrides the model default +0x258), rebuilds component slot 0xb via FUN_14136b7b0; always set just before 0xA2EC (slot +0x160); bracket (_SET_PED_PATH_PROFILE, _SET_PED_PERSONALITY); profile kind guessed"
}
```
