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
 "estimate_evidence": "confidence:low: int16 collection handle (lock 147895ab8, resolver 142772490), CancellationToken, 32091 -> System.Threading.Tasks.Task (script awaits get_IsCompleted), then F58B reads the ItemKitData array of the same handle"
}
```
