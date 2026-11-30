---
ns: WEAPON
confidence: rage.tools exe-ghidra-adjudicated
---
## _WEAPON_GET_OBJECT_FROM_INVENTORY_ITEM

```c
// 0x6C2584EC05513F56
Entity _WEAPON_GET_OBJECT_FROM_INVENTORY_ITEM(int inventoryId, Any* itemGuid);
```

## Parameters
* **inventoryId**:
* **itemGuid**:

## Return value

## Research
```json
{
 "rva": "0x03E93070",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "Inventory id -> registry 0x14A922BD8 -> owner +0x130 (type 3); looks the 16-byte guid up in its weapon component, else scans the object pool for +0x2010 == guid; returns the entity. Scripts pass _INVENTORY_GET_INVENTORY_ID_FROM_PED and break fragments of it. Region tail after UPDATE_*. | adjudicated (A)"
}
```
