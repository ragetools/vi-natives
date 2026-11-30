---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_CATEGORY_GET_DATA_FLOAT

```c
// 0xE05824820DC40D83
BOOL _COLLECTABLE_CATEGORY_GET_DATA_FLOAT(int p0, int p1, int p2, Vector3* p3);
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
 "rva": "0x03CCE8B0",
 "calls": 10,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(category, subcategory, attribute hash, &float) -> found: same lookup as 0x9DF3 (thunk_FUN_143cea290), vfunc +0x30 stored with VMOVSS; item-level fallback partner 0x9E71 in shared.cs func_1A8F49; follows the bool getter in handler order"
}
```
