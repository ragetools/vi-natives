---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_WORLD_ITEM_BUSY

```c
// 0x744F16C49CD74411
BOOL _IS_WORLD_ITEM_BUSY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0E90",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_WORLD_ITEM_BUSY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f39f0(entity): object only, FUN_14059ed10: same item component FUN_144fa4e80, state from +0x278/+0x290 via FUN_14059e9a0; used with ITEMDATABASE tags and _GET_OBJECT_ITEM_HASH on item entities"
}
```
