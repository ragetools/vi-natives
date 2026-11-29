---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DISCOVERABLE_STRING_HASH

```c
// 0xD4D69ABE605E6C2A
int _GET_DISCOVERABLE_STRING_HASH(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD1900",
 "calls": 79,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_DISCOVERABLE_STRING_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, key hash) -> hash: thunk_FUN_142f68ee0 = location definition +0x20 first table (count +0, entries +8); keys 0x0F22D5C9 \"subtype\", 0xD6C14496 \"description\", 0xAD1E37E4 \"boneid\", result compared with 0x047430EA \"gym\"; noun caveat as 0x52A8"
}
```
