---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_ITEM_STORAGE_OFFSET"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SUBSET_ENTRIES

```c
// 0xD6970931B37304B3
Entity _ITEMDATABASE_GET_ITEM_SUBSET_ENTRIES(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8DCC0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SUBSET_ENTRIES",
 "estimate_confidence": "low",
 "estimate_evidence": "DB 14abb8e50 tree: root by hash, then follows a script int array of child ids (143e9b820) and returns that node's entry list (0x18-byte elements, item hash first) as a 2-cell array; scripts read each element's first int."
}
```
