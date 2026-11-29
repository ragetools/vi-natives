---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SUBSET_LIST

```c
// 0xFFE079C8E451C6C2
Any _ITEMDATABASE_GET_ITEM_SUBSET_LIST(int p0, Any* p1, int p2);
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
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SUBSET_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, int array, 0) -> array: database DAT_14abb8e50 (same as 0x5A40/0xD790), builds a filtered list from the array of keys; scripts allocate a typed array of its Length; the noun is a guess"
}
```
