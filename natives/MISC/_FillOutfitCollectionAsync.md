---
ns: MISC
confidence: rage.tools estimate low
---
## _FILL_OUTFIT_COLLECTION_ASYNC

```c
// 0x28C06A9D385C0DAE
Any _FILL_OUTFIT_COLLECTION_ASYNC(int p0, Any p1, Any p2, Any p3, BOOL p4, Any p5, int p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Return value

## Research
```json
{
 "rva": "0x03E84140",
 "calls": 16,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "MISC::_FILL_OUTFIT_COLLECTION_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "(collection handle, array of item hashes, two arrays of type_DBE8A30D filters, bool, token, task type) -> awaited Task; same core as A490 with one more filter array; scripts then _ADD_INVENTORY_ITEM_TO_PED with the collection."
}
```
