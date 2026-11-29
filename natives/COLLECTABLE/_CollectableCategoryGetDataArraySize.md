---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_CATEGORY_GET_DATA_ARRAY_SIZE

```c
// 0x2041CB14F92D92CD
BOOL _COLLECTABLE_CATEGORY_GET_DATA_ARRAY_SIZE(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x03CCE7F0",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(cat, sub, attribute, &count) -> found: attribute vfunc +0x58; shared.cs func_1A8F96 allocates HashString[count] and fills it with 0x85D9(cat, sub, attr, i, &out); item twin 0xEAF7/0xC7AB; sorts before GET_DATA_BOOL"
}
```
