---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_LINK_AT_INDEX

```c
// 0x45E7400267E0181B
BOOL _TRY_GET_LOCATION_LINK_AT_INDEX(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x04509D10",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_LINK_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450dda0: store DAT_149e25720 lookup (id,key) -> array {count +4, data +8}; out = data[index] when 0<=index<count; scripts bound index by 0x9385(id,key) and feed the result to 0x1D3E."
}
```
