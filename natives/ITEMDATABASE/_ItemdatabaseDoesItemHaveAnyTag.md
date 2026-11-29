---
ns: ITEMDATABASE
confidence: rage.tools exe-behaviour
---
## _ITEMDATABASE_DOES_ITEM_HAVE_ANY_TAG

```c
// 0x3B4847F6025E2FB2
BOOL _ITEMDATABASE_DOES_ITEM_HAVE_ANY_TAG(int p0, Entity p1, Any* p2, int p3);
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
 "rva": "0x03E8CA20",
 "calls": 50,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(item, tag array, &outIndex, p3) -> bool: item 140b1ed80(DAT_14abb75a0), tag list +0x30 (count +0x38, stride 8) searched for any hash of the array, out = index in the array; _ITEMDATABASE_DOES_ITEM_HAVE_TAG (next handler, 0x3e8ca90) scans the same list for one hash"
}
```
