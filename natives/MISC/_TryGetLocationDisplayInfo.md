---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_DISPLAY_INFO

```c
// 0x6C86541175C8A400
BOOL _TRY_GET_LOCATION_DISPLAY_INFO(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04509C50",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_DISPLAY_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450dff0: map 0 of 0x149e24e78 by location hash, then a 0x210-stride sub-table by variant, copies 0x18 bytes (3 cells); scripts pass variant from 0xAD99F2BEBF0B1BA8 (location state) and retry with variant 0."
}
```
