---
ns: PED
confidence: rage.tools estimate low
---
## _QUERY_PED_ITEM_INTERACTION

```c
// 0x44A9F41AFDE31DED
void _QUERY_PED_ITEM_INTERACTION(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C10030",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_QUERY_PED_ITEM_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, &out 80 bytes): component 1450da490 copies entity +0xbb0, +0xc00, +0xc0c and a 5-way state (+0xbd0) into out; callers read the item hash at out field 2 and call _TASK_CLEAR_ITEM_INTERACTION; must sort after the two hand queries and before QUEUE_OPERATION_TO_CREATE_SORTED_LIST_OF_PHOTOS"
}
```
