---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_GET_DATA_BOOL

```c
// 0xD166358DFD9E1589
BOOL _COLLECTABLE_GET_DATA_BOOL(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CCEEC0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(item hash, attribute hash, &bool) -> found: FUN_143ce9ec0 resolves the item (FUN_14154f340) and its attribute (FUN_141787c50), vfunc +0x18 writes a byte; shared.cs func_1A8EAF tries this, then the category value 0x9DF3, then a default; item family in the same type order as the category one; sorts after _COLLECTABLE_GET_CATEGORY"
}
```
