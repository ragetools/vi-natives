---
ns: INVENTORY
aliases: ["_INVENTORY_ADD_ITEMS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_ADD_ITEM_BY_GUID

```c
// 0x89A26B655BE4EE2C
int _INVENTORY_ADD_ITEM_BY_GUID(int inventory, Any* guid);
```

## Parameters
* **inventory**:
* **guid**:

## Return value

## Research
```json
{
 "rva": "0x03E89270",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Fetches an inventory by id, checks the guid's type tag, copies it and moves the item in, returning an int or a default. Calls the inventory move and guid compare helpers. | third blind reading agrees: _INVENTORY_ADD_INVENTORY_ITEM"
}
```
