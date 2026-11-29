---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_ITEM_INTERACTION_ITEM_COUNT

```c
// 0x8E62ADF720093A6E
int _GET_ITEM_INTERACTION_ITEM_COUNT(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BED60",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_GET_ITEM_INTERACTION_ITEM_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f5e60(ped, bool): the bool picks the queued item interaction (FUN_144f3e9a0), else task 0x162 in slots 0 and 1 (FUN_140558120); its entity reference +0x138/+0x140 -> FUN_1413dadd0: item component FUN_144fa4e80 +0x258 int (fallback +0x50), -1 when none; scripts divide it by GET_ITEM_INTERACTION_PROMPT_PROGRESS (0x3122, same arguments) and compare with 0.8; same skeleton as G"
}
```
