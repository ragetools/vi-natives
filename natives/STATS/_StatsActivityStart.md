---
ns: STATS
aliases: ["_STATS_TRACKING_START"]
confidence: rage.tools estimate low
---
## _STATS_ACTIVITY_START

```c
// 0x98D4E85898651331
void _STATS_ACTIVITY_START(int p0, int p1, int p2);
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
 "estimate": "STATS::_STATS_ACTIVITY_START",
 "estimate_confidence": "low",
 "estimate_evidence": "(int, int, int) -> 143334780 posts stats message 0xbe; 0x9EDAAB12 sets flag 4 of f_348 (or 32 of f_10) right after it, the flag that 0x7EE0/0xF964 later end"
}
```
