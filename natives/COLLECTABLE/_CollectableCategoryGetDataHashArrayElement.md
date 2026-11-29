---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_CATEGORY_GET_DATA_HASH_ARRAY_ELEMENT

```c
// 0x85D9F0FEF9001AA5
BOOL _COLLECTABLE_CATEGORY_GET_DATA_HASH_ARRAY_ELEMENT(int p0, int p1, int p2, int p3, Any* p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03CCE910",
 "calls": 4,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(cat, sub, attribute, index, &out) -> found: attribute vfunc +0x80(&out, index); filled into a HashString array of size 0x2041; after GET_DATA_FLOAT, and HASH_ARRAY_ELEMENT sorts before HASH (0xD334)"
}
```
