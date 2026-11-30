---
ns: MISC
aliases: ["_TRY_GET_LOCATION_STATE"]
confidence: rage.tools estimate low
---
## _TRY_APPLY_LOCATION_STATES

```c
// 0xAF373E716D510F6C
BOOL _TRY_APPLY_LOCATION_STATES(int p0, Entity p1);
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
 "estimate": "MISC::_TRY_APPLY_LOCATION_STATES",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, hash array) -> bool: copies the array and calls 0x142f69750 on table 0x149e250b0 (beside the location tables); scripts pass 0xED9B520C and a HashString array; 9DBD removes from the same table."
}
```
