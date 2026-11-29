---
ns: TASK
confidence: rage.tools estimate low
---
## _SUB_TASK_PED_WITH_HASH

```c
// 0xD582B233A47DC5D1
void _SUB_TASK_PED_WITH_HASH(Entity p0, int p1, int p2, int p3, Entity p4, Entity p5);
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
 "estimate": "TASK::_SUB_TASK_PED_WITH_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 9 cells (ped, hash, int, int, 2-cell, ped or 0) -> 14447b760 builds a task and gives script task 0xA6 via 141a5f680; task numbers of 0x9610/0x71AF (0x1D), 0xA7EB (0x69), 0xD582 (0xA6) ascend with handler order as TASK_* names would; placeholder in x12's family"
}
```
