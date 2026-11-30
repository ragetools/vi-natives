---
ns: INVENTORY
aliases: ["_INVENTORY_GET_ITEM_HAS_TAG"]
confidence: rage.tools exe-ghidra-medium
---
## _INVENTORY_GET_IS_ITEM_TAGGED

```c
// 0xBEE0057C21BA7283
BOOL _INVENTORY_GET_IS_ITEM_TAGGED(int p0, int p1, Hash p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8A570",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Finds the item by id and returns its vfunc +0x90(tag); scripts test tag 0xA9CC1A47. Renamed from GET_ITEM_HAS_TAG so the run OfCharacter < this < GetItemData < GetItemFromCollectionIndex sorts"
}
```
