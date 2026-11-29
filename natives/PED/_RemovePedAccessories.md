---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_PED_ACCESSORIES

```c
// 0x85733301156C236F
void _REMOVE_PED_ACCESSORIES(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD4190",
 "calls": 47,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_PED_ACCESSORIES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped, bool, bool -> FUN_140d2ff80 (decompile halts; calls 1404dd490, category table 0x14abb6900, FUN_1450a1750); scripts call it (ped, 1, 1) on spawned peds with invincibility, weapon collections and config flags; only the bracket _REMOVE_NAVMESH_BLOCKING_VOLUME.._REMOVE_PED_BLACKBOARD_BOOL bounds it"
}
```
