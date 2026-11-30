---
ns: INVENTORY
aliases: ["_INVENTORY_GET_INVENTORY_ITEM_COUNT_WITH_GUID"]
confidence: rage.tools exe-ghidra-medium
---
## _INVENTORY_GET_ITEM_QUANTITY_WITH_GUID

```c
// 0xFDC7DDEE3681F2DC
int _INVENTORY_GET_ITEM_QUANTITY_WITH_GUID(int p0, Any* p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8A760",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Finds item by guid and returns its quantity (+0x18), 0 when the bool is set and the item is equipped; shared.cs sums it over guids. ..._INVENTORY_ITEM_COUNT_... sorts before anchor INVENTORY_GET_INVENTORY_ITEM"
}
```
