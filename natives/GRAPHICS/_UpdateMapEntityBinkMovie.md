---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _UPDATE_MAP_ENTITY_BINK_MOVIE

```c
// 0xE309B60C1D5C5EFE
BOOL _UPDATE_MAP_ENTITY_BINK_MOVIE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C17ED0",
 "calls": 22,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "GRAPHICS::_UPDATE_MAP_ENTITY_BINK_MOVIE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (map entity handle, index, int movie) -> bool: FUN_143c21b20 resolves the handle (record type 0x3d), FUN_1413eb740 converts the movie through the bink slot table (FUN_140dc57f0, -1 = none) and FUN_141a01820 binds it; the movie comes from 0x41A3B779106F0024(name hash) and stuntpromoterlaunchparty retries until it returns true; verb forced by the U-range bracket"
}
```
