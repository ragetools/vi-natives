---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_ITEM_INTERACTION_TARGET_DATA

```c
// 0x5680856F01EE7C7F
BOOL _GET_ITEM_INTERACTION_TARGET_DATA(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BEF80",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_GET_ITEM_INTERACTION_TARGET_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f5af0(ped, &struct) -> bool: ped item interaction (FUN_144f3e9a0) -> FUN_145071840, copies a 64-byte block from +0x7a0..+0x7d0 (FUN_1453c60b0, FUN_145311e80) into the script struct; the caller compares its first two cells with an entity; sorts GET_ITEM_INTERACTION_STATE.._GET_LOOK_AT_STATE"
}
```
