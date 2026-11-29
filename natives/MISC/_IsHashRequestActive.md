---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_HASH_REQUEST_ACTIVE

```c
// 0x53E6F24E5FE3AEE7
BOOL _IS_HASH_REQUEST_ACTIVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8BC50",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_IS_HASH_REQUEST_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: looks the hash up in the hash map of singleton 0x14856e340 (1417f9690, 1433481a0); scripts test it before calling 0x3CFD (release) on the same hash, 0x5F1FCCF0AE7A57DB (in the REQUEST_ range) requests it; subsystem unknown"
}
```
