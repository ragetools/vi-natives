---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_WET_HEIGHT_RANGE

```c
// 0x150500A642E44E63
void _SET_PED_WET_HEIGHT_RANGE(Entity p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDA9C0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_WET_HEIGHT_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float,float): FUN_144bdff30 -> wetness component FUN_144e726b0 (the one _SET_PED_WETNESS_AMOUNT writes at +0x3a0..) +0x388 = p2, +0x38c = p3; one call with -0.24, 0.15; bracket SET_PED_USING_ACTION_MODE < x < 0x8FF7 < _SET_PED_WETNESS_AMOUNT, so SET_PED_WET_ sorts before SET_PED_WETNESS; which wetness values unknown"
}
```
