---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SELL_COST

```c
// 0xF1F90ECDD790EABF
BOOL _ITEMDATABASE_GET_ITEM_SELL_COST(int p0, int p1, Any p2, int p3);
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
 "rva": "0x03E8DB40",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SELL_COST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, index, &struct, int): currency check (14093e910, 1433397d0) then the cost table DAT_14abb9aa8, fills a cost entry of type 0xC66227DC; index form of a cost list whose count is 0x007D"
}
```
