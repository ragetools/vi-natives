---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _CREATE_SAFE_NODE_SEARCH

```c
// 0x4194D89441A3EFEF
unsigned int _CREATE_SAFE_NODE_SEARCH(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445CFD0",
 "calls": 31,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "UNKNOWN::_CREATE_SAFE_NODE_SEARCH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&params) -> id: 1415a8d30 copies a script parameter struct (position, radius, heading range, 64-bit flag set, optional volumes via 1415a98f0) into an async request; same flag-struct shape as 0796's node search; returns the id C64D/C4E5/BF7F take"
}
```
