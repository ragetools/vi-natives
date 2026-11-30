---
ns: ITEMDATABASE
confidence: rage.tools listing-guess
---
## _ITEMDATABASE_GET_BUNDLE_ID

```c
// 0xF494897576E5BA69
int _ITEMDATABASE_GET_BUNDLE_ID(int p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8D7C0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_TREE_FOR_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "Item record (140b1ed80), then looks its +0x14 hash up in the item database's +0x20 table (the one the two previous handlers walk) and returns the entry's id; script treats 0 as an empty list; renamed to sort after GET_ITEM_PATHSET"
}
```
