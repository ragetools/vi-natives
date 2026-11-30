---
ns: PERSCHAR
aliases: ["_TRY_GET_CHARACTER_MEMORY_HASH"]
confidence: rage.tools estimate low
---
## _TRY_GET_PERSCHAR_HASH

```c
// 0x9BD692EF6B654CDC
BOOL _TRY_GET_PERSCHAR_HASH(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BFA430",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PERSCHAR::_TRY_GET_PERSCHAR_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, hash, &out) -> bool: 142f736a0(a, b, type 1) on the map BA3C reads with type 0; shared.cs passes the player's perschar info hash and compares the result to stored hashes"
}
```
