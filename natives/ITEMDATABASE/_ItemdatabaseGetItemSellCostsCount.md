---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SELL_COSTS_COUNT

```c
// 0x007D089A5F4A8CBA
unsigned int _ITEMDATABASE_GET_ITEM_SELL_COSTS_COUNT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8DBA0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SELL_COSTS_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, int) -> count from the cost table DAT_14abb9aa8 after the same currency check as 0xF1F9"
}
```
