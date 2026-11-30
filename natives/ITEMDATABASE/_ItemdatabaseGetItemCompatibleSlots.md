---
ns: ITEMDATABASE
aliases: ["_INVENTORY_GET_INVENTORY_ITEM_COMPATIBLE_SLOTS"]
confidence: rage.tools exe-ghidra-medium
---
## _ITEMDATABASE_GET_ITEM_COMPATIBLE_SLOTS

```c
// 0x6F84BBD7653AC349
BOOL _ITEMDATABASE_GET_ITEM_COMPATIBLE_SLOTS(Hash p0, int* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8D8E0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Item def lookup, copies the first word of each 12-byte entry at def+0x18 (count +0x20) into the array; scripts then query a max count per returned slot (0x1D89). INVENTORY_ guess sorts outside the ITEMDATABASE window; renamed to sort after GET_COMPONENT_ITEM"
}
```
