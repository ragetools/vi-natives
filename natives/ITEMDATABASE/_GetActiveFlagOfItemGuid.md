---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_ACTIVE_FLAG_OF_ITEM_GUID

```c
// 0x5EDFE108B19BE3E9
BOOL _GET_ACTIVE_FLAG_OF_ITEM_GUID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A81A90",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_ACTIVE_FLAG_OF_ITEM_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (guid) -> bool: 145258940 turns the 2-cell guid into a key, looks it up in the content map DAT_14a922c08/c10 and returns the entry's byte +0x20 (wave 3 reads +0x24 as flags); bracket after 0xB9CC before 0x4F7A (GET_A..)"
}
```
