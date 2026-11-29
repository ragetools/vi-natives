---
ns: PED
aliases: ["SET_PED_EMISSIVE_SCALE"]
confidence: rage.tools estimate low
---
## _SET_PED_ENGAGEMENT_RANGE

```c
// 0x904A2993EA9F3327
void _SET_PED_ENGAGEMENT_RANGE(Entity p0, float p1);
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
 "estimate_evidence": "confidence:low: (ped,float): accepted only in [-1,50] (constants 0x145fc6f48, 0x146159c64), stored at component FUN_144da6540 +0xcb0; scripts use 15, 5, 50 and -1 (reset), 165 is silently ignored; bracket (_SET_PED_DRUNKNESS, SET_PED_FLEE_ATTRIBUTES); meaning guessed",
 "scripthook_vi_guess": "SET_PED_EMISSIVE_SCALE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
