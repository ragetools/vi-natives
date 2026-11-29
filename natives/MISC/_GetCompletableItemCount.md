---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_COMPLETABLE_ITEM_COUNT

```c
// 0xA0A8E2F9BB2F0509
int _GET_COMPLETABLE_ITEM_COUNT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD10D0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_COMPLETABLE_ITEM_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> int: 142b36120 looks the hash up in map 0x1492dff80/88 (0x18-byte entries) and returns +0xc; activityhub sums it over 12 ids and compares with the sum of 0xEAEE(id, state) to decide all are done; noun a guess"
}
```
