---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_TRACKING_RANGE

```c
// 0x185C7A594EA92E29
void _STATS_TRACKING_RANGE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04464AA0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STATS_TRACKING_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, int, int) -> 143334880 posts message 0xbf (ctor compares two arguments); 0x7CCF4161 passes three fields of Method_7(...)"
}
```
