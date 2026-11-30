---
ns: PATH
aliases: ["_IS_SAFE_NODE_SEARCH_READY"]
confidence: rage.tools estimate low
---
## _IS_ROAD_NODE_SEARCH_COMPLETE

```c
// 0xC64DAA4BCC4151FA
BOOL _IS_ROAD_NODE_SEARCH_COMPLETE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445FFE0",
 "calls": 28,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PATH::_IS_ROAD_NODE_SEARCH_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the id up in an async request table (0x140-byte slots); true when gone or state +0x100 == 2; scripts poll it on the id 0x4194 returns, then read results with 0xC4E5; node-search noun guessed"
}
```
