---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_GOLF_HOLE_IN_ONE

```c
// 0x488C21F73A69C576
void _STAT_GOLF_HOLE_IN_ONE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04463850",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_GOLF_HOLE_IN_ONE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (course hash) -> 143333da0 posts message 0xb9; caller maps course 0x51002680/0x5B2F2226/0x7D5DBFF4 to 0x26456FD0/dinogolf/0xFA872B31 when two counters are equal, then starts a 7 s timer; hole-in-one is a guess"
}
```
