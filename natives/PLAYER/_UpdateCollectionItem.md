---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UPDATE_COLLECTION_ITEM

```c
// 0x3CEB6BF68C309CC0
void _UPDATE_COLLECTION_ITEM(int p0, int p1);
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
 "estimate": "PLAYER::_UPDATE_COLLECTION_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (collection id, item) -> FUN_1415a8310 (no decompile); shared calls it for each item of a list on p0->f_14 after a script set accepts the item; placeholder that sorts after 0x3DF5 and before 0xF707"
}
```
