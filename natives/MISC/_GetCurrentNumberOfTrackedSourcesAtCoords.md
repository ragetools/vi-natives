---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CURRENT_NUMBER_OF_TRACKED_SOURCES_AT_COORDS

```c
// 0x5A1D052797B8F304
unsigned int _GET_CURRENT_NUMBER_OF_TRACKED_SOURCES_AT_COORDS(int p0, Vector3 p1, float p2);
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
 "estimate_evidence": "confidence:low: (hash, Vector3, float) -> uint: 143c31340 packs pos+radius and calls 1439ddd50, which scans the 0x290-byte records at DAT_14a21b760+0xb490 (count 14a226be4); scripts sum it for hashes 0x549F0E59 and 0x6528FCCD per grid cell; record kind unknown"
}
```
