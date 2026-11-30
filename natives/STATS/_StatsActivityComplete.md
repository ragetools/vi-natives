---
ns: STATS
aliases: ["_STATS_TRACKING_END"]
confidence: rage.tools estimate low
---
## _STATS_ACTIVITY_COMPLETE

```c
// 0x16F835B4613DC2DA
void _STATS_ACTIVITY_COMPLETE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04464A00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STATS_ACTIVITY_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "(a, b) -> 143334980(a, b, 0) stats message shared with 0xF964 (which posts (a, 0, b)); 0x9EDAAB12 calls this one when the result field f_C is 0, else 0xF964, then clears the started flag"
}
```
