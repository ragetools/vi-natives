---
ns: INTERIOR
confidence: rage.tools exe-behaviour-medium
---
## _GET_INTERIOR_BY_NAME_HASH

```c
// 0xABBC7BD3B2060572
int _GET_INTERIOR_BY_NAME_HASH(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E85DA0",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "64-bit hash -> 1455b05b0 finds an interior, handle built from pool DAT_149e576c8 index and generation; literals are 64-bit hashes (0x43B09F07289813B8...); used with ACTIVATE/DEACTIVATE_INTERIOR_ENTITY_SET and IS_VALID_INTERIOR; GET_INTERIOR_FROM_COLLISION (the only list name in the bracket) is taken"
}
```
