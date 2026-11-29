---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_AI_FLAGS

```c
// 0x8D4C9CA7B13B15D0
void _SET_PED_AI_FLAGS(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD7940",
 "calls": 77,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_AI_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, int): FUN_143cdd7c0 ORs the int into byte +0x1bd5 of ped component 0x2000f (FUN_1452da260); scripts pass 2,1,4 in a row and 6 (bit flags); no clear counterpart found; bracket _SET_PED_ACCURACY_PROFILE..SET_PED_COMBAT_ABILITY, no list name fits"
}
```
