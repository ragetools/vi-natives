---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_TRACKING_FAIL

```c
// 0xF964E54E33F24502
void _STATS_TRACKING_FAIL(int p0, int p1);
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
 "estimate": "STATS::_STATS_TRACKING_FAIL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, x) -> 143334950(a, 0, b); 0x7CCF4161 after 0x185C7A59, then clears flag 4 of f_348"
}
```
