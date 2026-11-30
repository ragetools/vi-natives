---
ns: INVENTORY
aliases: ["_SET_INVENTORY_LOOT_FOR_ENTITY"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_ITEM_FOR_ENTITY

```c
// 0x9B10D2F10DC7C11E
void _SET_ITEM_FOR_ENTITY(int inventoryId, Entity p1, Any* guid);
```

## Parameters
* **inventoryId**:
* **p1**:
* **guid**:

## Research
```json
{
 "rva": "0x03E90980",
 "calls": 17,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Resolves the entity, finds the guid in inventory id's items (InventoryGetInventoryItem) and stores it on entity component 0x21 (created on demand); inventory 0/-1 or no guid clears +0x1030 to -1. Scripts pass -1 when releasing a ped. | adjudicated (new)"
}
```
