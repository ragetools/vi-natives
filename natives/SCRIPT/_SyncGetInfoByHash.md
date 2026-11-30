---
ns: SCRIPT
aliases: ["_SYNC_GET_POSITION_BY_HASH"]
confidence: rage.tools estimate low
---
## _SYNC_GET_INFO_BY_HASH

```c
// 0x0BBFCA70F8D303A0
BOOL _SYNC_GET_INFO_BY_HASH(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04465740",
 "calls": 92,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_INFO_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "14447afc0: 1414d9d20(hash) lookup, copies three floats to the out vector, returns found. 92 call sites store the result as a valid flag beside the vector, then call 0x34F86AE6 on the same hash. Placeholder family for order."
}
```
