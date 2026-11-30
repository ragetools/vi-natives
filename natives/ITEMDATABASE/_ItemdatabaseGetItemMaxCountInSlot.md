---
ns: ITEMDATABASE
aliases: ["_GET_ITEM_SLOT_MAX_COUNT"]
confidence: rage.tools exe-ghidra-medium
---
## _ITEMDATABASE_GET_ITEM_MAX_COUNT_IN_SLOT

```c
// 0x1D895AB517F1AF41
int _ITEMDATABASE_GET_ITEM_MAX_COUNT_IN_SLOT(int p0, Hash p1, Hash p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8D940",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Item def lookup, scans (value, hash) pairs at def+0x48/+0x40 for the slot hash, falling back to the 0xD7E2D44A default entry; scripts call it per compatible slot and treat <0 as no limit. _GET_ITEM_SLOT_MAX_COUNT sorts outside the window"
}
```
