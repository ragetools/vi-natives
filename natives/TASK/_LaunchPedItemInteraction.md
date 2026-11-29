---
ns: TASK
confidence: rage.tools estimate low
---
## _LAUNCH_PED_ITEM_INTERACTION

```c
// 0x5D521227FB0FD2B6
int _LAUNCH_PED_ITEM_INTERACTION(Entity p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044C10F0",
 "calls": 27,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "TASK::_LAUNCH_PED_ITEM_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f3640(ped, int, hash, int): binary search of a sorted definition table DAT_14ab72eb8 by hash, allocates a 0x680-byte object (FUN_1418fdb70) and adds it to ped component FUN_1404dd490 (FUN_1429745b0), returns its id or -1; hash from 0x1DC671CA5DD91A31(ped,4); the subsystem is inferred from the neighbours"
}
```
