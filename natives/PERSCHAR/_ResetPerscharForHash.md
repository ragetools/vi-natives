---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _RESET_PERSCHAR_FOR_HASH

```c
// 0x0AAD7B58C8BA092A
void _RESET_PERSCHAR_FOR_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD5280",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PERSCHAR::_RESET_PERSCHAR_FOR_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar hash) -> thunk 141110f60: if spawned (145168730) resets the instance (142857bc0), else resets the table record +0x158 (144fcd1c0 -> 142857c10: zeroes +0x18); scripts call it right after _RESET_PERSCHAR_SCHEDULE on the same id; F750 runs the same core per member"
}
```
