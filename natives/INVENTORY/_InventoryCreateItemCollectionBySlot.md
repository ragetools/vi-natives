---
ns: INVENTORY
confidence: rage.tools exe-behaviour-medium
---
## _INVENTORY_CREATE_ITEM_COLLECTION_BY_SLOT

```c
// 0x63DA4F4BDF9233AA
int _INVENTORY_CREATE_ITEM_COLLECTION_BY_SLOT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E89CA0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(inventoryId, key, slot or -1) -> collection handle: 143eabd20 takes a free entry of the collection table 0x1498f7370 (143eabdd0), 142ec2410(inventory, key, 1<<(slot&7) or 0) and stores (inventory, collection); scripts free it with _INVENTORY_RELEASE_ITEM_COLLECTION and read it with _INVENTORY_GET_ITEM_FROM_COLLECTION_INDEX; sorts just before _INVENTORY_CREATE_ITEM_COLLECTION_WITH_FILTER"
}
```
