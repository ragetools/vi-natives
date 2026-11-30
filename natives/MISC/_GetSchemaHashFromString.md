---
ns: MISC
aliases: ["GET_SCRIPT_NAME_HASH"]
confidence: rage.tools estimate low
---
## _GET_SCHEMA_HASH_FROM_STRING

```c
// 0xC301F0251E3B2F53
Any _GET_SCHEMA_HASH_FROM_STRING(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E878E0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_SCHEMA_HASH_FROM_STRING",
 "estimate_confidence": "low",
 "estimate_evidence": "string -> GET_HASH_KEY's hasher with hash namespace index 0xB, 64-bit result; native.cs helper sets a typed HashString from a non-empty string. Noun is a guess fitted to the window."
}
```
