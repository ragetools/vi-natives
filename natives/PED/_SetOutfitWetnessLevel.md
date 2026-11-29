---
ns: PED
confidence: rage.tools estimate low
---
## _SET_OUTFIT_WETNESS_LEVEL

```c
// 0xF035151831499B64
void _SET_OUTFIT_WETNESS_LEVEL(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD75C0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_OUTFIT_WETNESS_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float): wetness/sweat component FUN_144e726b0 (SET_PED_SWEAT +0x368/+0x374, _SET_PED_WETNESS_AMOUNT +0x3a0/+0x3a4/+0x3ac) +0x3a8 = float; set with 0x93CA/0xFD9C in grooming scripts; must sort after 0x93CA and before SET_PED_ACCURACY"
}
```
