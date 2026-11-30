---
ns: ITEMDATABASE
confidence: rage.tools listing-guess
---
## _ITEMDATABASE_GET_BUNDLE_ITEM_INFO

```c
// 0xB49974A8A2B75881
BOOL _ITEMDATABASE_GET_BUNDLE_ITEM_INFO(int p0, Any* p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E8D760",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_TREE_CHILDREN",
 "estimate_confidence": "low",
 "estimate_evidence": "Same +0x20 table and path descent as the previous handler, then resizes the out script array to the node's child count and copies each child's hash, byte flag and int; renamed so it sorts after _ITEMDATABASE_GET_ITEM_PATHSET"
}
```
