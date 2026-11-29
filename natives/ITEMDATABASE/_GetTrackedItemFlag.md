---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_TRACKED_ITEM_FLAG

```c
// 0xD5388D88F2465FEB
BOOL _GET_TRACKED_ITEM_FLAG(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A85E80",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_TRACKED_ITEM_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item id) -> bool: 141b67140 scans list DAT_14a4b9c2c/30 for the id at +0x10, returns byte +8 bit 2; getter of 0xBEDBDBFD91A69E2E (sets that bit, refuses past 50 flagged); story000 syncs a saved set of items into it; GET_SPORTS_PED_FLAG (BC06) < it < GET_TRAIN_CAR, the word TRACKED is a guess"
}
```
