---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_ITEM_SUBSET_LIST"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SUBSETS

```c
// 0xFFE079C8E451C6C2
Any _ITEMDATABASE_GET_ITEM_SUBSETS(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8DD30",
 "calls": 35,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SUBSETS",
 "estimate_confidence": "low",
 "estimate_evidence": "Same tree: root by hash, optional path of child ids, builds a script array (type 0x759E9250) of the node's children (copies 0x10 bytes + flag each); scripts size a typed array by its Length."
}
```
