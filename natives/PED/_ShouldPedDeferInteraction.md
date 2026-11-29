---
ns: PED
confidence: rage.tools estimate low
---
## _SHOULD_PED_DEFER_INTERACTION

```c
// 0x62F1DE37E51C3AF3
BOOL _SHOULD_PED_DEFER_INTERACTION(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BDBF40",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_SHOULD_PED_DEFER_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> bool: ped component 0x10 (FUN_144fc0590): true when byte +0x247 is set, or when the argument is set and byte +0x248 is; scripts test it on the player and partner as IS_PED_ON_FOOT and (this or 0x6B0928717A6B6325); a getter between SET_CONTROL_SHAKE and SPAWNPOINTS_GET_SEARCH_RESULT has to start SH..SP (SHOULD_)"
}
```
