---
ns: MISC
confidence: rage.tools estimate low
---
## _UNLOCK_LOCATION_STATES

```c
// 0x9DBD999782D7B7F1
int _UNLOCK_LOCATION_STATES(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD9950",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_UNLOCK_LOCATION_STATES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, hash array) -> 0: copies the array and calls FUN_142f69970 (FUN_142f04540 lookup in DAT_149e250b0/b8), an empty array resets; pair of 0xAF37; sorts after the TRY_ rows, before the UNREGISTER_DOOR rows (conflicts with listing-guess _UNLOAD_CAMERA_DATA_DICT at 0x3cd9b40)"
}
```
