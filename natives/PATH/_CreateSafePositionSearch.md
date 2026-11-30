---
ns: PATH
aliases: ["_CREATE_SAFE_NODE_SEARCH"]
confidence: rage.tools estimate low
---
## _CREATE_SAFE_POSITION_SEARCH

```c
// 0x4194D89441A3EFEF
Hash _CREATE_SAFE_POSITION_SEARCH(Any p0);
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
 "estimate": "PATH::_CREATE_SAFE_POSITION_SEARCH",
 "estimate_confidence": "low",
 "estimate_evidence": "1415a8d30 copies a script struct (position, radius 300-350, heading range clamped to 180 deg, 64-bit flag sets, optional volumes) into an async request and returns its id; results later read by 0xC4E5 and freed by 0xBF7F"
}
```
