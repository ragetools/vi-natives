---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_AWARD_ITEMS_COUNT

```c
// 0xCBAAABFE40F0766F
unsigned int _ITEMDATABASE_GET_AWARD_ITEMS_COUNT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8D160",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_AWARD_ITEMS_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, 0) -> u16 +0x18 of the same record (1416265c0): the loop bound for 0x8F4C"
}
```
