---
ns: STATS
aliases: ["_CHAL_ADD_GOAL_PROGRESS_FLOAT"]
confidence: rage.tools exe-ghidra-official
---
## CHAL_ADD_GOAL_PROGRESS_FLOAT_BY_SCORE_ID

```c
// 0xCE14282DFE4FBBCE
void CHAL_ADD_GOAL_PROGRESS_FLOAT_BY_SCORE_ID(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CCDD90",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "143ceaac0 converts the arg through the stat id helper (SharedBy50_StatIdGetBool) and posts {id, type 2, float} to the challenge queue 1492e0470+0x50 via 145458010, shared with CHAL_ADD_GOAL_PROGRESS_INT_BY_SCORE_ID, the next handler; RDR2 official, 2 cells, sorts before it"
}
```
