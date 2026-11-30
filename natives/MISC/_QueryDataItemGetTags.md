---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _QUERY_DATA_ITEM_GET_TAGS

```c
// 0xA0FF88CCEB14A8C0
void _QUERY_DATA_ITEM_GET_TAGS(int item, Any* tags);
```

## Parameters
* **item**:
* **tags**:

## Research
```json
{
 "rva": "0x04504620",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Copies the record's u32 list (+0x4c count, +0x50 data, the list 0xD4CB searches) into the script array, growing it; scripts call it on a GET_PED_QUALITY hash after 0xB48A.",
 "estimate": "MISC::_QUERY_DATA_ITEM_GET_TAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item hash, &array) -> void: FUN_144514990 copies the record's u32 list (+0x4c count, +0x50 data, the list 0xD4CB searches) into the script array, growing it if needed; scripts call it after 0xB48A succeeds and loop over the result"
}
```
