---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_STATE

```c
// 0xAF373E716D510F6C
BOOL _TRY_GET_LOCATION_STATE(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD97B0",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, hash array) -> bool: copies the array and calls FUN_142f69750 on the table at DAT_149e250b0 (beside location table DAT_149e25070); scripts pass 0xED9B520C; setter twin 0x9DBD; name only keeps the run ascending"
}
```
