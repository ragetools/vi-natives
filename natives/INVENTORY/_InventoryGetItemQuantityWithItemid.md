---
ns: INVENTORY
aliases: ["_INVENTORY_GET_INVENTORY_ITEM_COUNT_WITH_ITEMID"]
confidence: rage.tools exe-ghidra-medium
---
## _INVENTORY_GET_ITEM_QUANTITY_WITH_ITEMID

```c
// 0x0368842118780FA2
int _INVENTORY_GET_ITEM_QUANTITY_WITH_ITEMID(int p0, Hash p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8A820",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Total quantity of an item id in the inventory (two counting paths chosen by the bool); scripts test > 0. Same family as 0xFDC7 one handler later; old name sorted before INVENTORY_GET_INVENTORY_ITEM"
}
```
