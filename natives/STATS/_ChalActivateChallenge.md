---
ns: STATS
confidence: rage.tools estimate low
---
## _CHAL_ACTIVATE_CHALLENGE

```c
// 0x2C61FA994B5D7377
BOOL _CHAL_ACTIVATE_CHALLENGE(int p0);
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
 "estimate": "STATS::_CHAL_ACTIVATE_CHALLENGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> result code: 143ceab40 -> 14292e740(challenge manager 0x1499aa6b8, &hash) looks the hash up (+0x228/+0x230) and returns a 0..5 result (5 on some paths); scripts test > 1 and < 5; must sort before _CHAL_ADD_GOAL_PROGRESS_FLOAT"
}
```
