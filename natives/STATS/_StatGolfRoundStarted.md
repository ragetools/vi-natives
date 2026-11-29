---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_GOLF_ROUND_STARTED

```c
// 0x1EBA27D032078FA0
void _STAT_GOLF_ROUND_STARTED(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04463900",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STAT_GOLF_ROUND_STARTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (course hash, mode hash) -> 1433338b0 posts message 0xb5; callers pass the course (dinogolf/0x26456FD0/0xFA872B31) and 0x16595A36/0xFEAAAA45, then store the course in Global_190 that 0x0EC0B5A6 clears"
}
```
