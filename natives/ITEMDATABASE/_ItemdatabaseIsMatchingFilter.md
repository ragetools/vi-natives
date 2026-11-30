---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_IS_PAIR_ALLOWED"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_IS_MATCHING_FILTER

```c
// 0xD790C2F4B1F419C5
BOOL _ITEMDATABASE_IS_MATCHING_FILTER(int p0, int p1, int p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03E8E090",
 "calls": 19,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_IS_MATCHING_FILTER",
 "estimate_confidence": "low",
 "estimate_evidence": "DB 14abb8e50: checks (item, variant) in the +0x20 record's list, then in the +0x30 record's include list or not in its exclude list; scripts gate item choices on it."
}
```
