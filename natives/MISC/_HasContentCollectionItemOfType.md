---
ns: MISC
aliases: ["_HAS_CONTENT_ITEM_FLAG"]
confidence: rage.tools estimate low
---
## _HAS_CONTENT_COLLECTION_ITEM_OF_TYPE

```c
// 0x91F71D5FF7D9FD87
BOOL _HAS_CONTENT_COLLECTION_ITEM_OF_TYPE(int p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CD3770",
 "calls": 15,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_HAS_CONTENT_COLLECTION_ITEM_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "Converts the 2-cell time with the ADD_TO_CLOCK_TIME helper, finds the hash in map DAT_1492dff90 (0x50-byte entries) and evaluates FUN_142b32f00(entry, time, hash); activityhub counts items passing it with literal hashes."
}
```
