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
 "estimate_evidence": "143ce3010 finds the id in SwissTable 0x1492dff90/98; state 0 returns the total +0x1c, otherwise counts entries of list +0x20 in that state. activityhub sums it over items with state hashes 0x8E75A817/0xC9640383."
}
```
