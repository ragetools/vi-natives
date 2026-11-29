---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_LINKED_AT_INDEX

```c
// 0x65C66DBA6C3C6A4B
BOOL _TRY_GET_LOCATION_LINKED_AT_INDEX(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x04509D70",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_LOCATION_LINKED_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, key, index, int* out) -> bool via FUN_14450dd50: same as 0x45E7 with lookup FUN_142b31c40 and bound 0xE0746C9CC3C338A1(id, key); the result goes to 0x1D3E"
}
```
