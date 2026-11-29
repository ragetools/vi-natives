---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_GOLF_ROUND_ENDED

```c
// 0x0EC0B5A6047BD465
void _STAT_GOLF_ROUND_ENDED(BOOL p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044638A0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STAT_GOLF_ROUND_ENDED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool, bool) -> 143333cb0 posts message 0xb8 (two bytes); called (0,0) on cleanup when Global_190 (the course stored right after 0x1EBA27D0) is non-zero, then Global_190 = 0"
}
```
