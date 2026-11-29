---
ns: PED
confidence: rage.tools estimate low
---
## _SET_OVERRIDE_PED_DAMAGE_PACKS

```c
// 0x2BDC2796D016ECAD
void _SET_OVERRIDE_PED_DAMAGE_PACKS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD76D0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_OVERRIDE_PED_DAMAGE_PACKS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): FUN_144be26e0 -> ped damage-set component (FUN_140938fd0, decal list +0x1414/+0x1418) flag word +0x1408: true clears bit 4 (FUN_1439e4470), false sets it (FUN_1439e4450); siblings 0xCB20DACD0159ED93 (bit 0xe) and 0x6D1F986F8011C5A2 (bit 10, called after _ADD_BLOOD_POOLS_FOR_PED); scripts pass 1 right after APPLY_PED_DAMAGE_PACK x3 and 0 after _CLEAR_PED_SPECIFIC_DAMAGE_"
}
```
