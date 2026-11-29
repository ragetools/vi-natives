---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _IS_WORLD_ITEM_USED_BY_PED

```c
// 0x5697258FFD8CB9AF
BOOL _IS_WORLD_ITEM_USED_BY_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C0FC0",
 "calls": 25,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "FUN_1444f3870(ped, object) -> FUN_1424b9c80: ped item interaction FUN_144f3e9a0, its record (FUN_140dcee40, flag 0x40) entity handle +0x18 resolved and compared with the given object (type 4); scripts pass the player and stored item objects"
}
```
