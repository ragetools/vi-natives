---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_LOCATION_COORDS

```c
// 0x3B9F6C4A576A5640
Entity _GET_LOCATION_COORDS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD23C0",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_LOCATION_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> vector: FUN_143ce1e80 binary-searches sorted 0x18-byte entries at DAT_1492dfb80 +0x90/+0x98 (FUN_142f74a00) and returns the entry's +8/+4 as x, y, z; zero when missing; used with BLIP_ADD_FOR_COORDS/SET_BLIP_COORDS; a different table from DAT_149e25070"
}
```
