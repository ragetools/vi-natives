---
ns: INVENTORY
confidence: rage.tools exe-behaviour-medium
---
## _INVENTORY_GET_ITEM_HAS_TAG

```c
// 0xBEE0057C21BA7283
BOOL _INVENTORY_GET_ITEM_HAS_TAG(int p0, int p1, unsigned int p2);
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
 "evidence": "(inventoryId, key, tagHash) -> bool: 143ea7e00 inventory items +0x10, 14544f0a0(key) and the item's vfunc +0x90(tag); all calls pass tag 0xA9CC1A47 and branch between 0x8494 and the 0xE041/0x2234 loop; must sort after INVENTORY_GET_INVENTORY_ITEM"
}
```
