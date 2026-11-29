---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_PED_MELEE_RESPONSE_FLAG

```c
// 0xCF589DFC76C97EBE
void _CLEAR_PED_MELEE_RESPONSE_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC8110",
 "calls": 90,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_PED_MELEE_RESPONSE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bit): clears the bit of the 64-bit set at +0x628 of component 0x2002a (FUN_144bee530, dirty flag 8); set twin 0xA57AD1B55EB4E1D8 (FUN_144be05c0 ORs the same bit, SET_PED_M.. bracket); values 1,2,4,9,17,28,31; sits between the melee clears and CLEAR_PED_MIN_MOVE_BLEND_RATIO, noun is a guess"
}
```
