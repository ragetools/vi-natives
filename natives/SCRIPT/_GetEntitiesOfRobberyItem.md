---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _GET_ENTITIES_OF_ROBBERY_ITEM

```c
// 0x9F6BE602193BA61B
void _GET_ENTITIES_OF_ROBBERY_ITEM(int p0, int p1, int p2, Entity p3, Any* p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04468DD0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "SCRIPT::_GET_ENTITIES_OF_ROBBERY_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "14446d250: 1417ac740 robbery item lookup (shared with _TRIGGER_ROBBERY_ITEM_EVENT_WITH_ENTITY), checks vf0(0x10) and 142deb0d0, then allocates a script array of a registered type into *out; script returns when the array is empty"
}
```
