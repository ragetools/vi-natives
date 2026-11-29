---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_TEMPLATE

```c
// 0x1D3E605C8C266E8F
BOOL _TRY_GET_LOCATION_TEMPLATE(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04509F50",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_TEMPLATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, u64* out) -> bool via FUN_14450dc80 -> FUN_142b31ae0: same store entry, out = qword +0x18; scripts call it on every id they reach (from 0x8C7E, 0x45E7, 0x65C6) and use the value as the key of a type lookup before building the node object"
}
```
