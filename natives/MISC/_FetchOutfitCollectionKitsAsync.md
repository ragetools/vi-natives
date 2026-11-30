---
ns: MISC
confidence: rage.tools estimate low
---
## _FETCH_OUTFIT_COLLECTION_KITS_ASYNC

```c
// 0x7CB2C44217AD78A0
Any _FETCH_OUTFIT_COLLECTION_KITS_ASYNC(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E840E0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_FETCH_OUTFIT_COLLECTION_KITS_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "int16 outfit-collection handle (-1 rejected), cancellation token and task type handle; builds an async task over the collection's kit table. Scripts await it after _REQUEST_OUTFIT_COLLECTION/_UPDATE_OUTFIT_COLLECTION_ITEM, before _ADD_INVENTORY_ITEM_TO_PED."
}
```
