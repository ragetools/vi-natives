---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_RESTRICTIONS

```c
// 0x5A40EA054C33F259
Entity _ITEMDATABASE_GET_ITEM_RESTRICTIONS(int p0, int p1, int p2);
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
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_RESTRICTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, subKey, 0) -> array (2 cells, 0x18-byte elements): database DAT_14abb8e50 +0x10 lookup (145ebbd30), whole list +0x18/+0x20 when subKey is 0 else the sublist matched by 14333a7e0 (+0x28/+0x30); scripts copy the array into a local; what the database holds is unknown"
}
```
