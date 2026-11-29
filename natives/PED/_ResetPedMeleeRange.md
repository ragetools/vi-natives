---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_MELEE_RANGE

```c
// 0x70B54640DE6D2450
void _RESET_PED_MELEE_RANGE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4FF0",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_MELEE_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_144be43b0: component FUN_144eda700 +0x10d9c = 0 and dirty slot 0xb cleared (FUN_140a7c530); setter 0x3C237D14184A9CF6 (ped, float 15/30/50, between _SET_PED_MELEE_ACTION and SET_PED_MIN_MOVE_BLEND_RATIO) writes the same field; the noun is a guess"
}
```
