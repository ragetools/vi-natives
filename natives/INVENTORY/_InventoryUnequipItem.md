---
ns: INVENTORY
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_UNEQUIP_ITEM

```c
// 0x14CF9C31606769B5
int _INVENTORY_UNEQUIP_ITEM(int inventoryId, Any* request);
```

## Parameters
* **inventoryId**:
* **request**:

## Return value

## Research
```json
{
 "rva": "0x03E8B790",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "request object typed 0x86BA714288F9BB91 (guid, slot from the item's current slot), checked against the equipped state (shared with _INVENTORY_EQUIP_ITEM_WITH_GUID) and submitted; returns a transaction id | blind second reading: _INVENTORY_UNEQUIP_ITEM_WITH_GUID"
}
```
