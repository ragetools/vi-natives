---
ns: STATS
aliases: ["_STAT_GOLF_SCORE_UPDATED"]
confidence: rage.tools estimate low
---
## _STAT_GOLF_STROKES_FOR_HOLE

```c
// 0x76FB2BE168F4C794
void _STAT_GOLF_STROKES_FOR_HOLE(int p0, int p1, BOOL p2, int p3, int p4);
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
 "estimate": "STATS::_STAT_GOLF_STROKES_FOR_HOLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts the same message 0xb6 as _STAT_GOLF_HOLE_COMPLETE with the last int and flag 0; same 18-case hole switch; caller then compares the two ints"
}
```
