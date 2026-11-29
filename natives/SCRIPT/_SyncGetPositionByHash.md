---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_GET_POSITION_BY_HASH

```c
// 0x0BBFCA70F8D303A0
BOOL _SYNC_GET_POSITION_BY_HASH(int p0, Any* p1);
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
 "estimate": "SCRIPT::_SYNC_GET_POSITION_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &Vector3) -> 14447afc0: 1414d9d20(hash) map lookup, copies 3 floats to out, returns found; scripts store the result as a valid flag beside the vector (x->f_30 = X(h, &x->f_4)); placeholder prefix as 0x9C2D"
}
```
