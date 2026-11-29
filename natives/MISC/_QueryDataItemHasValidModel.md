---
ns: MISC
confidence: rage.tools estimate low
---
## _QUERY_DATA_ITEM_HAS_VALID_MODEL

```c
// 0xB48A4EDED52CC46D
BOOL _QUERY_DATA_ITEM_HAS_VALID_MODEL(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04504730",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_QUERY_DATA_ITEM_HAS_VALID_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item hash) -> bool: FUN_14166ade0 finds the record and checks that its model resolves (FUN_1400bf810, then FUN_140e2a370 for an index other than 0x3fffff); scripts call it before 0xA0FF; after 0xD4CB in handler order"
}
```
