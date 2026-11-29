---
ns: INVENTORY
confidence: rage.tools exe-behaviour-medium
---
## _INVENTORY_FIND_GUID_FROM_ITEMID

```c
// 0xAAD84E6D43647EEB
Entity _INVENTORY_FIND_GUID_FROM_ITEMID(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E89E90",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(inventoryId, itemId) -> Guid (2 cells): 143eaba00 inventory items +0x10, 14544f0a0(items, &itemId) and copies 16 bytes at item +0xdc; scripts store it beside the item id; INVENTORY_GET_GUID_FROM_ITEMID (5 cells) is a different handler, so the verb is bent to sort after _INVENTORY_EQUIP_ITEM_WITH_GUID"
}
```
