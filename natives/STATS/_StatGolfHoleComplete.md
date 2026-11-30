---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_GOLF_HOLE_COMPLETE

```c
// 0x27AE1A7DF77AC763
void _STAT_GOLF_HOLE_COMPLETE(int p0, int p1, BOOL p2, int p3, int p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x044637E0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "STATS::_STAT_GOLF_HOLE_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts message 0xb6 (143333af0) with a final flag 1; golf program 0x9EDAAB12 picks the hole hash from an 18-case switch and sets the hole's completed bit after the call"
}
```
