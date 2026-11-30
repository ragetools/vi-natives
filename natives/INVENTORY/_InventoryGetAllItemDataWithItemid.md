---
ns: INVENTORY
aliases: ["_INVENTORY_GET_ALL_ITEMS_WITH_KEY"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _INVENTORY_GET_ALL_ITEM_DATA_WITH_ITEMID

```c
// 0x8494376A48A2BF5C
Any _INVENTORY_GET_ALL_ITEM_DATA_WITH_ITEMID(int inventoryId, int itemId);
```

## Parameters
* **inventoryId**:
* **itemId**:

## Return value

## Research
```json
{
 "rva": "0x03E89F00",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "item by 1-cell id (same lookup as GET_ITEM_HAS_TAG) that lacks tag 0xA9CC1A47; builds a script array of type 0x77F7E723FE961BD2 with fillers shared only with GET_FULL_INVENTORY_ITEM_DATA. Scripts call it per child id from 0x2234 for tagged items | adjudicated (new)"
}
```
