---
ns: ITEMDATABASE
aliases: ["_SET_DATABASE_ITEM_FLAGGED"]
confidence: rage.tools estimate low
---
## _SET_DATABASE_KEY_RESERVED

```c
// 0xBEDBDBFD91A69E2E
BOOL _SET_DATABASE_KEY_RESERVED(int p0, BOOL p1);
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
 "estimate": "ITEMDATABASE::_SET_DATABASE_KEY_RESERVED",
 "estimate_confidence": "low",
 "estimate_evidence": "(id,bool)->bool: list 14a4b9c2c/30 of records (id +0x10, flag in byte +8); enabling refuses (false) once 50 records are flagged, else sets the flag bits; disabling clears them; scripts clear it with a vehicle record id before locking the vehicle."
}
```
