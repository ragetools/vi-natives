---
ns: MISC
confidence: rage.tools estimate low
---
## _QUERY_DATA_ITEM_GET_TAGS

```c
// 0xA0FF88CCEB14A8C0
void _QUERY_DATA_ITEM_GET_TAGS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504620",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_QUERY_DATA_ITEM_GET_TAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item hash, &array) -> void: FUN_144514990 copies the record's u32 list (+0x4c count, +0x50 data, the list 0xD4CB searches) into the script array, growing it if needed; scripts call it after 0xB48A succeeds and loop over the result"
}
```
