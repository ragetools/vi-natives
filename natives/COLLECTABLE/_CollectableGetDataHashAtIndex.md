---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_GET_DATA_HASH_AT_INDEX

```c
// 0xC7ABD23857DB9E83
BOOL _COLLECTABLE_GET_DATA_HASH_AT_INDEX(int p0, int p1, int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03CCEFE0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(collectable, key, index, &out): data value vfunc +0x80(&out, index); the shared wrapper fills a HashString[] from 0 to the count 0xEAF7737205D063EB returns, falling back to category twin 0x85D9F0FEF9001AA5; X_SUFFIX sorts before X, so it lies just before _HASH"
}
```
