---
ns: TASK
confidence: rage.tools exe-ghidra-consensus
---
## _TAKE_ITEM_INTERACTION_ENTITY

```c
// 0xF7643302E64BE4F1
Entity _TAKE_ITEM_INTERACTION_ENTITY(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C4260",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "picks queued (FUN_14114eb90) or running (FUN_140d6b730) item-interaction task, shared with _TASK_CLEAR_ITEM_INTERACTION; FUN_14308b920 finds its prop, sets state 5 and returns it; scripts call (ped,0) on success | blind second reading: _TAKE_ITEM_INTERACTION_ENTITY"
}
```
