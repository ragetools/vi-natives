---
ns: COLLECTABLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _COLLECTABLE_GET_REWARD_FOR_TYPE

```c
// 0xF591D61635435CB3
int _COLLECTABLE_GET_REWARD_FOR_TYPE(Hash collectable, Hash type);
```

## Parameters
* **collectable**:
* **type**:

## Return value

## Research
```json
{
 "rva": "0x03CCF2E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "143ce9dd0 resolves the collectable record; if its vfunc +0x48 is true it calls vfunc +0x50(&out, type) and returns the value, else 0; the one call precedes _COLLECTABLE_INCREMENT_NUM_FOUND_WITH_FLAG. | third blind reading agrees: _COLLECTABLE_GET_REWARD"
}
```
