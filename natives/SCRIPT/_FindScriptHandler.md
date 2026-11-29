---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _FIND_SCRIPT_HANDLER

```c
// 0xCF43114C7FD28FEB
int _FIND_SCRIPT_HANDLER(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FEBB0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(id, &handle) -> int: FUN_141456410 -> FUN_141456480(&id, null, &false, &out): the 0xD833 lookup in DAT_147bc4e38 without a callback, out = entry +0, returns entry +0xC (0 and out -1 when absent); shared builds a {handle, id} pair from it; 0x9552 tests the handle"
}
```
