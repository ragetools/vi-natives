---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CURRENT_NUMBER_OF_TRACKED_SOURCES_AT_COORDS

```c
// 0x5A1D052797B8F304
Hash _GET_CURRENT_NUMBER_OF_TRACKED_SOURCES_AT_COORDS(int p0, Vector3 p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C093A0",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_GET_CURRENT_NUMBER_OF_TRACKED_SOURCES_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "1439ddd50: hash -> type record, then counts the 0x290-byte records at 0x14a226be4 whose sphere overlaps coords+radius and whose type matches. duitractor sums it for two hashes."
}
```
