---
ns: STATS
aliases: ["CHAL_ADD_GOAL_PROGRESS_INT"]
confidence: rage.tools exe-behaviour+list-medium
---
## CHAL_ADD_GOAL_PROGRESS_INT_BY_SCORE_ID

```c
// 0xFF8B3ED722711A96
void CHAL_ADD_GOAL_PROGRESS_INT_BY_SCORE_ID(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CCDDE0",
 "calls": 34,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "141d25120(hash, value) builds a single-hash key 1401807d0(&k, hash, 0, 0) and posts a type-2 progress message tagged int (BTS 0x20) to the challenge queue [0x1492e0470]+0x50 via 145458010; the float twin _CHAL_ADD_GOAL_PROGRESS_FLOAT (0x3ccdd90, 143ceaad0) is the same code tagged 0x21; one hash and no challenge hash (CHAL_IS_GOAL_ACTIVE takes chal+goal) is the BY_SCORE_ID signature (Hash, int), RD"
}
```
