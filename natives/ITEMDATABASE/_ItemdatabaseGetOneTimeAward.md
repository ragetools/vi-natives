---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_ITEM_UNIQUE_FLAG"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ONE_TIME_AWARD

```c
// 0x3E2BAA92DAD86190
BOOL _ITEMDATABASE_GET_ONE_TIME_AWARD(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8DDF0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ONE_TIME_AWARD",
 "estimate_confidence": "low",
 "estimate_evidence": "(award, int) -> byte +0x10 of the award record (lookup 140312600, as _GET_PRIORITY_ACCESS_AWARD); script rejects the award when it is set, beside the priority-access check. Flag meaning guessed."
}
```
