---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_ITEM_STAT_DATA"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SOURCE_RULES

```c
// 0xA5E78ACDE0708B78
BOOL _ITEMDATABASE_GET_ITEM_SOURCE_RULES(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8DC60",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SOURCE_RULES",
 "estimate_confidence": "low",
 "estimate_evidence": "DB 14abb8e50 table +0x30 (0x28-byte records) lookup; fills {hash, include list, exclude list} of 8-byte pairs; 0xD790 uses the same two lists as include/exclude. Noun invented."
}
```
