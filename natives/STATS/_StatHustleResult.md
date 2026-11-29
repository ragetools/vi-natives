---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_HUSTLE_RESULT

```c
// 0x3AC50C3C66808414
void _STAT_HUSTLE_RESULT(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04463C70",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STAT_HUSTLE_RESULT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, int, int64) -> 143334f00 posts message 0xdf (ctor 14332c050); one caller gamemodes.story000 passes (p1->f_80, p1->f_50, 0); noun a guess"
}
```
