---
ns: PED
aliases: ["SET_PED_BOUNDS_ORIENTATION"]
confidence: rage.tools estimate low
---
## _SET_PED_BLEEDOUT_TIME

```c
// 0xF7BC525D02CEA2CF
void _SET_PED_BLEEDOUT_TIME(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7DE0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_BLEEDOUT_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float): FUN_144be1fe0 -> ped component slot 3 (FUN_144e371c0) +0x24 = value, resetting +0x2c to 0 when it goes from <=0 to >0 (an elapsed timer restarted); values 5, 90, 120, 100000 set beside SET_ENTITY_INVINCIBLE/LOAD_COLLISION/LOD_DIST on story peds; bracket after _SET_PED_BLACKBOARD_TIMER (A65D) and before _SET_PED_BRAWLING_STYLE forces SET_PED_BL..SET_PED_BR; bleed-out is",
 "scripthook_vi_guess": "SET_PED_BOUNDS_ORIENTATION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
