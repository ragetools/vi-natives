---
ns: TASK
confidence: rage.tools estimate low
---
## _TAKE_ITEM_INTERACTION_ENTITY

```c
// 0xF7643302E64BE4F1
Entity _TAKE_ITEM_INTERACTION_ENTITY(Entity p0, BOOL p1);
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
 "estimate": "TASK::_TAKE_ITEM_INTERACTION_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> 2 cells: picks the queued (FUN_14114eb90) or running (FUN_140d6b730) item-interaction task 0x162; FUN_14308b920 finds its prop (type 0x32), sets state 5 and returns its handle; sorts after SWAP_REINS_FOR_PEDS and before TASK_ACHIEVE_HEADING; verb guessed"
}
```
