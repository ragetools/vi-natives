---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_DATABASE_ITEM_FLAGGED

```c
// 0xBEDBDBFD91A69E2E
BOOL _SET_DATABASE_ITEM_FLAGGED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8EE90",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_SET_DATABASE_ITEM_FLAGGED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, bool) -> bool: list 14a4b9c2c/30 of records (id +0x10, flag byte +8 bit2); enabling counts flagged records and refuses at 50 (0x32), else 1424ef720 sets bits; disabling 1424ef6e0; ids are item-database keys (ITEMDATABASE_IS_KEY_VALID on the same value), getter 0xD5388D88F2465FEB; what the flag means is unknown"
}
```
