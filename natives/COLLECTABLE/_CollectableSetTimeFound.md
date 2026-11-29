---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_SET_TIME_FOUND

```c
// 0x39E90BE336D26161
void _COLLECTABLE_SET_TIME_FOUND(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CCF550",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(collectable, int64): FUN_142f63800 stores the value at record +0x18, the field _COLLECTABLE_GET_TIME_FOUND reads; called right after _COLLECTABLE_INCREMENT_NUM_FOUND with a time from 0x484E801B01B4B2DF (discoverables)"
}
```
