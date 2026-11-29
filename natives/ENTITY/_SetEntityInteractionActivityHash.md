---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_ACTIVITY_HASH

```c
// 0xDA24B7485219A805
void _SET_ENTITY_INTERACTION_ACTIVITY_HASH(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C13D30",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_ACTIVITY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int): FUN_143c270b0, same component 0x22 path as A91F, FUN_1440ce580 writes +0xb64; values are content names 0x75C603D9 \"rob_bank\", 0x2F494854 \"com_sfh_mvfn\"; sibling of A91F (+0xb60), placed after it by address"
}
```
