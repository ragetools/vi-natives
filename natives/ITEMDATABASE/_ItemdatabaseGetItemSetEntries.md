---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_ITEM_RESTRICTIONS"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SET_ENTRIES

```c
// 0x5A40EA054C33F259
Entity _ITEMDATABASE_GET_ITEM_SET_ENTRIES(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8DA00",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SET_ENTRIES",
 "estimate_confidence": "low",
 "estimate_evidence": "DB 14abb8e50 tree: finds the root record by hash, then (subset != 0) the node by recursive child search, returns its entry list (+0x18/+0x20, 0x18-byte elements) as a 2-cell array; scripts copy it into a typed array."
}
```
