---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_TRACKING_START

```c
// 0x98D4E85898651331
void _STATS_TRACKING_START(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04464AF0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STATS_TRACKING_START",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, int, int) -> 143334780 posts message 0xbe; 0x7CCF4161 sets flag 4 of f_348 right after it (the flag 0x7EE09EF8 and 0xF964E54E end)"
}
```
