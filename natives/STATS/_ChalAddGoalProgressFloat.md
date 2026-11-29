---
ns: STATS
confidence: rage.tools exe-behaviour-medium
---
## _CHAL_ADD_GOAL_PROGRESS_FLOAT

```c
// 0xCE14282DFE4FBBCE
void _CHAL_ADD_GOAL_PROGRESS_FLOAT(int p0, float p1);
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
 "evidence": "(goal hash, float): thunk 143ceaad0 posts {hash, type 2, value | 0x200000000} to the queue DAT_1492e0470+0x50 of the challenge manager; scripts pass (0xCA205C52, 1.0); RDR CHAL_ADD_GOAL_PROGRESS_INT is the int twin (0xFF8B, next handler), FLOAT < INT"
}
```
