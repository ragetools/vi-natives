---
ns: TASK
confidence: rage.tools exe-ghidra-consensus
---
## _IS_WORLD_ITEM_INTERACTION_ACTIVE

```c
// 0xEBAC5302B9E1929D
BOOL _IS_WORLD_ITEM_INTERACTION_ACTIVE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0F60",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_1424b9d20(ped): ped has an item-interaction record (FUN_144f3e9a0) and FUN_140dcee40 (shared with _TASK_CLEAR_ITEM_INTERACTION) record has flag 0x40 at +6; scripts set item interaction state when it is 0 | blind second reading: _IS_WORLD_ITEM_INTERACTION_ACTIVE"
}
```
