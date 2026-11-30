---
ns: MISC
aliases: ["GET_CHARACTER_TYPE_FROM_NAME"]
confidence: rage.tools estimate low
---
## _GET_ARBITRARY_STRING_HASH

```c
// 0xE6F5EF355D60987E
Any _GET_ARBITRARY_STRING_HASH(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E84C20",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_ARBITRARY_STRING_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "No script lock; takes a script string and returns its 64-bit Murmur3-style hash (constants 0x87c37b91114253d5/0x4cf5ad432745937f) through the engine string-hash hook. native.cs wraps it for non-empty strings, else 0."
}
```
