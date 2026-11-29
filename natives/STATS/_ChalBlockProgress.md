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
 "estimate_evidence": "confidence:low: (bool): 143ceaa60 takes the running script id (thread +0x348) and 142f63360 adds/removes it from the global list 0x147efccc0 (count 0x147efccc8); scripts set 1 at a scene start and 0 at its end; what the list blocks not traced; bracket CHAL_ADD_GOAL_PROGRESS_INT.._CHAL_DISABLE_ALL_GOALS"
}
```
