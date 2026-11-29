---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_WORLD_ITEM_HELD_BY_PED

```c
// 0x9F46BFABE7E1C7B9
BOOL _IS_WORLD_ITEM_HELD_BY_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C0EF0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_WORLD_ITEM_HELD_BY_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f3930(ped, entity): an object entity (type 4) passing FUN_14059ee00 is true, else the ped item interaction entity's item id (FUN_1413dadb0) nonzero or FUN_141c3cc80(+0x1e0); moteldrink; sorts _IS_WORLD_ITEM_BUSY.._IS_WORLD_ITEM_INTERACTION_ACTIVE (H)"
}
```
