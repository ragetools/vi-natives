---
ns: INVENTORY
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_TRY_GET_ITEMS_BY_PATHSET

```c
// 0x3804B0766C7C3C45
BOOL _INVENTORY_TRY_GET_ITEMS_BY_PATHSET(int inventoryId, int pathset, Hash item, Any* outGuids);
```

## Parameters
* **inventoryId**:
* **pathset**:
* **item**:
* **outGuids**:

## Return value

## Research
```json
{
 "rva": "0x03E8B730",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "same signature and caller as 0x516A (the flag-off branch): pathset lookup 143338d40, direct children via 142eb7360, fills an InventoryItemGuid array | third blind reading agrees: _INVENTORY_TRY_GET_ITEMS_IN_SLOT"
}
```
