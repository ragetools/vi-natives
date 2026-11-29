---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_SUBLOCATION_AT_INDEX

```c
// 0xA879DC766CAD02DF
BOOL _TRY_GET_LOCATION_SUBLOCATION_AT_INDEX(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04509E30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_SUBLOCATION_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, index, u64* out) -> bool via FUN_14450dd20 -> FUN_142b31f10: same entry, index < +0x44, out = (+0x48)[index], 8-byte elements; scripts build a child object for each element"
}
```
