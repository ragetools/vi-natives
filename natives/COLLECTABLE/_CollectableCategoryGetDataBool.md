---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_CATEGORY_GET_DATA_BOOL

```c
// 0x9DF3B998E4196A44
BOOL _COLLECTABLE_CATEGORY_GET_DATA_BOOL(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x03CCE850",
 "calls": 10,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(category, subcategory, attribute hash, &bool) -> found: thunk_FUN_143cea290 finds the record in DAT_149dc62b8+0x60 by (p1, p2), then attribute p3 in its +0x78 table (FUN_141787c50); vfunc +0x18 writes a byte; shared.cs wrappers read the item value first (0xD166) and fall back to this one; family of ten typed getters (enum +0x10, count +0x58, bool +0x18, float +0x30, element +0x80, +0x40, int +0x2"
}
```
