---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_PED_MELEE_MOVE_FLAGS

```c
// 0x30C33E1C061B4932
void _CLEAR_PED_MELEE_MOVE_FLAGS(Entity p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BC8090",
 "calls": 48,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_PED_MELEE_MOVE_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash, flags): FUN_1437b0310 looks the hash up in a sorted group table (DAT_148fe3c70+0xe0) and for each member hash removes flags (arg&0x1b|4) from the (hash,flags) list at +0xf870 of component 0x2002a (entry dropped at 0); set twin 0x68915BF02FAFDE5E (after _SET_PED_MELEE_ACTION); melee is the family of its neighbours, MOVE is a guess"
}
```
