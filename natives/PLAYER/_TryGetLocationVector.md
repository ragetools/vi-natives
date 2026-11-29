---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_VECTOR

```c
// 0x1F92EB6E86D71533
BOOL _TRY_GET_LOCATION_VECTOR(int p0, int p1, int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x0450A190",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_VECTOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (a, b, c, out) -> bool via FUN_14450daa0: second store DAT_149e25738, lookup FUN_142b325d0; one call in shared next to 0x4867; contents unread"
}
```
