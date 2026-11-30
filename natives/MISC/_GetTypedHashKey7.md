---
ns: MISC
aliases: ["GET_UTF8_STRING_LENGTH"]
confidence: rage.tools estimate low
---
## _GET_TYPED_HASH_KEY_7

```c
// 0x7BE95D5FB0856A94
int _GET_TYPED_HASH_KEY_7(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E88020",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_TYPED_HASH_KEY_7",
 "estimate_confidence": "low",
 "estimate_evidence": "Hashes the string with hash function slot 7 (32-bit result) via the engine hash table at 0x1499fed18; native.cs wraps it as a typed-hash constructor. Slot 7's namespace is unknown."
}
```
