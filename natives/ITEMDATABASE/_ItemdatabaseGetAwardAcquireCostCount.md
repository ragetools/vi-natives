---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_AWARD_ITEM_COUNT"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_AWARD_ACQUIRE_COST_COUNT

```c
// 0x86A6E89EC0556D75
unsigned int _ITEMDATABASE_GET_AWARD_ACQUIRE_COST_COUNT(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8D0A0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_AWARD_ACQUIRE_COST_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, 0) -> u16 +0x20 of a record of DAT_14abb81f8 (lookup 140312600): a count; no call site"
}
```
