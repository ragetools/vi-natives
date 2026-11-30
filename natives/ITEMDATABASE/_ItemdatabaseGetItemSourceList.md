---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_ITEM_SLOT_DATA"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SOURCE_LIST

```c
// 0x8BFBFDE2CEE11699
BOOL _ITEMDATABASE_GET_ITEM_SOURCE_LIST(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8DC00",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SOURCE_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "DB 14abb8e50 table +0x20 (0x18-byte records) lookup; fills {hash, list of 8-byte (item, variant) pairs}; the same table 0xD790 checks membership in. Noun invented."
}
```
