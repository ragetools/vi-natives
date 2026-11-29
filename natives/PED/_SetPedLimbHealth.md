---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_LIMB_HEALTH

```c
// 0x438EF01B6A17C8D7
void _SET_PED_LIMB_HEALTH(Entity p0, float p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD97A0",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_LIMB_HEALTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float,int): FUN_144be0c40 -> incapacitation component 0x15 (created when missing) sub-object +0x20 -> +0x68 -> FUN_144bbd810(obj, float, int); literals 170/9000/30000 and 3; bracket SET_PED_LEG_IK_MODE < x < SET_PED_MAX_HEALTH; the earlier model word, not verified past the component"
}
```
