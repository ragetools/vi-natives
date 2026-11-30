---
ns: INVENTORY
confidence: rage.tools listing-guess
---
## _INVENTORY_GET_INVENTORY_ITEM_FIT_SLOT

```c
// 0x90507B02466E01E9
BOOL _INVENTORY_GET_INVENTORY_ITEM_FIT_SLOT(Hash p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8D820",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_CAN_FIT_SLOTS",
 "estimate_confidence": "low",
 "estimate_evidence": "Item db ready check, item def lookup (140b1ed80), copies the 4-byte hash list at def+0x28 (count +0x30) into the script array. INVENTORY_GET_... guess sorts before ITEMDATABASE_FILLOUT_ITEM_INFO, outside the window; must sit between GET_BUNDLE_ID and GET_COMPONENT_ITEM"
}
```
