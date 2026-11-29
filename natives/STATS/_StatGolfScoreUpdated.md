---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_GOLF_SCORE_UPDATED

```c
// 0x76FB2BE168F4C794
void _STAT_GOLF_SCORE_UPDATED(int p0, int p1, BOOL p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044639A0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "STATS::_STAT_GOLF_SCORE_UPDATED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (course hash, hole hash, bool, int, int) -> 143333a80 posts the same message 0xb6 as 0x27AE1A7D with the last int defaulted; same 18-case hole switch; caller then compares local_0 <= local_1 (strokes vs par)"
}
```
