---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_AWARD_ITEM_AT_INDEX

```c
// 0x8F4C0D000EAB7E44
int _ITEMDATABASE_GET_AWARD_ITEM_AT_INDEX(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8D100",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_AWARD_ITEM_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, index, 0) -> first int of entry index (12-byte entries at +0x10, count +0x18) of a 0x48-byte record of DAT_14abb81f8 (1416265e0); script loops index < 0xCBAA and compares the result with inventory item hashes"
}
```
