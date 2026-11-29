---
ns: INVENTORY
confidence: rage.tools estimate medium
---
## _INVENTORY_GET_INVENTORY_ITEM_CHILD

```c
// 0xD4C7C4BB3265B7A0
BOOL _INVENTORY_GET_INVENTORY_ITEM_CHILD(int p0, Any* p1, int p2, Any* p3);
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
 "rva": "0x03E8A3F0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_GET_INVENTORY_ITEM_CHILD",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among INVENTORY_GET_CHILDREN_IN_SLOT_COUNT < INVENTORY_GET_GUID_FROM_ITEMID < INVENTORY_GET_INVENTORY_ID_FROM_PED < INVENTORY_GET_INVENTORY_ID_FROM_VEHICLE < INVENTORY_GET_INVENTORY_ITEM_CHILD < INVENTORY_GET_INVENTORY_IS_VALID < INVENTORY_GET_INVENTORY_ITEM < INVENTORY_GET_INVENTORY_OF_CHARACTER < INVENTORY_GET_FULL_INVENTORY_ITEM_DATA; "
}
```
