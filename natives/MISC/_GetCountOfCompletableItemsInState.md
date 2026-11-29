---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_COUNT_OF_COMPLETABLE_ITEMS_IN_STATE

```c
// 0xEAEE5B3A3646ABBF
int _GET_COUNT_OF_COMPLETABLE_ITEMS_IN_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD11F0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_COUNT_OF_COMPLETABLE_ITEMS_IN_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, state hash) -> int: 142b36060 finds the id in map 0x1492dff90/98 (0x50-byte entries) and counts through 142b33090(entry+8, state); activityhub passes state hashes 0x8E75A817/0xC9640383/0x9D6D8FB4 next to 0xA0A8's total"
}
```
