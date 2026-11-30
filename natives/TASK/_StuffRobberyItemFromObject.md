---
ns: TASK
aliases: ["_SUB_TASK_PED_WITH_HASH"]
confidence: rage.tools estimate low
---
## _STUFF_ROBBERY_ITEM_FROM_OBJECT

```c
// 0xD582B233A47DC5D1
void _STUFF_ROBBERY_ITEM_FROM_OBJECT(Entity p0, int p1, int p2, int p3, Entity p4, Ped p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x04465140",
 "calls": 1,
 "arg_cells": 9,
 "return_cells": 0,
 "estimate": "TASK::_STUFF_ROBBERY_ITEM_FROM_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, site, type, index, object, ped) -> 14447b760: ResolveObjectRef, robbery item via the shared robbery-item lookup, picks one of two tasks by the item's safe state and gives script task 0xA6; criminalfail passes (ped, site hash, 2, 0, 0, 0)"
}
```
