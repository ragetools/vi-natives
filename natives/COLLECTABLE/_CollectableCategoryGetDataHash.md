---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_CATEGORY_GET_DATA_HASH

```c
// 0xD33450A27D183474
BOOL _COLLECTABLE_CATEGORY_GET_DATA_HASH(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x03CCE980",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(cat, sub, attribute, &u32) -> found: attribute vfunc +0x40; item twin 0x3812; shared.cs generic wrappers use it when the requested type is an enum (Type.IsEnum) and compare 4 bytes; between the element getter and GET_DATA_INT"
}
```
