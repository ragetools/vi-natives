---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_STORAGE_OFFSET

```c
// 0xD6970931B37304B3
Entity _ITEMDATABASE_GET_ITEM_STORAGE_OFFSET(int p0, Any* p1, int p2);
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
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_STORAGE_OFFSET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, int, 0) -> 2 cells (a vector) from table DAT_14abb8e50 (145ebbd30, 143e9b820); sorts before _ITEMDATABASE_GET_ITEM_TINT_INDEX"
}
```
