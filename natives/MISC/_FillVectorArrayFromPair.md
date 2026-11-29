---
ns: MISC
confidence: rage.tools estimate low
---
## _FILL_VECTOR_ARRAY_FROM_PAIR

```c
// 0x6F5B59BCB9B49AD4
void _FILL_VECTOR_ARRAY_FROM_PAIR(Any* p0, Any p1, Any* p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03ED6F50",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "MISC::_FILL_VECTOR_ARRAY_FROM_PAIR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (i64, i64, out array, float): marks the page of the out array dirty in the script heap (DAT_14abce178/1e8/1f8), then 143ed6ff0 runs vector math that writes it; no call site and no sorted bracket"
}
```
