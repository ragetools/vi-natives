---
ns: STATS
aliases: ["_CHAL_ACTIVATE_CHALLENGE"]
confidence: rage.tools estimate low
---
## _CHAL_ACTIVITY_GET_STATE

```c
// 0x2C61FA994B5D7377
BOOL _CHAL_ACTIVITY_GET_STATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCDD30",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "STATS::_CHAL_ACTIVITY_GET_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "143ceab40 -> 14292e740 on manager 0x1499aa6b8 (shared with _CHAL_ADD_GOAL_PROGRESS_FLOAT) looks the hash up and returns a 0..5 state; scripts test > 1 and Hash(specialedition) < 5."
}
```
