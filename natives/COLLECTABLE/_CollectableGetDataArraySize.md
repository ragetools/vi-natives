---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_GET_DATA_ARRAY_SIZE

```c
// 0xEAF7737205D063EB
BOOL _COLLECTABLE_GET_DATA_ARRAY_SIZE(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CCEE60",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(item, attribute, &count) -> found: 143cea0a0 item 14154f340 attribute 141787c50 vfunc +0x58; shared.cs func_1A8F96 allocates HashString[count] and fills it with 0xC7AB(item, attr, i, &out), falling back to category twins 0x2041/0x85D9; before _COLLECTABLE_GET_DATA_BOOL"
}
```
