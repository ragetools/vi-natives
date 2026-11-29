---
ns: INVENTORY
aliases: ["_INVENTORY_GET_INVENTORY_ITEM_EQUIPPED_IN_SLOT"]
confidence: rage.tools exe-behaviour-medium
---
## _INVENTORY_GET_CHILDREN_IN_SLOT_ITEM

```c
// 0x4DA0A53541FEDA8E
BOOL _INVENTORY_GET_CHILDREN_IN_SLOT_ITEM(int p0, Any* p1, unsigned int p2, int p3, Any* p4);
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
 "rva": "0x03E8A130",
 "calls": 6,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(inventoryId, &parentGuid, slotHash, index, &itemData 64 bytes) -> bool: shared.cs bounds index by INVENTORY_GET_CHILDREN_IN_SLOT_COUNT(inventory, &guid, slot) then calls this to fill the item data (slot literals 0x9FD13851, 0x7A78C04D); core 143ea8280; X_ITEM sorts after X_COUNT, before INVENTORY_GET_GUID_FROM_ITEMID; RDR2 INVENTORY_GET_INVENTORY_ITEM_EQUIPPED_IN_SLOT does not sort here"
}
```
