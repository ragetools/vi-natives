---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_BUNDLE_ACQUIRE_COST"]
confidence: rage.tools exe-ghidra-medium
---
## _ITEMDATABASE_GET_BUNDLE_ACQUIRE_COST_BY_INDEX

```c
// 0x40078091C5F49985
BOOL _ITEMDATABASE_GET_BUNDLE_ACQUIRE_COST_BY_INDEX(Hash p0, int p1, Any* p2, int p3);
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
 "rva": "0x03E8D2E0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Finds the key in the cost database DAT_14abb9aa8 and fills the index-th cost; scripts loop i < _ITEMDATABASE_GET_BUNDLE_ACQUIRE_COSTS_COUNT(bundle); renamed so it sorts before that count, of which GET_BUNDLE_ACQUIRE_COST is a prefix"
}
```
