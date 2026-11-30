---
ns: STATS
confidence: rage.tools estimate low
---
## _CHAL_BLOCK_PROGRESS

```c
// 0x33451AC70E83BC37
void _CHAL_BLOCK_PROGRESS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCDE30",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_CHAL_BLOCK_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "143ceaa60 adds (true) or removes (false) the running script's id (thread +0x348) in the global list 0x147efccc0; motelmontage sets 1 at the montage start and 0 at its end. Sits between CHAL_ADD_GOAL_PROGRESS_INT_BY_SCORE_ID and _CHAL_DISABLE_ALL_GOALS."
}
```
