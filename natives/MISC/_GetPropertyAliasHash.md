---
ns: MISC
aliases: ["_GET_PROP_HASH_FROM_STRUCT"]
confidence: rage.tools estimate low
---
## _GET_PROPERTY_ALIAS_HASH

```c
// 0xCFAA3941C99C273E
int _GET_PROPERTY_ALIAS_HASH(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E86FE0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_PROPERTY_ALIAS_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "reads a hash through the pointer and maps ~10 fixed hashes to other hashes (default 0xa7ef53b4, else 0); shared.cs adds the result for each non-zero field of a 3-hash struct to a HashString list. Noun is a guess."
}
```
