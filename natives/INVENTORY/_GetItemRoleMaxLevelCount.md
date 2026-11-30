---
ns: INVENTORY
confidence: rage.tools listing-guess
---
## _GET_ITEM_ROLE_MAX_LEVEL_COUNT

```c
// 0xF130826A5222E183
int _GET_ITEM_ROLE_MAX_LEVEL_COUNT(int p0, int p1, Hash p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8A700",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_GET_ITEM_QUANTITY_IN_PATHSET",
 "estimate_confidence": "low",
 "estimate_evidence": "Sums the quantity of an item id inside a pathset (or the item's default one) via 142ebe290; shared.cs passes _ITEMDATABASE_GET_ITEM_PATHSET; old name sorted before anchor INVENTORY_GET_INVENTORY_ITEM"
}
```
