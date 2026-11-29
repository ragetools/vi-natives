---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_REQUIRED_ITEMS_FOR_PATHSET_LEVEL

```c
// 0xB5861D31A27F7772
BOOL _GET_REQUIRED_ITEMS_FOR_PATHSET_LEVEL(int p0, int p1, int p2, int p3, Any* p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03E87610",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_REQUIRED_ITEMS_FOR_PATHSET_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id f_8 looked up in DAT_14a922bd8 via 140b44d50, itemKey, pathset from _ITEMDATABASE_GET_ITEM_PATHSET, index, &out) -> bool: 143338d40(pathset), 142ec22c0 collects entries, fills a script array of type 0x631204C1D9D2E68F; what the entries are (rewards/requirements) is not shown"
}
```
