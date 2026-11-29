---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _REQUEST_FX_ASSET

```c
// 0x38CDAD58BEC805F2
BOOL _REQUEST_FX_ASSET(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C11970",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "GRAPHICS::_REQUEST_FX_ASSET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, BOOL) -> BOOL: 143c294c0: 1428c0d90(BOOL) picks a type slot, 1428be660 looks the hash up, when found 1428c0c40 posts command 5 with the handle (142878860/142895d80); twin of 0xC009 (same lookup, 1428be200); name from the earlier estimate"
}
```
