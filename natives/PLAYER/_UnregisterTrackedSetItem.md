---
ns: PLAYER
aliases: ["_UPDATE_COLLECTION_ITEM"]
confidence: rage.tools estimate low
---
## _UNREGISTER_TRACKED_SET_ITEM

```c
// 0x3CEB6BF68C309CC0
void _UNREGISTER_TRACKED_SET_ITEM(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450AAA0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_UNREGISTER_TRACKED_SET_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "(set id, item) -> 1415a8340 hash-map lookup of the set in 147bc4e48 (beside the 0x3DF5/0x49FA lists), then removes the item; shared calls it per item after its script set drops it (Method_20)"
}
```
