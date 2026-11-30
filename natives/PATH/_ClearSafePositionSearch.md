---
ns: PATH
aliases: ["_CLEAR_SAFE_NODE_SEARCH"]
confidence: rage.tools estimate low
---
## _CLEAR_SAFE_POSITION_SEARCH

```c
// 0xBF7F799A6B0EEE29
void _CLEAR_SAFE_POSITION_SEARCH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0445CEE0",
 "calls": 61,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PATH::_CLEAR_SAFE_POSITION_SEARCH",
 "estimate_confidence": "low",
 "estimate_evidence": "under lock 14a031590 finds the request (141549da0) by id in map 14a02e358 and frees it; lifecycle 0x4194 create, 0xC64D ready, 0xC4E5 results, then this release"
}
```
