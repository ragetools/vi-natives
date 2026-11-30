---
ns: TASK
aliases: ["_IS_WORLD_ITEM_HELD_BY_PED"]
confidence: rage.tools estimate low
---
## _IS_WORLD_ITEM_INTERACTED_BY_PED

```c
// 0x9F46BFABE7E1C7B9
BOOL _IS_WORLD_ITEM_INTERACTED_BY_PED(Entity p0, Entity p1);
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
 "estimate": "TASK::_IS_WORLD_ITEM_INTERACTED_BY_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f3930(ped, entity): true if the object entity passes FUN_14059ee00, else if the ped's item-interaction record (FUN_144f3e9a0) has an item id or interaction state; moteldrink skips items for the player when true"
}
```
