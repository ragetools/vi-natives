---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _SET_ITEM_INTERACTION_HASH

```c
// 0xF658A1A982B7210A
void _SET_ITEM_INTERACTION_HASH(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C35C0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, hash) -> FUN_1444ee090: FUN_140d6b730 finds task 0x162 on the ped (the item-interaction task _SET_ITEM_INTERACTION_STATE edits), FUN_14308a430(task, hash); scripts pass the player and 0x86A10DAF; which field it sets rests on one call site"
}
```
