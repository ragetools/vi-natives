---
ns: PED
aliases: ["GET_IS_PED_RESPONDING_TO_NEGATIVE_INTERACTION"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_IS_PED_INSULTING_PED

```c
// 0x1991F7DB3CDE4539
BOOL _GET_IS_PED_INSULTING_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCB330",
 "calls": 13,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(ped A, ped B): A's current response record (FUN_144f013e0/FUN_144f01450) targets B (+0x68), state +0x124c active and type +0x1258 == 0x04992367 = joaat(\"insult\"); same pattern as _GET_IS_PED_IN_DISPUTE_WITH_PED just before it",
 "scripthook_vi_guess": "GET_IS_PED_RESPONDING_TO_NEGATIVE_INTERACTION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
