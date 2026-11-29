---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ALL_PATHSET_ITEMS

```c
// 0x700BF7CCD29D042B
BOOL _GET_ALL_PATHSET_ITEMS(int p0, int p1, int p2, int p3, Any* p4);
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
 "rva": "0x03E849D0",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MISC::_GET_ALL_PATHSET_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 5 cells -> bool: 140b44d50(DAT_14a922bd8,a0) item table + 143338d40(a2), 1408f8c70 fills a list, returns an array of 0x631204C1 elements; near _ITEMDATABASE_GET_ITEM_PATHSET"
}
```
