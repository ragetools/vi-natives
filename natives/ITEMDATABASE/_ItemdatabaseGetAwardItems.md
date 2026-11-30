---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_AWARD_LIST"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ITEMDATABASE_GET_AWARD_ITEMS

```c
// 0x47B8464CA68E127D
BOOL _ITEMDATABASE_GET_AWARD_ITEMS(Hash award, Any* items, int unused);
```

## Parameters
* **award**:
* **items**:
* **unused**:

## Return value

## Research
```json
{
 "rva": "0x03E8D1C0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Binary-searches the award table (shared with FILLOUT_AWARD_ITEM_INFO, GET_AWARD_UNLOCK_FLAG_COUNT), copies the award's item-hash array into the script array; scripts then iterate the result. | third blind reading agrees: _ITEMDATABASE_GET_AWARD_ITEMS"
}
```
