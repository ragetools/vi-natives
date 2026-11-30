---
ns: DATABINDING
aliases: ["_REGISTER_UIAPP_CALLBACK"]
confidence: rage.tools estimate low
---
## _DATABINDING_REGISTER_SOURCE_CALLBACK

```c
// 0x6798EC4CB000A1CB
void _DATABINDING_REGISTER_SOURCE_CALLBACK(Hash p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CCF90",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "DATABINDING::_DATABINDING_REGISTER_SOURCE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "(appHash, delegate) -> 145beffc0 inserts the delegate under the hash in registry DAT_149e249a8 (0xD0-byte buckets); scripts pass UI app hashes (\"credits\", 0xD2470CCB) with a handler, the alternative branch calls 0xEA985A67AAF84F7A."
}
```
