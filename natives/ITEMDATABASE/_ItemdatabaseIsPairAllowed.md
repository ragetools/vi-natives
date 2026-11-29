---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_IS_PAIR_ALLOWED

```c
// 0xD790C2F4B1F419C5
BOOL _ITEMDATABASE_IS_PAIR_ALLOWED(int p0, int p1, int p2, int p3, int p4);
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
 "estimate": "ITEMDATABASE::_ITEMDATABASE_IS_PAIR_ALLOWED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (a, keyA, keyB, b, 0) -> bool: database DAT_14abb8e50 tables +0x20 and +0x30 (143e9b3a0/143e9b3f0), checks the (a, b) pair in the lists of both entries; scripts retry in a loop until it passes; the meaning is a guess"
}
```
