---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_CATEGORY_GET_DATA_VECTOR

```c
// 0x04B2C374EA2D9616
BOOL _COLLECTABLE_CATEGORY_GET_DATA_VECTOR(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x03CCEAA0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(cat, sub, attribute, &vec) -> found: attribute vfunc +0x38 writes 16 bytes; shared.cs func_1A91A0 (item twin 0x34C0) compares the result with the zero vector (bytes_equal_12) and returns 2 cells; last of the typed getters"
}
```
