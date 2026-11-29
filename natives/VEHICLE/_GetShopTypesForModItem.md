---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_SHOP_TYPES_FOR_MOD_ITEM

```c
// 0xEDF4BCCE7422ED10
void _GET_SHOP_TYPES_FOR_MOD_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A85CC0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_SHOP_TYPES_FOR_MOD_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mod item, &array) -> 144aacc20: mod table DAT_14ab83eb8, 14036b6c0 bitset of 44 (0x2c) entries, indices of set bits into an array; shared maps each index to a location type (func_0D2E1B) for 0xC805F4D4FABB1B87 (closest location of type), so the indices are shop or service kinds; pair of E9DB"
}
```
