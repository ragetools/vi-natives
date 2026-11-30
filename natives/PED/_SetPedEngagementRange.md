---
ns: PED
aliases: ["SET_PED_EMISSIVE_SCALE"]
confidence: rage.tools estimate low
---
## _SET_PED_ENGAGEMENT_RANGE

```c
// 0x904A2993EA9F3327
void _SET_PED_ENGAGEMENT_RANGE(Ped p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD8CD0",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_ENGAGEMENT_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,float): FUN_144be12a0 accepts only -1..50 and stores it at +0xcb0 of component FUN_144da6540; scripts use 15, 5, 50 and -1 (reset) beside SET_PED_MAX_HEALTH and damage-from-AI settings. Not an emissive scale (range and use).",
 "scripthook_vi_guess": "SET_PED_EMISSIVE_SCALE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
