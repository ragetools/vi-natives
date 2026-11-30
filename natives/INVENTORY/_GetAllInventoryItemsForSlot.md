---
ns: INVENTORY
aliases: ["_GET_ALL_PATHSET_ITEMS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_ALL_INVENTORY_ITEMS_FOR_SLOT

```c
// 0x700BF7CCD29D042B
BOOL _GET_ALL_INVENTORY_ITEMS_FOR_SLOT(int inventory, int item_type, int slot, int role, Any* items);
```

## Parameters
* **inventory**:
* **item_type**:
* **slot**:
* **role**:
* **items**:

## Return value

## Research
```json
{
 "rva": "0x03E849D0",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "Four ints plus an out array; returns false on failure; reaches inventory item-count helpers; shared.cs loops over the array. | third blind reading agrees: _GET_ALL_INVENTORY_ITEMS_WITH_ROLE"
}
```
