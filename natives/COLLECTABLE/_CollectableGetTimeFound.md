---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_GET_TIME_FOUND

```c
// 0x6D7D3C8D8C395577
Any _COLLECTABLE_GET_TIME_FOUND(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF3F0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(collectable) -> int64 record +0x18 (FUN_143ce9db0); scripts pass it with the current time to _GET_DIFFERENCE_BETWEEN_TIMES; 0x39E90BE336D26161 writes the same +0x18"
}
```
