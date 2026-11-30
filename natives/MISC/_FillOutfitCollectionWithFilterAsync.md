---
ns: MISC
aliases: ["_0xA490361132B4E30A"]
confidence: rage.tools estimate low
---
## _FILL_OUTFIT_COLLECTION_WITH_FILTER_ASYNC

```c
// 0xA490361132B4E30A
Any _FILL_OUTFIT_COLLECTION_WITH_FILTER_ASYNC(int p0, Any p1, Any p2, BOOL p3, Any p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03E841C0",
 "calls": 7,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "MISC::_FILL_OUTFIT_COLLECTION_WITH_FILTER_ASYNC",
 "estimate_confidence": "low",
 "estimate_evidence": "(collection from _REQUEST_OUTFIT_COLLECTION, item hash array, one filter array, bool, token, task type) -> awaited Task; sibling of 28C0 with one filter array; heist/finale scripts then _ADD_INVENTORY_ITEM_TO_PED and release the collections."
}
```
