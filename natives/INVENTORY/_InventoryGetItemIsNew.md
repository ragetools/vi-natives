---
ns: INVENTORY
aliases: ["INVENTORY_IS_GUID_VALID"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_GET_ITEM_IS_NEW

```c
// 0x0AAC99DD4E228B5E
BOOL _INVENTORY_GET_ITEM_IS_NEW(int inventoryId, Any* guid);
```

## Parameters
* **inventoryId**:
* **guid**:

## Return value

## Research
```json
{
 "rva": "0x03E8A6A0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "finds the item by guid (same lookup as INVENTORY_GET_INVENTORY_ITEM) and returns its byte +0x44 as bool, the flag _INVENTORY_GET_INVENTORY_ITEM_CHILD copies to InventoryItemData+0x28; meaning of the flag guessed | third blind reading agrees: _INVENTORY_GET_ITEM_IS_NEW"
}
```
