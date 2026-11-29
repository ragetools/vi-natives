---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_CURRENT_ITEM_INTERACTION_MODE

```c
// 0x40E8B892FB88FC97
void _SET_CURRENT_ITEM_INTERACTION_MODE(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044C2CF0",
 "calls": 25,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "TASK::_SET_CURRENT_ITEM_INTERACTION_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low,order: (ped, int, bool) -> FUN_1444eeff0: FUN_140d6b730 finds task 0x162 on the ped (the item-interaction task _SET_ITEM_INTERACTION_STATE also edits), FUN_1430846b0 writes +0x568 int, +0x580 bool*2, +0x59c clamp(-1.0f); scripts set it when 0x3CC4FD79(ped) differs; the words of the name are a guess"
}
```
