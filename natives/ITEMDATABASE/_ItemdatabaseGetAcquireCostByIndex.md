---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_ACQUIRE_COST"]
confidence: rage.tools exe-ghidra-medium
---
## _ITEMDATABASE_GET_ACQUIRE_COST_BY_INDEX

```c
// 0x985DA88A988D57C3
BOOL _ITEMDATABASE_GET_ACQUIRE_COST_BY_INDEX(Hash p0, int p1, Any* p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03E8CFD0",
 "calls": 13,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "Fills the index-th acquire cost of an item; scripts loop i < _ITEMDATABASE_GET_ACQUIRE_COSTS_COUNT(item) and test f_0 == cost_shop_default; renamed because GET_ACQUIRE_COST, a prefix of the count (next handler), would sort after it"
}
```
