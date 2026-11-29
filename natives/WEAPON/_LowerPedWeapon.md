---
ns: WEAPON
confidence: rage.tools estimate low
---
## _LOWER_PED_WEAPON

```c
// 0x95FBCAB45144FE29
void _LOWER_PED_WEAPON(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C1160",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "WEAPON::_LOWER_PED_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f35d0(ped): task 0x169 in tree +0x650 -> FUN_143457c90(task); atmmugging calls it when _IS_PED_AIMING (0x4A30) holds for the victim; sorts _LAUNCH_PED_ITEM_INTERACTION..MAKE_OBJECT_NOT_CARRIABLE"
}
```
