---
ns: MISC
aliases: ["GET_UTF8_CHARACTER_COUNT"]
confidence: rage.tools estimate low
---
## _GET_TYPED_HASH_KEY_2

```c
// 0x3B786C0D6288906E
Any _GET_TYPED_HASH_KEY_2(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E87FC0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_TYPED_HASH_KEY_2",
 "estimate_confidence": "low",
 "estimate_evidence": "Hashes the string with hash function slot 2 (same hasher GET_HASH_KEY reaches) and returns the 64-bit cell; native.cs wraps it as a typed-hash constructor. The namespace slot 2 stands for is unknown."
}
```
