---
ns: MISC
aliases: ["GET_UTF8_WORD_COUNT"]
confidence: rage.tools estimate low
---
## _GET_TYPED_HASH_KEY_8

```c
// 0x79CCE2275741E1B9
int _GET_TYPED_HASH_KEY_8(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E88090",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_TYPED_HASH_KEY_8",
 "estimate_confidence": "low",
 "estimate_evidence": "Hashes the string with hash function slot 8 (32-bit result) via the engine hash table; native.cs wraps it as a typed-hash constructor. Slot 8's namespace is unknown."
}
```
