---
ns: INVENTORY
aliases: ["_INVENTORY_GET_FULL_INVENTORY_ITEM_DATA"]
confidence: rage.tools exe-ghidra-medium
---
## _INVENTORY_GET_ITEM_DATA_WITH_GUID

```c
// 0x4FC0409EFDA5E4E0
Any _INVENTORY_GET_ITEM_DATA_WITH_GUID(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8A5D0",
 "calls": 91,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Finds the item by guid, its vfunc +0x38 data, converted by four type checks into a script object or null; scripts cast it to an item-data class. GET_FULL_... sorts before the anchor INVENTORY_GET_INVENTORY_ITEM"
}
```
