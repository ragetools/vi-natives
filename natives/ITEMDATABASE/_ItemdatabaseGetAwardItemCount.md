---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_AWARD_ACQUIRE_COST_COUNT"]
confidence: rage.tools exe-ghidra-medium
---
## _ITEMDATABASE_GET_AWARD_ITEM_COUNT

```c
// 0x86A6E89EC0556D75
int _ITEMDATABASE_GET_AWARD_ITEM_COUNT(Hash award, int p1);
```

## Parameters
* **award**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8D0A0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(award, 0) -> u16 +0x20 of the award record (DB 14abb81f8, lookup 140312600 shared with the FILLOUT_AWARD_* natives); scripts loop i < it calling _ITEMDATABASE_FILLOUT_AWARD_ITEM_INFO(award, i, ...). Script dump name agrees.",
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_AWARD_ACQUIRE_COST_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, 0) -> u16 +0x20 of a record of DAT_14abb81f8 (lookup 140312600): a count; no call site"
}
```
