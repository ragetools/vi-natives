---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_UNIQUE_FLAG

```c
// 0x3E2BAA92DAD86190
BOOL _ITEMDATABASE_GET_ITEM_UNIQUE_FLAG(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8DDF0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_UNIQUE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, int) -> byte +0x10 of a DAT_14abb81f8 record (1420a04c0); script skips an item when it is set; sorts between _GET_ITEM_TINT_INDEX and _GET_PRIORITY_ACCESS_AWARD"
}
```
