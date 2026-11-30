---
ns: MISC
aliases: ["GET_STRING_HASH"]
confidence: rage.tools estimate low
---
## _GET_STAT_HASH_KEY

```c
// 0x7E79460914D3E425
int _GET_STAT_HASH_KEY(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E87C30",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_STAT_HASH_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "Hashes the string with hash function slot 4 (one-at-a-time hash variant, 32-bit result); native.cs wraps it as a typed-hash constructor. Slot 4's namespace (stat is a guess) is not shown by the handler."
}
```
