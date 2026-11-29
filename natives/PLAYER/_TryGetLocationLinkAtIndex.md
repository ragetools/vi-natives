---
ns: PLAYER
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
 "estimate": "PLAYER::_TRY_GET_LOCATION_LINK_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, key, index, int* out) -> bool via FUN_14450dda0: DAT_149e25720 store, FUN_142b31b90(id, key) -> array {count +4, data +8}, out = data[index] while index < count; scripts bound it with 0x9385820775FF5704(id, key) (a GET_NUM_ count) and pass the result to 0x1D3E"
}
```
