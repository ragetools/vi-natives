---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_TRY_GET_ITEMS_BY_PATHSET_DEEP

```c
// 0x516AB3462C14431D
BOOL _INVENTORY_TRY_GET_ITEMS_BY_PATHSET_DEEP(int p0, int p1, int p2, Any p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E8B6D0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_TRY_GET_ITEMS_BY_PATHSET_DEEP",
 "estimate_confidence": "low",
 "estimate_evidence": "(inventory, pathset, item, &InventoryItemGuid[]) -> bool: resolves the pathset (143338d40), walks with the recursive iterator and fills the array; scripts pick it over 0x3804 when a 'deep' flag is set"
}
```
