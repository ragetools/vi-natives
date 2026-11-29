---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DISCOVERABLE_STAT

```c
// 0x583F7E82D7AEF40D
int _GET_DISCOVERABLE_STAT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD18A0",
 "calls": 37,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_DISCOVERABLE_STAT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, key hash) -> int: thunk_FUN_142f68f90 = location record (FUN_142f04fe0) -> definition +0x20 -> second table (count +0x10, entries +0x18) value; key 0xA4A3CB17 \"Discovered\" for many location hashes, stored as f_4 of a stat-like struct; noun caveat as 0x52A8"
}
```
