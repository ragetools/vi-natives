---
ns: WEAPON
confidence: rage.tools estimate low
---
## _LOWER_PED_WEAPON

```c
// 0x95FBCAB45144FE29
void _LOWER_PED_WEAPON(Ped p0);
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
 "estimate_evidence": "FUN_1444f35d0(ped): task 0x169 in tree +0x650, clears its +0x610/+0x608 bit 0x80, touches task 0x157 and the combat component, zeroes +0x50c; atmmugging calls it when the victim _IS_PED_AIMING"
}
```
