---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_CATEGORY_GET_DATA_INT

```c
// 0xC6F3CEE762B06AB9
BOOL _COLLECTABLE_CATEGORY_GET_DATA_INT(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x03CCE9E0",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(cat, sub, attribute, &int) -> found: attribute vfunc +0x20 returns the value; shared.cs func_1A8EFC returns it directly after item twin 0x5701; between GET_DATA_HASH and the text getter"
}
```
