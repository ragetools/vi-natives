---
ns: ITEMDATABASE
confidence: rage.tools listing-guess
---
## _ITEMDATABASE_GET_BUNDLE_ITEM_COUNT

```c
// 0xFEFEA206CCCD96A4
int _ITEMDATABASE_GET_BUNDLE_ITEM_COUNT(int p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8D700",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_TREE_CHILD_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the id up in the item database's +0x20 table (not the bundle db 14abb9aa8), returns the root count or, given a path array of hashes, descends level by level and returns that node's child count; renamed: GET_BUNDLE_* cannot sort after GET_HAS_SLOT/ITEM_PATHSET"
}
```
