---
ns: MISC
confidence: rage.tools estimate low
---
## _REQUEST_OUTFIT_PRELOAD

```c
// 0xF2713A2FA9ED06EC
Entity _REQUEST_OUTFIT_PRELOAD(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8F780",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_REQUEST_OUTFIT_PRELOAD",
 "estimate_confidence": "low",
 "estimate_evidence": "hash 0 gives the null handle; else looks the outfit up (shared with _REQUEST_OUTFIT_NAMED) and creates a type-6 request, returning a 12-byte handle that 0x73D9 releases; scripts request several global outfit hashes"
}
```
