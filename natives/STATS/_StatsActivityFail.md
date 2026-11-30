---
ns: STATS
aliases: ["_STATS_TRACKING_FAIL"]
confidence: rage.tools estimate low
---
## _STATS_ACTIVITY_FAIL

```c
// 0xF964E54E33F24502
void _STATS_ACTIVITY_FAIL(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04464A50",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STATS_ACTIVITY_FAIL",
 "estimate_confidence": "low",
 "estimate_evidence": "(a, b) -> 143334980(a, 0, b), the failure slot of the message 0x16F8 fills; 0x9EDAAB12 calls it when f_C != 0 and on the abort path after 0x185C, then clears flag 4 of f_348"
}
```
