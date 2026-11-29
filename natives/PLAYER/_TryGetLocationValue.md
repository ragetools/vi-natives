---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_VALUE

```c
// 0x48C6960883FA7617
BOOL _TRY_GET_LOCATION_VALUE(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0450A010",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (a, b, out) -> bool via FUN_14450dbc0: second store DAT_149e25738 (FUN_14450db00), lookup FUN_142b322f0 into a temporary, writes out; one call in shared, in a loop over an index; contents unread"
}
```
