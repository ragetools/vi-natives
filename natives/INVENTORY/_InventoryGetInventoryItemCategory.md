---
ns: INVENTORY
aliases: ["_INVENTORY_GET_INVENTORY_ID_QUERY_STATE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _INVENTORY_GET_INVENTORY_ITEM_CATEGORY

```c
// 0x370F26D5ED02CF31
int _INVENTORY_GET_INVENTORY_ITEM_CATEGORY(int inventoryId, int itemId);
```

## Parameters
* **inventoryId**:
* **itemId**:

## Return value

## Research
```json
{
 "rva": "0x03E8A390",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "inventory 140b44d50; 140c38210 locks the item table (+0x10), finds the item by 1-cell id and returns its kind field +0xEC, 0 if absent. Scripts require 5 before 0xB162 reads kit info; 0x0B88 accepts 5..6 | adjudicated (A)"
}
```
