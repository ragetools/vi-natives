---
ns: MISC
confidence: rage.tools estimate low
---
## _WITHDRAW_LOCATION_REQUEST

```c
// 0x8EB367D7044B2F79
BOOL _WITHDRAW_LOCATION_REQUEST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD9EA0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_WITHDRAW_LOCATION_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: 0x143cdb0c0 removes (current thread +0x348, hash) from list 0x1492dfb20 (0x143cdb130) and then 0x142f6ce90 erases the hash from set 0x149e25470; inverse of C348 in the same script cleanup; sorts after 7192 and before _WORLD_STATE_IS_REQUESTED_BY_SCRIPT (estimate)"
}
```
